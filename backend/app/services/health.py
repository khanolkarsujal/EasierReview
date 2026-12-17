"""Health check service."""

from ..config import get_settings
from ..schemas.health import HealthResponse


def get_health_response() -> HealthResponse:
    """Build the health response from configured application settings."""
    settings = get_settings()
    return HealthResponse(service=settings.app_name.lower().replace(" ", "-"))
