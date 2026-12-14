---
name: stacked_generalization_framework
description: Stacking/super learner theory — oracle property at large n; convex combination for stability; multi-omic per-block extension may break original theory
metadata:
  type: stat-fact
---

- Original stacking/super learner: multiple predictors on single dataset, meta-learner combines their (out-of-fold) predictions.
- van der Laan 2007: with large n, super learner performs at least as well as best individual predictor (oracle property).
- Convex combination (non-negative weights, sum 1) motivated by theory + improved stability.
- Multi-omic extension (Ghaemi 2019): single learner (Elastic Net) applied independently per block → original theory may no longer hold. Consistent w/ benchmark underperformance vs RF_Max_Single_View ([[stacked_generalization_use_case]]).
- Ghaemi meta-learner = EN on per-block out-of-fold predictions → weighted average of block models, weights = EN coefficients (unconstrained; not convex). Meta-L1 can drop whole blocks. R option to force non-negative weights: `glmnet(..., lower.limits = 0)` (default `-Inf`; not used by Ghaemi; pkg docs glmnet 5.2, verified 2026-12-11).

**Source:** Novoloaca2024-mq p.4, p.6; Ghaemi2019-nb p.3, p.5; pkg docs glmnet 5.2 (verified 2026-12-11)
