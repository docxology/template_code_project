# template_code_project — repository overview (resolved source summary)

`template_code_project` is the canonical code-driven computational research
exemplar for docxology/template: optimization algorithms in `src/`, deterministic
numerical experiments and figure generation through thin `scripts/`
orchestrators, a pytest suite enforcing >=90% coverage with no mocks, and a
manuscript that reports computed results.

## Structure

- `src/` — optimization/analysis package modules (`analysis`, figures,
  configuration, dashboard, reporting helpers) and the `template_code_project`
  package namespace.
- `scripts/` — thin orchestrators: preflight, optimization analysis, benchmark
  stage, connector search, provenance record, manuscript variable generation,
  dashboard and API-docs generation.
- `tests/` — zero-mock suite split across core, analysis, dashboard, figures,
  and pipeline tests.
- `docs/manuscript/` — manuscript sources and metadata; `docs/` — operating,
  style, syntax, rendering, and testing guides.

## Verification

Run from the standalone repository root with uv and Python 3.14+:

```bash
uv sync --locked --extra dev
uv run --no-sync pytest -q
```

The publication build sequence is recorded in `AGENTS.md` and
`docs/rendering_pipeline.md`; the current intended release is v3.0.0
(unreleased), with last published release v2.5.2 and concept DOI
10.5281/zenodo.20417136. This overview plus the listed introduction,
conclusion, scope, and reference sections are the placeholder-free
repository-standard view; the full hydrated manuscript stays under
`docs/manuscript/`.
