"""API v1 router registration."""

from fastapi import APIRouter

from app.api.v1.responses import router as response_router
from app.api.v1.rfe import router as rfe_router
from app.core.config import get_settings

settings = get_settings()
api_router = APIRouter(prefix=settings.api_v1_prefix)
api_router.include_router(rfe_router)
api_router.include_router(response_router)
