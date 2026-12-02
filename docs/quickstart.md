# Quick start

Use a fresh checkout of Template Code Project. Install Git and uv for the
commands below. Use the project’s locked Python 3.15 environment for the
optimizer, analysis, tests, and manuscript hydration. The pinned Template
checkout uses Python 3.14 to render and validate readers. The standalone
package supports Python 3.12 and later.
[Project checkout](https://github.com/docxology/template_code_project) ·
[Install uv](https://docs.astral.sh/uv/)

## Run the optimizer

From the project root, solve a two-dimensional quadratic with the locked
Python environment. The optimum is `[1. 1.]`.

```bash
uv run --locked --python 3.15 python - <<'PY'
import numpy as np

from template_code_project import gradient_descent, make_quadratic_problem

objective, gradient = make_quadratic_problem()
result = gradient_descent(
    np.zeros(2), objective, gradient, max_iterations=10, step_size=1.0
)
assert result.converged
np.testing.assert_allclose(result.solution, [1.0, 1.0])
print(result.solution)
PY
```

## Prepare a manuscript checkout

Use a committed source revision. The pinned renderer reads the canonical
manuscript from a project checkout in its `projects/working/` directory.
The following commands prepare that checkout and generate the analysis
and dashboard. Keep the same shell open for the rendering and testing steps.

```bash
project_root="$(pwd)"
template_root="$(mktemp -d)"
render_project="$template_root/projects/working/template_code_project"

(
  set -e
  test -n "$template_root"
  git clone https://github.com/docxology/template "$template_root"
  git -C "$template_root" checkout --detach 87704feae0a4490ef7dad9c931d268e8c30273c2
  (cd "$template_root" && uv sync --locked --no-dev --python 3.14)

  mkdir -p "$template_root/projects/working"
  git clone "$project_root" "$render_project"
  cd "$render_project"
  if [ -d output ]; then
    mv output "$template_root/published-code-project-output"
  fi
  uv sync --locked --no-dev --no-install-project --python 3.15
  .venv/bin/python scripts/optimization_analysis.py
  .venv/bin/python scripts/build_dashboard.py
)
```

Stage 03 uses the registered project’s `.venv` to hydrate manuscript variables.
The manuscript reports the Python and NumPy versions used for analysis.

Change the demonstration inputs under `experiment:` and update the
numbered Markdown sections in the source checkout. Commit the changes
before preparing a new manuscript checkout. [Manuscript config](manuscript/config.yaml) ·
[Source map](manuscript/README.md)

## Build the first HTML reader

Install Pandoc and a compatible pandoc-crossref. From the prepared checkout,
use the same format selection for rendering and validation. Stage 03 hydrates
the manuscript from the fresh analysis results. [pandoc-crossref releases](https://github.com/lierdakil/pandoc-crossref/releases)

```bash
(
  cd "$template_root" || exit
  export ENABLE_PDF=0 ENABLE_SLIDES=0 ENABLE_HTML=1 ENABLE_DOCX=0 ENABLE_EPUB=0
  uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/template_code_project &&
  uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/template_code_project
)
```

Open `output/web/index.html` inside `$render_project`. Check
`output/reports/validation_report.md` for the rendered-reader results and
`output/web/dashboard.html` for the analysis dashboard.

## Build the release readers

Install XeLaTeX, the pinned TeX prerequisites, and the JuliaMono v0.63.2 TTF
family. Confirm that `kpsewhich JuliaMono-Regular.ttf` resolves the font.
Prepare a fresh manuscript checkout and run the stages with the formats in
the manuscript config. The release build includes PDF, HTML, slides, DOCX,
and EPUB. [Pinned TeX requirements](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/README.md#L565-L574) ·
[JuliaMono](https://github.com/cormullion/juliamono/releases/tag/v0.63.2)

```bash
(
  cd "$template_root" &&
  uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/template_code_project &&
  uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/template_code_project
)
```

The combined PDF is `output/pdf/template_code_project_combined.pdf`.
Use the validation report and output inventory when reviewing the release
readers. [Rendering pipeline](rendering_pipeline.md) ·
[Output inventory](output_inventory.md) · [Troubleshooting](troubleshooting.md)

## Run the development tests

Run the locked coverage check from the source checkout. The pinned Template
checkout supplies the analysis and reporting infrastructure.

```bash
(
  cd "$project_root" || exit
  export PYTHONPATH="$template_root${PYTHONPATH:+:$PYTHONPATH}"
  uv run --locked --extra dev --python 3.15 pytest tests/ --cov --cov-config=pyproject.toml --cov-fail-under=90
)
```
