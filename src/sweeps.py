"""Compatibility shim: re-exports :mod:`template_code_project.core.sweeps`."""

from __future__ import annotations

from template_code_project.core.sweeps import (
    AlphaSweepConfig as AlphaSweepConfig,
    AlphaSweepResult as AlphaSweepResult,
    DEFAULT_SENSITIVITY_ALPHAS as DEFAULT_SENSITIVITY_ALPHAS,
    run_alpha_sweep as run_alpha_sweep,
    sensitivity_sweep as sensitivity_sweep,
    stability_error_matrix as stability_error_matrix,
)

__all__ = [
    "AlphaSweepConfig",
    "AlphaSweepResult",
    "DEFAULT_SENSITIVITY_ALPHAS",
    "run_alpha_sweep",
    "sensitivity_sweep",
    "stability_error_matrix",
]
