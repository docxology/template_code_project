"""Compatibility shim: re-exports :mod:`template_code_project.figures.sensitivity`."""

from __future__ import annotations

from template_code_project.figures.sensitivity import (
    generate_step_size_sensitivity_plot as generate_step_size_sensitivity_plot,
)

__all__ = [
    "generate_step_size_sensitivity_plot",
]
