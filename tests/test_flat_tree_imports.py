"""Smoke guards for the flat compatibility tree imports.

The flat ``src/*.py`` modules re-export the canonical package implementation.
These tests fail loudly if a re-export drifts and breaks import-time resolution
or starts returning a different implementation.
"""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_flat_tree_reexports_canonical_objects() -> None:
    """Every supported flat path must resolve to the canonical package object."""
    import src.dashboard as flat_dashboard
    import src.experiment_config as flat_experiment_config
    import src.manuscript_variables as flat_manuscript_variables
    import src.optimizer as flat_optimizer
    import src.project_paths as flat_project_paths
    import src.sweeps as flat_sweeps
    from template_code_project.core import (
        experiment_config as canonical_experiment_config,
    )
    from template_code_project.core import (
        manuscript_variables as canonical_manuscript_variables,
    )
    from template_code_project.core import optimizer as canonical_optimizer
    from template_code_project.core import project_paths as canonical_project_paths
    from template_code_project.core import sweeps as canonical_sweeps
    from template_code_project.dashboard import dashboard as canonical_dashboard

    assert flat_optimizer.gradient_descent is canonical_optimizer.gradient_descent
    assert flat_optimizer.OptimizationResult is canonical_optimizer.OptimizationResult
    assert (
        flat_experiment_config.ExperimentConfig
        is canonical_experiment_config.ExperimentConfig
    )
    assert (
        flat_experiment_config.load_experiment_config
        is canonical_experiment_config.load_experiment_config
    )
    assert (
        flat_manuscript_variables.generate_variables
        is canonical_manuscript_variables.generate_variables
    )
    assert (
        flat_project_paths.manuscript_config_path
        is canonical_project_paths.manuscript_config_path
    )
    assert flat_sweeps.run_alpha_sweep is canonical_sweeps.run_alpha_sweep
    assert flat_dashboard.CFG_DEFAULT == canonical_dashboard.CFG_DEFAULT


def test_flat_tree_defaults_match_canonical_package(tmp_path: Path) -> None:
    """Empty-config defaults must be identical through both import paths."""
    from src.experiment_config import load_experiment_config as flat_load
    from template_code_project.core.experiment_config import (
        load_experiment_config as canonical_load,
    )

    flat_cfg = flat_load(tmp_path)
    canonical_cfg = canonical_load(tmp_path)
    assert flat_cfg == canonical_cfg
    assert flat_cfg.step_sizes == canonical_cfg.step_sizes
    assert flat_cfg.max_iterations == canonical_cfg.max_iterations


def test_manuscript_config_path_resolves_to_existing_file() -> None:
    """The shared helper must point at the checked-in manuscript config."""
    from src.project_paths import manuscript_config_path

    config_path = manuscript_config_path(PROJECT_ROOT)
    assert config_path == PROJECT_ROOT / "docs" / "manuscript" / "config.yaml"
    assert config_path.is_file()


def test_every_flat_compatibility_shim_uses_explicit_reexports() -> None:
    """Every compatibility shim must use explicit imports and preserve identity."""
    import ast
    import importlib

    shims = [
        path
        for path in sorted((PROJECT_ROOT / "src").rglob("*.py"))
        if path.read_text(encoding="utf-8").startswith('"""Compatibility shim')
    ]
    assert len(shims) >= 20
    for path in shims:
        text = path.read_text(encoding="utf-8")
        assert "import *" not in text, path
        relative = path.relative_to(PROJECT_ROOT).with_suffix("")
        parts = list(relative.parts)
        if parts[-1] == "__init__":
            parts = parts[:-1]
        module_name = ".".join(parts)
        shim = importlib.import_module(module_name)
        target = None
        for node in ast.parse(text).body:
            if (
                isinstance(node, ast.ImportFrom)
                and node.module
                and node.module.startswith("template_code_project")
            ):
                target = importlib.import_module(node.module)
                break
        assert target is not None, path
        assert getattr(shim, "__all__", None), path
        for name in shim.__all__:
            assert getattr(shim, name) is getattr(target, name), (path, name)
