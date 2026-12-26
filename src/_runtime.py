"""Compatibility shim: re-exports :mod:`template_code_project.core._runtime`."""

from __future__ import annotations

from template_code_project.core._runtime import (
    experiment_config as experiment_config,
    get_logger as get_logger,
    project_root as project_root,
    save_figure_data as save_figure_data,
    read_analysis_bytes as read_analysis_bytes,
    write_analysis_bytes as write_analysis_bytes,
    analysis_metadata_observation as analysis_metadata_observation,
    retain_analysis_metadata as retain_analysis_metadata,
    save_analysis_figure as save_analysis_figure,
)

__all__ = [
    "experiment_config",
    "get_logger",
    "project_root",
    "save_figure_data",
    "read_analysis_bytes",
    "write_analysis_bytes",
    "analysis_metadata_observation",
    "retain_analysis_metadata",
    "save_analysis_figure",
]
