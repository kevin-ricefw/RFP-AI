"""FastAPI application entrypoint."""

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.logging import setup_logging
from app.middleware.error_handler import unhandled_exception_handler

settings = get_settings()
setup_logging(settings.log_level)

app = FastAPI(title=settings.app_name)
app.include_router(api_router)
app.add_exception_handler(Exception, unhandled_exception_handler)


@app.get("/health", tags=["system"])
async def health_check() -> dict[str, str]:
    """Return service health status."""

    return {"status": "ok", "service": "rfe-section-assistant-api"}
