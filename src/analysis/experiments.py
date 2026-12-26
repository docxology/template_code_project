"""Compatibility shim: re-exports :mod:`template_code_project.analysis.experiments`."""

from __future__ import annotations

from template_code_project.analysis.experiments import (
    run_convergence_experiment as run_convergence_experiment,
    save_optimization_results as save_optimization_results,
)

__all__ = [
    "run_convergence_experiment",
    "save_optimization_results",
]
