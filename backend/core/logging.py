"""Centralized logging configuration for ROEYA backend."""

from __future__ import annotations

import logging
import os


def configure_logging() -> None:
    """Configure root logger level and format if not already configured."""
    level_name = os.getenv("LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
