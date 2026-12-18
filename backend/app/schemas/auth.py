"""Schemas for authenticated Supabase users."""

from pydantic import BaseModel, ConfigDict


class AuthenticatedUser(BaseModel):
    """The verified identity extracted from a Supabase access token."""

    model_config = ConfigDict(frozen=True)

    id: str
    email: str | None = None


class UserResponse(BaseModel):
    """Response body for GET /api/auth/me."""

    id: str
    email: str | None = None
