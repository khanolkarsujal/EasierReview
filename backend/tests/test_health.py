"""Tests for the health endpoint."""

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health_returns_ok() -> None:
    """The health endpoint returns a stable, deployment-friendly body."""
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "easierreview-api"}
