"""Compatibility shim: re-exports :mod:`template_code_project.analysis.publishing`."""

from __future__ import annotations

from template_code_project.analysis.publishing import (
    extract_optimization_metadata as extract_optimization_metadata,
    generate_citations_from_metadata as generate_citations_from_metadata,
    save_publishing_materials as save_publishing_materials,
)

__all__ = [
    "extract_optimization_metadata",
    "generate_citations_from_metadata",
    "save_publishing_materials",
]
