"""Compatibility shim: re-exports :mod:`template_code_project.analysis._infra`."""

from __future__ import annotations

from template_code_project.analysis._infra import (
    FigureManager as FigureManager,
    InteractiveDashboard as InteractiveDashboard,
    Invariant as Invariant,
    Panel as Panel,
    ProgressBar as ProgressBar,
    PublicationMetadata as PublicationMetadata,
    ScriptExecutionError as ScriptExecutionError,
    SystemHealthChecker as SystemHealthChecker,
    TemplateError as TemplateError,
    ValidationError as ValidationError,
    benchmark_function as benchmark_function,
    build_api_index as build_api_index,
    check_numerical_stability as check_numerical_stability,
    generate_citation_apa as generate_citation_apa,
    generate_citation_bibtex as generate_citation_bibtex,
    generate_citation_mla as generate_citation_mla,
    generate_markdown_table as generate_markdown_table,
    get_logger as get_logger,
    log_success as log_success,
    verify_output_integrity as verify_output_integrity,
)

__all__ = [
    "FigureManager",
    "InteractiveDashboard",
    "Invariant",
    "Panel",
    "ProgressBar",
    "PublicationMetadata",
    "ScriptExecutionError",
    "SystemHealthChecker",
    "TemplateError",
    "ValidationError",
    "benchmark_function",
    "build_api_index",
    "check_numerical_stability",
    "generate_citation_apa",
    "generate_citation_bibtex",
    "generate_citation_mla",
    "generate_markdown_table",
    "get_logger",
    "log_success",
    "verify_output_integrity",
]
