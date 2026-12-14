---
name: random_forest_implementation
description: RF baseline setup — R randomForest (local 4.7-1.2; Novoloaca 4.7-1); defaults ntree 500, mtry sqrt(p)/p/3, nodesize 1/5; tune mtry + nodesize per repetition via inner CV + OOB; shared by BlockForest and stacking base learners
metadata:
  type: stat-fact
---

- Package: R `randomForest`; Novoloaca used 4.7-1; installed locally 4.7-1.2 (verified 2026-12-11).
- Defaults (`randomForest.default`): `ntree = 500`; `mtry = floor(sqrt(p))` classification (factor y) / `max(floor(p/3), 1)` regression; `nodesize = 1` classification / `5` regression; `importance = FALSE`; `sampsize = n` (bootstrap); `strata` none.
Ordered steps:
1. X = samples x features (concatenated blocks for RF_Concat; one block for single-view); y factor for classification.
2. Inside each outer training fold: tune `mtry` (variables sampled per split) and `nodesize` (min leaf size) on a grid, as recommended by Hastie et al. (Elements of Statistical Learning); score each setting by OOB error (`fit$err.rate[ntree, "OOB"]`) or inner CV. **Modifiable:** grid (e.g. mtry multiples of sqrt(p); nodesize 1, 5, 10), ntree.
3. Refit on full training fold w/ best setting; predict outer test fold: `predict(fit, newdata = Xtest, type = "prob")`.
4. Imbalance: `strata = y, sampsize = rep(min(table(y)), nlevels(y))` for balanced bootstrap. **Modifiable.** (pkg option; not used by Novoloaca, who note RF baselines handle imbalance poorly → [[random_forest_use_case]]).
- Built-in helper `tuneRF(x, y, mtryStart, ntreeTry = 50, stepFactor = 2, improve = 0.05, doBest = FALSE)` tunes mtry only, by OOB.
- Same tuning used for BlockForest in Novoloaca ([[blockforest_implementation]]) and stacked-generalization base learners ([[stacked_generalization_implementation]]).
- Outer evaluation must be nested → [[nested_cv_supervised_integration]].
- Alternative RSF baseline tuning (Hornung2019-mb): grid mtry in {0.1, 0.25, 0.5, 1, 2} x sqrt(p); 1500-tree forest per value; pick lowest OOB error; refit 2000 trees. Log-rank split criterion w/ extremely randomized trees (1 random split point per variable) for speed. RF fairly robust to mtry choice (Probst 2018), block-specific params of variants less so. Herrmann used ranger w/ `tuneRanger::tuneMtryfast`, min node size 3 (ranger default).

**Source:** Novoloaca2024-mq p.3, p.6; Hornung2019-mb p.6, p.14-15; Herrmann2021-pt p.5; pkg randomForest 4.7-1.2 formals (verified locally 2026-12-11)
