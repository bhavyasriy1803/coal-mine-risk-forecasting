"""Local sign-in for the MineSight India API (Python standard library only).

Accounts live in config/users.json (git-ignored): each password is stored only as a
salted PBKDF2-SHA256 hash. Signing in returns a token signed with HMAC-SHA256 using a
random secret in config/auth_secret.key (git-ignored, created on first use). Every
/api/india/* endpoint except health and sign-in requires the token as
"Authorization: Bearer <token>". Tokens expire after 8 hours; signing out revokes
the token until the API restarts. Five wrong passwords lock the account for a minute.

Manage accounts from the project folder (the password is typed, never echoed):
  venv/bin/python -m backend.india_auth add-user <username> --name "Full name"
  venv/bin/python -m backend.india_auth list-users
  venv/bin/python -m backend.india_auth remove-user <username>
Set MINESIGHT_AUTH_DIR to keep the files somewhere else.
"""
from __future__ import annotations

import argparse
import base64
import getpass
import hashlib
import hmac
import json
import os
import secrets
import sys
import time
from pathlib import Path

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
ITERATIONS = 240_000
TOKEN_HOURS = 8
MAX_FAILURES = 5
LOCK_SECONDS = 60
MIN_PASSWORD = 8
PUBLIC_PATHS = {"/api/india/health", "/api/india/auth/login"}

_revoked: set[str] = set()
_failures: dict[str, list[float]] = {}


def auth_dir() -> Path:
    return Path(os.environ.get("MINESIGHT_AUTH_DIR", ROOT / "config"))


def users_path() -> Path:
    return auth_dir() / "users.json"


def _load_users() -> dict:
    path = users_path()
    return json.loads(path.read_text())["users"] if path.exists() else {}


def _save_users(users: dict) -> None:
    auth_dir().mkdir(parents=True, exist_ok=True)
    path = users_path()
    path.write_text(json.dumps({"users": users}, indent=2))
    path.chmod(0o600)


def _secret() -> bytes:
    path = auth_dir() / "auth_secret.key"
    if not path.exists():
        auth_dir().mkdir(parents=True, exist_ok=True)
        path.write_text(secrets.token_hex(32))
        path.chmod(0o600)
    return path.read_text().strip().encode()


def _hash(password: str, salt: bytes, iterations: int = ITERATIONS) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations).hex()


def set_user(username: str, password: str, name: str) -> None:
    if len(password) < MIN_PASSWORD:
        raise ValueError(f"Password must have at least {MIN_PASSWORD} characters.")
    salt = secrets.token_bytes(16)
    users = _load_users()
    users[username] = {"name": name or username, "salt": salt.hex(), "iterations": ITERATIONS,
                       "hash": _hash(password, salt)}
    _save_users(users)


def check_password(username: str, password: str) -> dict | None:
    user = _load_users().get(username)
    if user is None:
        _hash(password, b"timing-equaliser")  # same work whether or not the account exists
        return None
    ok = hmac.compare_digest(_hash(password, bytes.fromhex(user["salt"]), user["iterations"]), user["hash"])
    return {"username": username, "name": user["name"]} if ok else None


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def issue_token(user: dict) -> str:
    payload = _b64(json.dumps({"sub": user["username"], "name": user["name"],
                               "exp": int(time.time()) + TOKEN_HOURS * 3600}).encode())
    return f"{payload}.{_b64(hmac.new(_secret(), payload.encode(), hashlib.sha256).digest())}"


def verify_token(token: str) -> dict | None:
    try:
        payload, signature = token.split(".")
        expected = _b64(hmac.new(_secret(), payload.encode(), hashlib.sha256).digest())
        if not hmac.compare_digest(signature, expected) or token in _revoked:
            return None
        data = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
    except (ValueError, json.JSONDecodeError):
        return None
    if data["exp"] < time.time() or data["sub"] not in _load_users():
        return None
    return {"username": data["sub"], "name": data["name"], "expires_at": data["exp"]}


def _bearer(request: Request) -> str | None:
    header = request.headers.get("authorization", "")
    return header[7:] if header.startswith("Bearer ") else None


def require_user(request: Request) -> dict | None:
    """App-wide dependency: every /api/india endpoint except PUBLIC_PATHS needs a valid token."""
    path = request.url.path
    if path in PUBLIC_PATHS or not path.startswith("/api/india"):
        return None
    token = _bearer(request)
    user = verify_token(token) if token else None
    if user is None:
        raise HTTPException(status_code=401, detail="Please sign in to continue.",
                            headers={"WWW-Authenticate": "Bearer"})
    return user


class LoginRequest(BaseModel):
    username: str = Field(..., min_length=1, max_length=64)
    password: str = Field(..., min_length=1, max_length=256)


router = APIRouter(prefix="/api/india/auth")


@router.post("/login")
def login(request: LoginRequest):
    now = time.time()
    recent = [t for t in _failures.get(request.username, []) if now - t < LOCK_SECONDS]
    if len(recent) >= MAX_FAILURES:
        raise HTTPException(status_code=429, detail="Too many failed attempts. Try again in a minute.")
    user = check_password(request.username, request.password)
    if user is None:
        _failures[request.username] = recent + [now]
        raise HTTPException(status_code=401, detail="Incorrect username or password.")
    _failures.pop(request.username, None)
    return {"token": issue_token(user), "user": user, "expires_in_hours": TOKEN_HOURS}


@router.get("/me")
def me(request: Request):
    return {"user": require_user(request)}


@router.post("/logout")
def logout(request: Request):
    require_user(request)
    _revoked.add(_bearer(request))
    return {"signed_out": True}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m backend.india_auth", description="Manage MineSight sign-in accounts.")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add-user", help="create an account, or reset its password")
    add.add_argument("username")
    add.add_argument("--name", default="", help="name shown in the app")
    sub.add_parser("list-users", help="list account names")
    rm = sub.add_parser("remove-user", help="delete an account")
    rm.add_argument("username")
    args = parser.parse_args(argv)

    if args.command == "list-users":
        users = _load_users()
        print("\n".join(f"{u}  ({v['name']})" for u, v in users.items()) or "No accounts yet.")
    elif args.command == "remove-user":
        users = _load_users()
        if users.pop(args.username, None) is None:
            print(f"No account named {args.username}.")
            return 1
        _save_users(users)
        print(f"Removed {args.username}.")
    else:
        if args.username in _load_users():
            print(f"{args.username} exists; its password will be reset.")
        password = getpass.getpass("Password (at least 8 characters): ")
        if password != getpass.getpass("Repeat password: "):
            print("Passwords do not match; nothing changed.")
            return 1
        try:
            set_user(args.username, password, args.name)
        except ValueError as e:
            print(e)
            return 1
        print(f"Saved account {args.username} in {users_path()}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
