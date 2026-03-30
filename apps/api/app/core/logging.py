"""Logging setup for the API service."""

import logging


def setup_logging(log_level: str = "INFO") -> None:
    """Configure root logger with standard formatting."""

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
