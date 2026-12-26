"""Compatibility shim: re-exports :mod:`template_code_project.core.project_paths`."""

from __future__ import annotations

from template_code_project.core.project_paths import (
    sys as sys,
    Iterator as Iterator,
    contextmanager as contextmanager,
    ContextVar as ContextVar,
    Path as Path,
    manuscript_config_path as manuscript_config_path,
    project_root_context as project_root_context,
    resolve_project_root as resolve_project_root,
    project_output_dirs as project_output_dirs,
)

from template_code_project.core.project_paths import _DEFAULT_ROOT as _DEFAULT_ROOT

__all__ = [
    "sys",
    "Iterator",
    "contextmanager",
    "ContextVar",
    "Path",
    "manuscript_config_path",
    "project_root_context",
    "resolve_project_root",
    "project_output_dirs",
]
