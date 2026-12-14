---
name: block_penalized_lasso_framework
description: Penalized Cox regression for multi-omics — standard Lasso, TS IPF-Lasso (block-specific penalty factors), priority-Lasso (sequential blocks with offsets), sparse group Lasso, GRridge; objectives, tuning, limits
metadata:
  type: stat-fact
---

All: maximize Cox partial likelihood minus penalty to handle p ≫ n.
- Lasso: L1 penalty λ; sparse; #nonzero ≤ n; λ by CV; no block structure → low-dimensional blocks (clinical, miRNA) get lost among ~100k molecular features.
- IPF-Lasso: separate penalty λ_m per block (penalty factors) → blocks penalized differently. Two-step (TS) variant: step 1 fits per-block (or combined) ridge/Lasso, step-2 penalty factor per block = 1 / mean |step-1 coef| (ipflasso docs); blocks with zero mean coef excluded. Herrmann step-1 settings → [[ipf_lasso_implementation]].
- Priority-Lasso: user-defined block priority order; Lasso on block 1, its linear predictor = offset for Lasso on block 2, etc. Block 1 can be unpenalized (clinical). Order choice without domain knowledge + CV-estimated offsets → [[priority_lasso_implementation]].
- Sparse group Lasso (SGL): convex mix of Lasso + group-Lasso (α = 0.95 recommended) → feature- and group-level sparsity; days per fit at p ~100k → excluded from benchmark.
- GRridge: adaptive group-regularized ridge using co-data (e.g. external p-values; blocks as groups); post-hoc selection from heavy-tailed coefficients; not built for block selection.
- Benchmark performance, sparsity, failure rates → [[survival_multiomics_benchmark_verdict]]. R calls → [[ipf_lasso_implementation]], [[priority_lasso_implementation]].
- Assumption: proportional hazards, linear predictor. Limits: plain Lasso unstable on low-event data; block-aware variants more stable but much slower.

**Source:** Herrmann2021-pt p.3-8; pkg docs ipflasso (CRAN refman, not installed, verified 2026-12-11)
