"""Compatibility shim: re-exports :mod:`template_code_project.core.experiment_config`."""

from __future__ import annotations

from template_code_project.core.experiment_config import (
    logging as logging,
    math as math,
    dataclass as dataclass,
    Path as Path,
    Any as Any,
    np as np,
    yaml as yaml,
    OptimizerSweepConfig as OptimizerSweepConfig,
    manuscript_config_path as manuscript_config_path,
    logger as logger,
    ExperimentConfig as ExperimentConfig,
    load_experiment_config as load_experiment_config,
)

from template_code_project.core.experiment_config import (
    _DEFAULT_MAX_ITERATIONS as _DEFAULT_MAX_ITERATIONS,
)

__all__ = [
    "logging",
    "math",
    "dataclass",
    "Path",
    "Any",
    "np",
    "yaml",
    "OptimizerSweepConfig",
    "manuscript_config_path",
    "logger",
    "ExperimentConfig",
    "load_experiment_config",
]
