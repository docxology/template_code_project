"""Shared import-path bootstrap for the pipeline scripts.

Locates the enclosing template monorepo (if any) without assuming a fixed
directory depth, and adds the project source tree, the vendored template SDK
(``_template_resources``), and the monorepo root to ``sys.path``.
"""

from __future__ import annotations

import sys
from pathlib import Path


def template_repo_root(project_root: Path) -> Path | None:
    """Return the enclosing template repository root, if one exists."""
    for parent in project_root.parents:
        if (parent / "infrastructure").is_dir() and (parent / "pyproject.toml").is_file():
            return parent
    return None


def configure_paths(project_root: Path) -> None:
    """Make project, vendored SDK, and monorepo-root imports resolvable."""
    candidates = [
        project_root,
        project_root / "src",
        project_root / "_template_resources",
    ]
    repo_root = template_repo_root(project_root)
    if repo_root is not None:
        candidates.append(repo_root)
    for candidate in candidates:
        path_text = str(candidate)
        if candidate.is_dir() and path_text not in sys.path:
            sys.path.insert(0, path_text)


def require_infrastructure(script_name: str) -> None:
    """Exit with an actionable message when the template SDK is unavailable."""
    try:
        import infrastructure  # noqa: F401
    except ImportError as exc:  # pragma: no cover - environment specific
        raise SystemExit(
            f"{script_name}: the template SDK ('infrastructure') is not available. "
            "Run `uv sync --locked` in the project root, or run from the template monorepo."
        ) from exc
