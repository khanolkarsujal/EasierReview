"""Schemas for the health endpoint."""

from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Response body for GET /api/health."""

    status: Literal["ok"] = "ok"
    service: str
