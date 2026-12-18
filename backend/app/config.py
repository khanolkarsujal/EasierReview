"""Application configuration loaded from environment variables."""

from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for the API."""

    app_name: str = "EasierReview API"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/easierreview"

    supabase_url: str = ""
    supabase_jwt_secret: str = ""
    supabase_jwks_url: str | None = None
    supabase_audience: str = "authenticated"
    supabase_issuer: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @field_validator("database_url", mode="before")
    @classmethod
    def normalize_database_url(cls, value: object) -> object:
        """Convert Render's postgres:// URL to a SQLAlchemy psycopg URL."""
        if isinstance(value, str) and value.startswith("postgres://"):
            return f"postgresql+psycopg://{value[len('postgres://') :]}"
        return value

    @field_validator("supabase_url", mode="before")
    @classmethod
    def normalize_supabase_url(cls, value: object) -> object:
        """Remove a trailing slash from the Supabase project URL."""
        if isinstance(value, str):
            return value.rstrip("/")
        return value

    @property
    def auth_jwks_url(self) -> str | None:
        """Return the JWKS endpoint used to verify asymmetric Supabase tokens."""
        if self.supabase_jwks_url:
            return self.supabase_jwks_url
        if self.supabase_url:
            return f"{self.supabase_url}/auth/v1/.well-known/jwks.json"
        return None

    @property
    def auth_issuer(self) -> str | None:
        """Return the expected issuer for Supabase access tokens."""
        if self.supabase_issuer:
            return self.supabase_issuer
        if self.supabase_url:
            return f"{self.supabase_url}/auth/v1"
        return None


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
