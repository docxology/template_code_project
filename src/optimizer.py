"""Compatibility shim: re-exports :mod:`template_code_project.core.optimizer`."""

from __future__ import annotations

from template_code_project.core.optimizer import *  # noqa: F401,F403
from template_code_project.core.optimizer import (  # noqa: F401
    _finite_l2_norm,
    _gradient_value,
    _objective_value,
    _validate_quadratic_inputs,
)
