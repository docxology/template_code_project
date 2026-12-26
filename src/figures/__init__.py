"""Compatibility shim: re-exports :mod:`template_code_project.figures`."""

from __future__ import annotations

from template_code_project.figures import (
    VIZ_CONFIG as VIZ_CONFIG,
    agency_category as agency_category,
    apply_visualization_style as apply_visualization_style,
    generate_benchmark_visualization as generate_benchmark_visualization,
    generate_complexity_visualization as generate_complexity_visualization,
    generate_convergence_plot as generate_convergence_plot,
    generate_convergence_rate_plot as generate_convergence_rate_plot,
    generate_stability_visualization as generate_stability_visualization,
    generate_step_size_sensitivity_plot as generate_step_size_sensitivity_plot,
    project_root as project_root,
)

__all__ = [
    "VIZ_CONFIG",
    "agency_category",
    "apply_visualization_style",
    "generate_benchmark_visualization",
    "generate_complexity_visualization",
    "generate_convergence_plot",
    "generate_convergence_rate_plot",
    "generate_stability_visualization",
    "generate_step_size_sensitivity_plot",
    "project_root",
]
