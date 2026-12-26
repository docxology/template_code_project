"""Compatibility shim: re-exports :mod:`template_code_project.core.manuscript_variables`."""

from __future__ import annotations

from template_code_project.core.manuscript_variables import (
    csv as csv,
    hashlib as hashlib,
    json as json,
    math as math,
    os as os,
    platform as platform,
    stat as stat,
    sys as sys,
    datetime as datetime,
    timezone as timezone,
    StringIO as StringIO,
    Path as Path,
    Any as Any,
    np as np,
    yaml as yaml,
    logger as logger,
    RequiredAnalysisInputUnavailable as RequiredAnalysisInputUnavailable,
    generate_variables as generate_variables,
    save_variables as save_variables,
)

from template_code_project.core.manuscript_variables import (
    _load_config as _load_config,
    _load_optimization_results as _load_optimization_results,
)

__all__ = [
    "csv",
    "hashlib",
    "json",
    "math",
    "os",
    "platform",
    "stat",
    "sys",
    "datetime",
    "timezone",
    "StringIO",
    "Path",
    "Any",
    "np",
    "yaml",
    "logger",
    "RequiredAnalysisInputUnavailable",
    "generate_variables",
    "save_variables",
]
