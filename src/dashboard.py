"""Compatibility shim: re-exports :mod:`template_code_project.dashboard.dashboard`."""

from __future__ import annotations

from template_code_project.dashboard.dashboard import (
    CFG_DEFAULT as CFG_DEFAULT,
    DATA_DIR as DATA_DIR,
    OUTPUT as OUTPUT,
    PROJECT_ROOT as PROJECT_ROOT,
    REP_DIR as REP_DIR,
    REPO_ROOT as REPO_ROOT,
    WEB_DIR as WEB_DIR,
    build_dashboard_html as build_dashboard_html,
    cli_main as cli_main,
    parse_dashboard_args as parse_dashboard_args,
)

__all__ = [
    "CFG_DEFAULT",
    "DATA_DIR",
    "OUTPUT",
    "PROJECT_ROOT",
    "REP_DIR",
    "REPO_ROOT",
    "WEB_DIR",
    "build_dashboard_html",
    "cli_main",
    "parse_dashboard_args",
]
