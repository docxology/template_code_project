"""Compatibility shim: re-exports :mod:`template_code_project.dashboard.dashboard_panels`."""

from __future__ import annotations

from template_code_project.dashboard.dashboard_panels import (
    REPO_ROOT as REPO_ROOT,
    build_dashboard as build_dashboard,
    to_dashboard_invariant as to_dashboard_invariant,
)

__all__ = [
    "REPO_ROOT",
    "build_dashboard",
    "to_dashboard_invariant",
]
