# API index — template_code_project

The maintained interface map for the standalone exemplar:

| Area | Location |
| --- | --- |
| Optimization domain package | `src/template_code_project/` (package namespace and domain helpers) |
| Analysis and workflow | `src/analysis/{pipeline,workflow,experiments,scientific_reports,publishing}.py` |
| Figures and visualization config | `src/figures/`, `src/viz_config.py`, dashboard panels (`src/dashboard_panels.py`) |
| Configuration/documentation helpers | `src/experiment_config.py`, `src/documentation.py` |
| Scripts (thin orchestrators) | `scripts/00_preflight.py`, `04_benchmark_stage.py`, `08_connector_search.py`, `09_provenance_record.py`, `10_research_workflow.py`, `optimization_analysis.py`, `z_generate_manuscript_variables.py`, `build_dashboard.py`, `generate_api_docs.py` |

## Common commands

```bash
uv run python scripts/optimization_analysis.py
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/build_dashboard.py
python -m pytest tests/ -q
```

See `docs/architecture.md`, `docs/rendering_pipeline.md`, and
`docs/output_inventory.md` for detailed contracts.
