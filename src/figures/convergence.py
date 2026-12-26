"""Compatibility shim: re-exports :mod:`template_code_project.figures.convergence`."""

from __future__ import annotations

from template_code_project.figures.convergence import (
    generate_convergence_plot as generate_convergence_plot,
    generate_convergence_rate_plot as generate_convergence_rate_plot,
)

__all__ = [
    "generate_convergence_plot",
    "generate_convergence_rate_plot",
]
