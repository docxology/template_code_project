"""Compatibility shim: re-exports :mod:`template_code_project.figures.scientific_complexity`."""

from __future__ import annotations

from template_code_project.figures.scientific_complexity import (
    BACKEND_PROFILES as BACKEND_PROFILES,
    BackendProfile as BackendProfile,
    compare_profiles_at_alpha as compare_profiles_at_alpha,
    compute_complexity_profile as compute_complexity_profile,
    compute_contraction_factor as compute_contraction_factor,
    compute_theoretical_complexity as compute_theoretical_complexity,
    generate_complexity_visualization as generate_complexity_visualization,
    optimal_step_size as optimal_step_size,
    profile_stable_region as profile_stable_region,
)

__all__ = [
    "BACKEND_PROFILES",
    "BackendProfile",
    "compare_profiles_at_alpha",
    "compute_complexity_profile",
    "compute_contraction_factor",
    "compute_theoretical_complexity",
    "generate_complexity_visualization",
    "optimal_step_size",
    "profile_stable_region",
]
