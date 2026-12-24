"""Smoke guards for the flat compatibility tree imports.

The flat ``src/*.py`` modules re-export the canonical package implementation.
These tests fail loudly if a re-export drifts and breaks import-time resolution.
"""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_flat_tree_modules_import() -> None:
    """Every public flat module must import without error."""
    import src.dashboard
    import src.experiment_config
    import src.manuscript_variables
    import src.project_paths

    assert src.dashboard.CFG_DEFAULT.name == "config.yaml"
    assert src.experiment_config.ExperimentConfig is not None
    assert src.manuscript_variables.generate_variables is not None


def test_manuscript_config_path_resolves_to_existing_file() -> None:
    """The shared helper must point at the checked-in manuscript config."""
    from src.project_paths import manuscript_config_path

    config_path = manuscript_config_path(PROJECT_ROOT)
    assert config_path == PROJECT_ROOT / "docs" / "manuscript" / "config.yaml"
    assert config_path.is_file()
