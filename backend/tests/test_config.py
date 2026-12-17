"""Tests for application configuration."""

from backend.app.config import Settings


def test_render_postgres_url_is_normalized() -> None:
    """Render's postgres:// URL is converted for SQLAlchemy psycopg."""
    settings = Settings(database_url="postgres://user:pass@host.example/db")

    assert settings.database_url == "postgresql+psycopg://user:pass@host.example/db"


def test_standard_sqlalchemy_url_is_unchanged() -> None:
    """An already-correct SQLAlchemy URL is left as-is."""
    url = "postgresql+psycopg://postgres:postgres@localhost:5432/easierreview"

    assert Settings(database_url=url).database_url == url
