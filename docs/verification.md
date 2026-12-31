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
| Versioning | `pyproject.toml`, `CITATION.cff`, `codemeta.json`, `.zenodo.json`, manuscript config, and `CHANGELOG.md` agree on `3.0.0`. The DOI history retains the last published version, 2.5.2. |
| CI | `.github/workflows/ci.yml` runs a locked sync and pytest suite |

## Container reference

The vendored `_template_resources/infrastructure/docker/` assets are
reference-only. `docker-compose.yml` expects the canonical
`<project>/infrastructure/docker/` layout with root `pyproject.toml`,
`uv.lock`, and `.python-version` (pinned `3.14`). Materialize the directory
before invoking Compose, as documented in
[`_template_resources/infrastructure/docker/README.md`](../_template_resources/infrastructure/docker/README.md).
`tests/test_docker_reference_inputs.py` checks the Dockerfile dependency
`COPY` inputs, root runtime pin, and materialized Compose build context
offline. An actual container build requires Docker and network access and is
not exercised by the test suite.

## Experiment checks

The loader requires positive iteration limits, tolerances and step sizes.
One invalid step resets its entire grid to the exemplar default and logs the
field. Starting points and quadratic coefficients may be zero or negative.
A missing convergence tolerance inherits the validated tolerance.

After running `python scripts/optimization_analysis.py`, compare the iteration
count in `output/citations/optimization_metadata.json` and
`output/citations/publication_summary.md` with the best step's result in
`output/data/optimization_results.csv`. Only completed updates count. A sole
converging variant is both the fastest and the slowest.

## Expected results

The test suite passes and `check_compliance.py --root .` reports all required checks passed. The full publication build additionally uses the pinned docxology/template infrastructure.
