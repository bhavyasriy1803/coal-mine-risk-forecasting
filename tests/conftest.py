"""Shared test setup: India API tests run as a signed-in user unless they ask for real sign-in."""
import pytest

from backend.india_auth import require_user
from backend.india_app import app

TEST_USER = {"username": "tester", "name": "Test User", "expires_at": 0}


@pytest.fixture(autouse=True)
def signed_in(request):
    if "real_auth" in request.fixturenames:
        yield
        return
    app.dependency_overrides[require_user] = lambda: TEST_USER
    yield
    app.dependency_overrides.pop(require_user, None)
