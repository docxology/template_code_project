"""Compatibility shim: re-exports :mod:`template_code_project.analysis.workflow`."""

from __future__ import annotations

from template_code_project.analysis.workflow import (
    main as main,
    run_analysis_pipeline as run_analysis_pipeline,
)

__all__ = [
    "main",
    "run_analysis_pipeline",
]
