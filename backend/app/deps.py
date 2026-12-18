"""Reusable FastAPI dependencies."""

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from .errors import AppError
from .schemas.auth import AuthenticatedUser
from .services.auth import SupabaseAuthService, get_auth_service

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    auth_service: SupabaseAuthService = Depends(get_auth_service),
) -> AuthenticatedUser:
    """Return the verified Supabase user for a Bearer access token."""
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise AppError(401, "UNAUTHORIZED", "Sign in to continue.")

    return auth_service.verify_access_token(credentials.credentials)
