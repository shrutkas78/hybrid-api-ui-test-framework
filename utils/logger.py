"""Logging helpers.

Console output is handled by pytest's live logging (see pytest.ini).
This module adds a file handler so every run also leaves a persistent
log at logs/test_run.log — useful evidence when triaging CI failures.
"""
import logging
from pathlib import Path

LOG_DIR = Path("logs")
LOG_FILE = LOG_DIR / "test_run.log"
_FORMAT = "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"


def attach_file_handler() -> None:
    """Attach a single file handler to the root logger (idempotent)."""
    LOG_DIR.mkdir(exist_ok=True)
    root = logging.getLogger()
    if any(isinstance(h, logging.FileHandler) for h in root.handlers):
        return
    handler = logging.FileHandler(LOG_FILE, mode="w", encoding="utf-8")
    handler.setFormatter(logging.Formatter(_FORMAT))
    root.addHandler(handler)


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
