"""Compatibility shim: re-exports :mod:`template_code_project.core.experiment_config`."""

from __future__ import annotations

from template_code_project.core.experiment_config import *  # noqa: F401,F403
from template_code_project.core.experiment_config import (  # noqa: F401
    _DEFAULT_MAX_ITERATIONS,
)
