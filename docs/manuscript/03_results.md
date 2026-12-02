# Results {#sec:results}

The results come from `scripts/optimization_analysis.py` and are read from its CSV, figures, and JSON reports. The manuscript inserts the quantitative tables and summaries during hydration.

## Convergence Analysis

### Convergence Trajectories

[@fig:convergence] compares gradient-descent trajectories from the configured initial point $x_0 = {{CONFIG_INITIAL_POINT}}$. The update is $x_{k+1} = x_k - \alpha \nabla f(x_k)$.

![Objective value $f(x_k)$ versus iteration $k$ at {{CONFIG_NUM_STEP_SIZES}} configured step sizes. The plot uses the objective histories returned by the same `gradient_descent()` runs recorded in [@tbl:opt_results]. The y-axis limits keep the contracting trajectories visible. The dashed reference marks the analytic optimum $f(x^\ast)={{RESULT_OPTIMUM_F}}$.](../../output/figures/convergence_plot.png){#fig:convergence}

**Key observations from [@fig:convergence]:**

1. **Fastest termination**. The row for $\alpha={{RESULT_BEST_STEP_SIZE}}$ records {{RESULT_MIN_ITERATIONS}} iteration(s). [@tbl:opt_results] gives the convergence flag and reason for every termination.
2. **Agency categories**. The grid samples conservative ($\alpha<0.3$), near-optimal ($0.3\leq\alpha\leq1$), aggressive ($1<\alpha<2$), and unstable ($\alpha\geq2$) settings.
3. **Stability boundary**. On the unit Hessian, $0<\alpha<2$ contracts. At $\alpha=2$ a nonzero error oscillates without decay, and for $\alpha>2$ it grows.

### Step Size Sensitivity Analysis

[@fig:step_sensitivity] examines how the choice of step size affects the convergence path and solution quality. The analysis reveals the trade-off between convergence speed and numerical stability.

![Sensitivity sweep on the separate stable grid defined in `src/template_code_project/core/sweeps.py`. Left, iterations at termination compared with the configured cap $N_{\max}={{CONFIG_MAX_ITERATIONS}}$. Reaching the cap can leave a nonzero error. Right, final objective values against the initial and analytic optimum references.](../../output/figures/step_size_sensitivity.png){#fig:step_sensitivity}

## Convergence Rate Analysis

### Theoretical vs Empirical Convergence

Modern convergence analysis builds on foundational work in gradient methods [@nesterov2013gradient].

[@fig:convergence_rate] provides a comparative analysis of convergence rates across different step sizes, validating theoretical predictions against empirical results.

![Absolute objective error $|f(x_k)-f(x^\ast)|$ on a logarithmic y-axis. For the unit-Hessian example, a nonzero error has slope $2\log_{10}\rho(\alpha)$ until numerical precision limits the comparison. The exact step $\alpha=1$ makes the error zero in one update. The dashed line shows the configured plotting reference $\varepsilon={{CONFIG_CONVERGENCE_TOL}}$.](../../output/figures/convergence_rate_comparison.png){#fig:convergence_rate}

For the unit Hessian $A=I$ (with $A=1$ in the scalar example), the optimum is $x^\ast=b$ and one fixed-step update gives
$$
x_{k+1} - x^\ast = (1 - \alpha)(x_k - x^\ast),
$$ {#eq:scalar_linear_update}
The Euclidean error norm is multiplied by $\rho(\alpha)=|1-\alpha|$ at each update. The objective gap is $\tfrac12\|x_k-x^\ast\|_2^2$, so
$$
f(x_{k+1})-f(x^\ast) = \rho(\alpha)^2\bigl(f(x_k)-f(x^\ast)\bigr).
$$ {#eq:convergence_bound}
These equalities hold in exact arithmetic at every iterate. For $0<\rho(\alpha)<1$, the objective-gap factor in [@eq:convergence_bound] explains the straight-line segments in [@fig:convergence_rate] above the roundoff floor.

Our experimental grid uses $\alpha \in \{{{CONFIG_STEP_SIZES_CSV}}\}$, spanning conservative, near-optimal, aggressive, and divergent regimes for $H = I$.

### Error Bounds

For a symmetric positive-definite Hessian, the fixed-step spectral factor $\rho(\alpha)$ bounds the error after $k\geq 1$ updates by [@eq:error_bound]:

$$
\|x_k-x^\ast\|_2 \leq \rho(\alpha)^k \|x_0-x^\ast\|_2.
$$ {#eq:error_bound}

For $A=I$ the bound is an equality by [@eq:scalar_linear_update]. For $0<\alpha<1$, the signed error shrinks without changing sign. For $1<\alpha<2$, it alternates while shrinking. [@tbl:opt_results] and [@fig:convergence; @fig:step_sensitivity; @fig:convergence_rate] ground these statements in the numbers produced by this repository run.

### Performance Metrics

For $x_0\ne x^\ast$, take a relative target $0<\epsilon<1$ and require $\|x_k-x^\ast\|_2\leq\epsilon\|x_0-x^\ast\|_2$. When $0<\rho(\alpha)<1$, the bound gives the following smallest guaranteed update count [@polyak1964some].

$$
k_\epsilon=\left\lceil \frac{\log(\epsilon)}{\log(\rho(\alpha))} \right\rceil.
$$ {#eq:iteration_complexity}

This count is exact for the unit Hessian. When $\rho(\alpha)=0$, one update reaches the minimizer. An initial point at the minimizer needs zero updates. When $\rho(\alpha)\geq 1$, the bound gives no finite worst-case guarantee of meeting the relative target. The convergence flag in [@tbl:opt_results] uses the configured absolute gradient tolerance and iteration cap.

The generated summary uses $\rho(\alpha)=|1-\alpha|$ and the fixed relative target in [@eq:iteration_complexity]. It labels noncontracting steps **divergent**.

{{RESULT_CONVERGENCE_FACTORS}}

## Quantitative Results

The optimization analysis writes `output/data/optimization_results.csv` through `template_code_project.analysis.experiments.save_optimization_results`, orchestrated by `scripts/optimization_analysis.py`. That CSV is the source of truth for [@tbl:opt_results]; the supported [`infrastructure.reporting`](https://github.com/docxology/template/blob/main/infrastructure/reporting/__init__.py) API supplies reusable pipeline and cross-project summaries. Rows follow `experiment.step_sizes` in `docs/manuscript/config.yaml`; the body rows below are injected at render time from that CSV (`RESULT_TABLE_ROWS` in `scripts/z_generate_manuscript_variables.py`).

| Step Size (α) | Final Solution | Objective Value | Iterations | Converged | Termination |
|---------------|----------------|-----------------|------------|-----------|-------------|
{{RESULT_TABLE_ROWS}}

: Gradient descent outcomes per configured step size: state at termination, iteration count capped by $N_{\max} = {{CONFIG_MAX_ITERATIONS}}$, the `converged` flag from `gradient_descent()` using $\|\nabla f\| < {{CONFIG_TOLERANCE}}$, and its structured termination reason. A `non_finite` row stops before an overflowing update is serialized and retains the last finite iterate. {#tbl:opt_results}

## Performance Analysis

### Convergence Speed

For the unit Hessian, moving a stable step closer to $\alpha=1$ reduces $\rho(\alpha)$ and can reduce the number of updates for a fixed relative error target.

### Solution Accuracy

{{RESULT_NUM_CONVERGED}} of {{CONFIG_NUM_STEP_SIZES}} tested step sizes met the configured gradient stopping rule:

- Target solution: $x = {{RESULT_OPTIMUM_X}}$ (relative error $< 10^{-4}$ for converged settings)
- Target objective: $f(x) = {{RESULT_OPTIMUM_F}}$ (absolute error $< {{CONFIG_CONVERGENCE_TOL}}$ for converged settings)

For a positive-definite quadratic, contraction requires $0 < \alpha < 2/\lambda_{\max}$. At the unit-Hessian boundary $\alpha=2$, the error alternates without contracting; for $\alpha>2$, it grows when the initial point is not already the optimum. The configured divergent runs therefore illustrate the instability region rather than uniform convergence.

## Algorithm Characteristics

### Strengths

- **Simplicity**: Easy to implement and understand
- **Generality**: Applicable to any differentiable objective function
- **Reliability**: Converges for convex functions under appropriate conditions

### Limitations

- **Step size sensitivity**: Performance depends critically on step size selection
- **Local convergence**: May converge to local minima in non-convex problems
- **Fixed step size**: No adaptation to problem characteristics

## Computational Performance

### Algorithm Complexity Visualization

[@fig:complexity] provides a visualization of the algorithm's computational characteristics, including time and space complexity analysis across different problem scales.

![Six-panel complexity diagnostic. The top panels show the recorded iteration counts and final objective errors. The middle panels compare the observed and theoretical update counts for reducing the objective gap to $1/e$ of its initial value and show the contraction factor $|1-\alpha|$. The bottom panels compare stability regions and contraction factors for the illustrated Hessian scales.](../../output/figures/algorithm_complexity.png){#fig:complexity}

For the illustrated quadratic with $H=LI$ and a nonoptimal start, the objective gap is multiplied by $\rho^2$ at each update. The plotted theoretical count is $\lceil\log(1/e)/(2\log\rho)\rceil$ for $0<\rho<1$, with one update for $\rho=0$ and no finite count for $\rho\geq1$. The observed series uses the first entry in each recorded objective history that meets the same target. Missing points denote a target that was not reached in the history or has no finite theoretical count.

The algorithm demonstrates efficient performance for small-scale optimization problems:

- **Time complexity**. The scalar example uses constant work per iteration. The dimensional benchmark uses a dense matrix-vector multiply, which takes $O(d^2)$ work per iteration.
- **Space complexity**. The dense matrix uses $O(d^2)$ storage. The optimizer also stores an objective history with one scalar per iteration.
- **Convergence**: Fastest at $\alpha = {{RESULT_BEST_STEP_SIZE}}$ ({{RESULT_MIN_ITERATIONS}} iteration), average {{RESULT_AVG_ITERATIONS}} iterations

The benchmark illustrates these relationships over the configured small dimensions.

### Performance Benchmarking

[@fig:benchmark] shows deterministic computational work and convergence iterations for `gradient_descent()` on identity-Hessian quadratics of dimension $d \in \{{{CONFIG_BENCHMARK_DIMS}}\}$.

![Deterministic dimensional benchmark from `generate_benchmark_visualization()`. Dimensions $d \in \{{{CONFIG_BENCHMARK_DIMS}}\}$ run on identity-Hessian quadratics with $\alpha=0.1$ and gradient tolerance $10^{-10}$. **Left**: the work proxy $d \times \text{iterations}$ counts the vector dimensions across the recorded iterations. **Right**: exact iterations to convergence. Wall-clock microseconds are intentionally excluded because they vary with hardware and host load. The similar iteration counts are expected because $\kappa(I_d)=1$ and the contraction factor $\rho=|1-\alpha|=0.9$ is dimension-independent.](../../output/figures/performance_benchmark.png){#fig:benchmark}

### Numerical Stability Analysis

[@fig:stability] maps the final objective error across {{CONFIG_NUM_STABILITY_STARTS}} configured starting points and {{CONFIG_NUM_STABILITY_STEPS}} configured step sizes.

![Numerical stability heatmap. Each of the {{CONFIG_STABILITY_CELLS}} cells shows $\log_{10}|f(x)-f(x^\ast)|$ at termination for one starting point and step size, with a lower floor for plotting. The configured iteration cap applies to every cell. The right panel shows the separate scalar objective stability score, {{STABILITY_SCORE}} out of 1.00.](../../output/figures/stability_analysis.png){#fig:stability}

### Performance Metrics Summary

**Iteration statistics (configured grid, including non-converged runs):**

- Smallest iteration count recorded: {{RESULT_MIN_ITERATIONS}}
- Largest iteration count recorded: {{RESULT_MAX_ITERATIONS}}
- Mean iterations across rows in [@tbl:opt_results]: {{RESULT_AVG_ITERATIONS}}

**Numerical Accuracy:**

- Solution precision: $< 10^{-4}$ relative error (for converged step sizes)
- Objective accuracy: $< {{CONFIG_CONVERGENCE_TOL}}$ absolute error (for converged step sizes)
- Gradient tolerance: $< {{CONFIG_TOLERANCE}}$ achieved for converged cases

## Validation

The implementation was validated through the comprehensive `tests/` suite:

- **Integration tests** verifying algorithm convergence and visualization pipelines.
- **Infrastructure tests** covering all underlying mechanisms across `infrastructure.reporting`, `infrastructure.validation`, and `infrastructure.rendering`.
- **Numerical accuracy** checks verified systematically using PyTest.

Passing the declared suite and its 90% coverage floor provides evidence for the tested core logic, convergence detection, and logging pathways. It does not prove correctness for every input or replace scientific validation.

## Discussion

The configured results distinguish convergence, iteration-cap termination, and non-finite updates. Iteration counts are not monotonic in step size: the unit-Hessian contraction factor $\rho(\alpha)=|1-\alpha|$ decreases toward $\alpha=1$ and increases afterward. Accuracy claims apply to converged rows; capped and unstable runs must retain their termination status. The generated table and figures document this finite sweep, not all possible objectives or parameter choices. The analysis pipeline integrates those results into manuscript outputs through the declared configuration and variable injection.

Successful generation and reference resolution establish this artifact path for the tested candidate; they do not establish absolute renderer reliability or replace visual inspection of its output.
