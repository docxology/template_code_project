"""Compatibility shim: re-exports :mod:`template_code_project.figures`."""

from __future__ import annotations

from template_code_project.figures import *  # noqa: F401,F403

# Backward-compatible alias used by legacy imports/tests.
from template_code_project.figures import agency_category as _agency_category  # noqa: F401
