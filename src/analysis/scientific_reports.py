"""Compatibility shim: re-exports :mod:`template_code_project.analysis.scientific_reports`."""

from __future__ import annotations

from template_code_project.analysis.scientific_reports import (
    BENCHMARK_TIMING_POLICY as BENCHMARK_TIMING_POLICY,
    _benchmark_timings as _benchmark_timings,
    _canonical_benchmark_payload as _canonical_benchmark_payload,
    _stability_score_from_runs as _stability_score_from_runs,
    register_figure as register_figure,
    run_performance_benchmarking as run_performance_benchmarking,
    run_stability_analysis as run_stability_analysis,
    save_validation_report as save_validation_report,
    validate_generated_outputs as validate_generated_outputs,
)

__all__ = [
    "BENCHMARK_TIMING_POLICY",
    "_benchmark_timings",
    "_canonical_benchmark_payload",
    "_stability_score_from_runs",
    "register_figure",
    "run_performance_benchmarking",
    "run_stability_analysis",
    "save_validation_report",
    "validate_generated_outputs",
]
