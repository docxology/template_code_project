"""Compatibility shim: re-exports :mod:`template_code_project.core.invariants`."""

from __future__ import annotations

from template_code_project.core.invariants import (
    InvariantResult as InvariantResult,
    OptimizerSweepConfig as OptimizerSweepConfig,
    all_invariants as all_invariants,
    convergence_invariants as convergence_invariants,
    gradient_consistency_invariants as gradient_consistency_invariants,
    trajectory_invariants as trajectory_invariants,
)

__all__ = [
    "InvariantResult",
    "OptimizerSweepConfig",
    "all_invariants",
    "convergence_invariants",
    "gradient_consistency_invariants",
    "trajectory_invariants",
]
