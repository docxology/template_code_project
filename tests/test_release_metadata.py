"""Check software catalog records against the intended package version."""

import json
import tomllib
from pathlib import Path

import yaml

from template_code_project import __version__


def test_catalog_versions_match_the_package() -> None:
    root = Path(__file__).resolve().parents[1]
    project = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    version = project["project"]["version"]
    assert __version__ == version
    citation = yaml.safe_load((root / "CITATION.cff").read_text(encoding="utf-8"))
    assert citation["version"] == version
    for filename in ("codemeta.json", ".zenodo.json"):
        record = json.loads((root / filename).read_text(encoding="utf-8"))
        assert record["version"] == version, filename
