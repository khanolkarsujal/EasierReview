"""Authenticated user endpoint."""

from fastapi import APIRouter, Depends

from ..deps import get_current_user
from ..schemas.auth import AuthenticatedUser, UserResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/me", response_model=UserResponse)
def me(user: AuthenticatedUser = Depends(get_current_user)) -> UserResponse:
    """Return the identity extracted from the caller's Supabase access token."""
    return UserResponse(id=user.id, email=user.email)
