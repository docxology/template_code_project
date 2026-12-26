"""Compatibility shim: re-exports :mod:`template_code_project.figures.viz_config`."""

from __future__ import annotations

from template_code_project.figures.viz_config import (
    VIZ_CONFIG as VIZ_CONFIG,
    agency_category as agency_category,
    apply_visualization_style as apply_visualization_style,
)

__all__ = [
    "VIZ_CONFIG",
    "agency_category",
    "apply_visualization_style",
]
