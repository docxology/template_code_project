"""Compatibility shim: re-exports :mod:`template_code_project.core.manuscript_variables`."""

from __future__ import annotations

from template_code_project.core.manuscript_variables import *  # noqa: F401,F403
from template_code_project.core.manuscript_variables import (  # noqa: F401
    _load_config,
    _load_optimization_results,
)
