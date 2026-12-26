"""Compatibility shim: re-exports :mod:`template_code_project.figures.scientific`."""

from __future__ import annotations

from template_code_project.figures.scientific import (
    generate_benchmark_visualization as generate_benchmark_visualization,
    generate_complexity_visualization as generate_complexity_visualization,
    generate_stability_visualization as generate_stability_visualization,
)

__all__ = [
    "generate_benchmark_visualization",
    "generate_complexity_visualization",
    "generate_stability_visualization",
]
