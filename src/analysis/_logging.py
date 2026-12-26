"""Compatibility shim: re-exports :mod:`template_code_project.analysis._logging`."""

from __future__ import annotations

from template_code_project.analysis._logging import get_logger as get_logger

__all__ = [
    "get_logger",
]
