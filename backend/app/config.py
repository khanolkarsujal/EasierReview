"""Application configuration loaded from environment variables."""

from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for the API."""

    app_name: str = "EasierReview API"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/easierreview"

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


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
