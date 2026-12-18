"""Supabase Auth token verification."""

from functools import lru_cache

import jwt
from jwt.exceptions import PyJWKClientError
from jwt.jwks_client import PyJWKClient

from ..config import Settings, get_settings
from ..errors import AppError
from ..schemas.auth import AuthenticatedUser

_ASYMMETRIC_ALGORITHMS = ["ES256", "RS256"]


class SupabaseAuthService:
    """Verify Supabase access tokens and map them to application users."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._jwks_client: PyJWKClient | None = None

    def verify_access_token(self, token: str) -> AuthenticatedUser:
        """Return the authenticated user represented by a valid access token."""
        claims = self._decode_token(token)
        subject = claims.get("sub")

        if not isinstance(subject, str) or not subject:
            raise AppError(401, "INVALID_TOKEN", "The access token has no subject.")

        email = claims.get("email")
        return AuthenticatedUser(
            id=subject,
            email=email if isinstance(email, str) else None,
        )

    def _decode_token(self, token: str) -> dict[str, object]:
        try:
            if self._settings.supabase_jwt_secret:
                claims = jwt.decode(
                    token,
                    self._settings.supabase_jwt_secret,
                    algorithms=["HS256"],
                    audience=self._settings.supabase_audience,
                    issuer=self._settings.auth_issuer,
                    options={"require": ["exp", "sub"]},
                )
            else:
                signing_key = self._jwks_client_or_error().get_signing_key_from_jwt(token)
                claims = jwt.decode(
                    token,
                    signing_key.key,
                    algorithms=_ASYMMETRIC_ALGORITHMS,
                    audience=self._settings.supabase_audience,
                    issuer=self._settings.auth_issuer,
                    options={"require": ["exp", "sub"]},
                )
        except AppError:
            raise
        except (jwt.PyJWTError, PyJWKClientError) as exc:
            raise AppError(401, "INVALID_TOKEN", "The access token is invalid or expired.") from exc
        except Exception as exc:
            raise AppError(503, "AUTH_UNAVAILABLE", "Token verification is unavailable.") from exc

        return claims

    def _jwks_client_or_error(self) -> PyJWKClient:
        url = self._settings.auth_jwks_url
        if not url:
            raise AppError(503, "AUTH_NOT_CONFIGURED", "Supabase Auth is not configured.")

        if self._jwks_client is None:
            self._jwks_client = PyJWKClient(url)
        return self._jwks_client


@lru_cache
def get_auth_service() -> SupabaseAuthService:
    """Return a cached auth verifier using application settings."""
    return SupabaseAuthService(get_settings())
