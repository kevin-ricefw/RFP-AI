"""Dependency providers for service instances."""

from app.repositories.response_repository import ResponseRepository
from app.repositories.rfe_repository import RFERepository
from app.services.response_service import ResponseService
from app.services.rfe_service import RFEService


def get_rfe_service() -> RFEService:
    """Build RFE service with repository dependency."""

    return RFEService(repository=RFERepository())


def get_response_service() -> ResponseService:
    """Build response service with repository dependency."""

    return ResponseService(repository=ResponseRepository())
