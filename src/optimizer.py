"""Compatibility shim: re-exports :mod:`template_code_project.core.optimizer`."""

from __future__ import annotations

from template_code_project.core.optimizer import (
    dataclass as dataclass,
    logging as logging,
    Callable as Callable,
    np as np,
    logger as logger,
    OptimizationResult as OptimizationResult,
    quadratic_function as quadratic_function,
    compute_gradient as compute_gradient,
    gradient_descent as gradient_descent,
    quadratic_optimum as quadratic_optimum,
    make_quadratic_problem as make_quadratic_problem,
    simulate_trajectory as simulate_trajectory,
)

from template_code_project.core.optimizer import (
    _finite_l2_norm as _finite_l2_norm,
    _gradient_value as _gradient_value,
    _objective_value as _objective_value,
    _validate_quadratic_inputs as _validate_quadratic_inputs,
)

__all__ = [
    "dataclass",
    "logging",
    "Callable",
    "np",
    "logger",
    "OptimizationResult",
    "quadratic_function",
    "compute_gradient",
    "gradient_descent",
    "quadratic_optimum",
    "make_quadratic_problem",
    "simulate_trajectory",
]
