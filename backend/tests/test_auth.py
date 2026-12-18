"""Tests for Supabase Auth token verification and /api/auth/me."""

import time

import jwt
from app.config import Settings
from app.main import app
from app.services.auth import SupabaseAuthService, get_auth_service
from fastapi.testclient import TestClient

client = TestClient(app)

SECRET = "test-supabase-jwt-secret-with-at-least-32-bytes"
PROJECT_URL = "https://test-project.supabase.co"
USER_ID = "11111111-1111-4111-8111-111111111111"


def make_token(**overrides: object) -> str:
    """Create a legacy-HS256 token with valid Supabase-shaped claims."""
    now = int(time.time())
    payload: dict[str, object] = {
        "sub": USER_ID,
        "email": "owner@example.com",
        "aud": "authenticated",
        "iss": f"{PROJECT_URL}/auth/v1",
        "iat": now,
        "exp": now + 300,
    }
    payload.update(overrides)
    return jwt.encode(payload, SECRET, algorithm="HS256")


def auth_service() -> SupabaseAuthService:
    """Build a verifier that uses the legacy secret and avoids network calls."""
    return SupabaseAuthService(
        Settings(supabase_url=PROJECT_URL, supabase_jwt_secret=SECRET),
    )


client.app.dependency_overrides[get_auth_service] = auth_service


def test_me_requires_bearer_token() -> None:
    """A missing token produces the documented error shape."""
    response = client.get("/api/auth/me")

    assert response.status_code == 401
    assert response.json() == {
        "error": {"code": "UNAUTHORIZED", "message": "Sign in to continue."},
    }


def test_me_returns_identity_from_valid_token() -> None:
    """A valid Supabase access token maps to the authenticated user."""
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {make_token()}"},
    )

    assert response.status_code == 200
    assert response.json() == {"id": USER_ID, "email": "owner@example.com"}


def test_me_rejects_expired_token() -> None:
    """Expired tokens are rejected as invalid."""
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {make_token(exp=int(time.time()) - 10)}"},
    )

    assert response.status_code == 401
    assert response.json()["error"]["code"] == "INVALID_TOKEN"


def test_me_rejects_wrong_audience() -> None:
    """Tokens not issued for the authenticated audience are rejected."""
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {make_token(aud='anon')}"},
    )

    assert response.status_code == 401
    assert response.json()["error"]["code"] == "INVALID_TOKEN"


def test_supabase_urls_are_derived() -> None:
    """JWKS and issuer URLs come from the configured Supabase project URL."""
    settings = Settings(supabase_url="https://x.supabase.co/")

    assert settings.supabase_url == "https://x.supabase.co"
    assert settings.auth_jwks_url == "https://x.supabase.co/auth/v1/.well-known/jwks.json"
    assert settings.auth_issuer == "https://x.supabase.co/auth/v1"
