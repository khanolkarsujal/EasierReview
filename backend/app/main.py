"""FastAPI application entry point."""

from fastapi import FastAPI

from .config import get_settings
from .routers import health

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(health.router, prefix="/api")
