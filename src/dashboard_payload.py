"""Compatibility shim: re-exports :mod:`template_code_project.dashboard.dashboard_payload`."""

from __future__ import annotations

from template_code_project.dashboard.dashboard_payload import (
    DASHBOARD_PAYLOAD_SCHEMA_VERSION as DASHBOARD_PAYLOAD_SCHEMA_VERSION,
    DashboardPayloadError as DashboardPayloadError,
    compute_payload as compute_payload,
    load_yaml_defaults as load_yaml_defaults,
    to_diagonal_A as to_diagonal_A,
    validate_dashboard_payload as validate_dashboard_payload,
)

__all__ = [
    "DASHBOARD_PAYLOAD_SCHEMA_VERSION",
    "DashboardPayloadError",
    "compute_payload",
    "load_yaml_defaults",
    "to_diagonal_A",
    "validate_dashboard_payload",
]
