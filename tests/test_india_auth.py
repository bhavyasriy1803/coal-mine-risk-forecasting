"""Tests for local sign-in (backend/india_auth.py), using a temporary account folder."""
import json

import pytest
from fastapi.testclient import TestClient

from backend import india_auth as auth
from backend.india_app import app


@pytest.fixture
def real_auth(tmp_path, monkeypatch):
    monkeypatch.setenv("MINESIGHT_AUTH_DIR", str(tmp_path))
    auth._failures.clear()
    auth.set_user("guide", "correct-horse-1", "Project Guide")
    return TestClient(app)


def sign_in(client, password="correct-horse-1"):
    return client.post("/api/india/auth/login", json={"username": "guide", "password": password})


def test_password_is_stored_only_as_a_salted_hash(real_auth, tmp_path):
    text = (tmp_path / "users.json").read_text()
    assert "correct-horse-1" not in text
    assert set(json.loads(text)["users"]["guide"]) == {"name", "salt", "iterations", "hash"}


def test_data_endpoints_need_sign_in(real_auth):
    assert real_auth.get("/api/india/health").status_code == 200
    for path in ("/api/india/overview", "/api/india/outlook?target_year=2024", "/api/india/auth/me"):
        assert real_auth.get(path).status_code == 401
    assert real_auth.get("/api/india/overview", headers={"Authorization": "Bearer forged.token"}).status_code == 401


def test_sign_in_gives_access_and_sign_out_revokes_it(real_auth):
    r = sign_in(real_auth)
    assert r.status_code == 200 and r.json()["user"] == {"username": "guide", "name": "Project Guide"}
    headers = {"Authorization": f"Bearer {r.json()['token']}"}
    assert real_auth.get("/api/india/overview", headers=headers).status_code == 200
    assert real_auth.get("/api/india/auth/me", headers=headers).json()["user"]["name"] == "Project Guide"
    assert real_auth.post("/api/india/auth/logout", headers=headers).status_code == 200
    assert real_auth.get("/api/india/overview", headers=headers).status_code == 401


def test_wrong_password_is_rejected_and_repeated_failures_lock(real_auth):
    for _ in range(auth.MAX_FAILURES):
        assert sign_in(real_auth, "wrong-password").status_code == 401
    assert sign_in(real_auth).status_code == 429


def test_tampered_or_expired_tokens_are_rejected(real_auth, monkeypatch):
    token = sign_in(real_auth).json()["token"]
    payload, sig = token.split(".")
    assert auth.verify_token(payload[:-2] + "AA." + sig) is None
    monkeypatch.setattr(auth.time, "time", lambda: 10**12)
    assert auth.verify_token(token) is None


def test_short_passwords_are_refused(real_auth):
    with pytest.raises(ValueError):
        auth.set_user("x", "short", "")
