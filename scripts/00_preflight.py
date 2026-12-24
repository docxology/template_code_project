#!/usr/bin/env python3
"""Pre-flight check for manuscript rendering prerequisites."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

try:
    from ._bootstrap import configure_paths, require_infrastructure
except ImportError:  # pragma: no cover — direct script execution
    from _bootstrap import configure_paths, require_infrastructure

configure_paths(PROJECT_ROOT)
require_infrastructure("00_preflight.py")

from infrastructure.rendering.preflight import run_manuscript_preflight  # noqa: E402


def main() -> int:
    """CLI entry point."""
    manuscript_dir = PROJECT_ROOT / "docs" / "manuscript"
    ok, message = run_manuscript_preflight(manuscript_dir)
    if ok:
        return 0
    sys.stderr.write(message)
    return 1


if __name__ == "__main__":
    sys.exit(main())
