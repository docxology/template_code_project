# Verification — template_code_project

Run from a standalone checkout with uv and Python 3.14+:

```bash
uv sync --locked --extra dev
uv run --no-sync pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `uv run --no-sync pytest -q` (zero-mock project suite; >=90% source coverage gate) |
| Manuscript | `docs/manuscript/config.yaml` files list (overview + existing clean sections), all placeholder-free; render via `docs/rendering_pipeline.md` |
| Versioning | `3.0.0` intended version across `pyproject.toml`, `CITATION.cff`, manuscript config, `CHANGELOG.md`; last published v2.5.2 DOI history retained |
| CI | `.github/workflows/ci.yml` runs a locked sync and pytest suite |

## Expected results

The test suite passes and `check_compliance.py --root .` reports all required checks passed. The full publication build additionally uses the pinned docxology/template infrastructure.
