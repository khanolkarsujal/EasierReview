"""Health endpoint router."""

from fastapi import APIRouter

from ..schemas.health import HealthResponse
from ..services.health import get_health_response

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Return a simple status response for deployment checks."""
    return get_health_response()
