"""FastAPI application entry point."""

from fastapi import FastAPI

from .config import get_settings
from .errors import register_exception_handlers
from .routers import auth, health

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")
register_exception_handlers(app)
app.include_router(health.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
