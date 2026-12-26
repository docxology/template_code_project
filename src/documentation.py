"""Compatibility shim: re-exports :mod:`template_code_project.core.documentation`."""

from __future__ import annotations

from template_code_project.core.documentation import (
    API_REFERENCE_TEMPLATE as API_REFERENCE_TEMPLATE,
    build_api_reference_markdown as build_api_reference_markdown,
)

__all__ = [
    "API_REFERENCE_TEMPLATE",
    "build_api_reference_markdown",
]
