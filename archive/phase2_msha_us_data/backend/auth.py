"""
Authentication module for MineSight — Coal Mine Safety Risk Forecasting System.

Database-backed user registration and login with JWT tokens and bcrypt
password hashing.  Users are stored in the project's SQLite database.
"""

import os
import sqlite3
import logging
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

logger = logging.getLogger(__name__)

# ── Config from environment ──────────────────────────────────────────
_SECRET_KEY   = os.getenv('JWT_SECRET_KEY', 'change-this-in-production')
_EXPIRY_HOURS = int(os.getenv('JWT_EXPIRY_HOURS', '8'))

# ── Database path (same DB as the app) ───────────────────────────────
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_DB_PATH = os.path.join(PROJECT_ROOT, 'database', 'coal_mine_safety.db')

security = HTTPBearer(auto_error=False)


# ── Database helpers ─────────────────────────────────────────────────
def _get_db():
    """Return a connection to the project SQLite database."""
    conn = sqlite3.connect(_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_users_table():
    """Create the users table if it doesn't exist (called on startup)."""
    conn = _get_db()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                username    TEXT    NOT NULL UNIQUE COLLATE NOCASE,
                email       TEXT    NOT NULL UNIQUE COLLATE NOCASE,
                password    TEXT    NOT NULL,
                full_name   TEXT    DEFAULT '',
                created_at  TEXT    DEFAULT (datetime('now'))
            )
        """)
        conn.commit()
        logger.info("Users table initialised.")
    finally:
        conn.close()


# ── Password utilities ───────────────────────────────────────────────
def _hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


def _verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode('utf-8'), hashed.encode('utf-8'))


# ── JWT utilities ────────────────────────────────────────────────────
def create_token(username: str) -> str:
    payload = {
        'sub': username,
        'iat': datetime.now(timezone.utc),
        'exp': datetime.now(timezone.utc) + timedelta(hours=_EXPIRY_HOURS),
    }
    return jwt.encode(payload, _SECRET_KEY, algorithm='HS256')


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, _SECRET_KEY, algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail='Session expired. Please log in again.')
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail='Invalid authentication token.')


# ── Public API ───────────────────────────────────────────────────────
def register_user(username: str, email: str, password: str, full_name: str = '') -> str:
    """
    Register a new user.  Returns a JWT token on success.
    Raises HTTPException on duplicate username / email or validation errors.
    """
    if len(password) < 4:
        raise HTTPException(status_code=400, detail='Password must be at least 4 characters.')
    if not username.strip():
        raise HTTPException(status_code=400, detail='Username is required.')
    if not email.strip() or '@' not in email:
        raise HTTPException(status_code=400, detail='A valid email address is required.')

    hashed = _hash_password(password)
    conn = _get_db()
    try:
        conn.execute(
            "INSERT INTO users (username, email, password, full_name) VALUES (?, ?, ?, ?)",
            (username.strip(), email.strip().lower(), hashed, full_name.strip()),
        )
        conn.commit()
        logger.info(f"New user registered: {username}")
        return create_token(username.strip())
    except sqlite3.IntegrityError as e:
        err = str(e).lower()
        if 'username' in err:
            raise HTTPException(status_code=409, detail='Username already taken.')
        if 'email' in err:
            raise HTTPException(status_code=409, detail='Email already registered.')
        raise HTTPException(status_code=409, detail='Account already exists.')
    finally:
        conn.close()


def authenticate_user(username: str, password: str) -> str | None:
    """
    Validate credentials.  Returns a JWT token on success, None on failure.
    Accepts either a username or an email in the `username` field.
    """
    conn = _get_db()
    try:
        row = conn.execute(
            "SELECT username, password FROM users WHERE username = ? COLLATE NOCASE OR email = ? COLLATE NOCASE",
            (username.strip(), username.strip().lower()),
        ).fetchone()

        if row and _verify_password(password, row['password']):
            return create_token(row['username'])
        return None
    finally:
        conn.close()


async def require_auth(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """FastAPI dependency that enforces authentication on a route."""
    if credentials is None:
        raise HTTPException(status_code=401, detail='Authentication required.')
    payload = decode_token(credentials.credentials)
    return payload['sub']
