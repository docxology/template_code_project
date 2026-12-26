"""Compatibility shim: re-exports :mod:`template_code_project.analysis.pipeline`."""

from __future__ import annotations

from template_code_project.analysis.pipeline import (
    extract_optimization_metadata as extract_optimization_metadata,
    generate_citations_from_metadata as generate_citations_from_metadata,
    register_figure as register_figure,
    run_convergence_experiment as run_convergence_experiment,
    run_performance_benchmarking as run_performance_benchmarking,
    run_stability_analysis as run_stability_analysis,
    save_optimization_results as save_optimization_results,
    save_publishing_materials as save_publishing_materials,
    save_validation_report as save_validation_report,
    validate_generated_outputs as validate_generated_outputs,
)

__all__ = [
    "extract_optimization_metadata",
    "generate_citations_from_metadata",
    "register_figure",
    "run_convergence_experiment",
    "run_performance_benchmarking",
    "run_stability_analysis",
    "save_optimization_results",
    "save_publishing_materials",
    "save_validation_report",
    "validate_generated_outputs",
]
