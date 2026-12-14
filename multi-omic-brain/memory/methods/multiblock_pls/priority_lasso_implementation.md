---
name: priority_lasso_implementation
description: priority-Lasso in R — prioritylasso(X, Y, family='cox', blocks, block1.penalization, lambda.type, cvoffset, mcontrol) signature/defaults; priority order choice; clinical-favoring config from Herrmann
metadata:
  type: stat-fact
---

Pkg prioritylasso (not installed → CRAN refman, verified 2026-12-11).
1. **Modifiable:** priority order = order of `blocks`: named list(bp1 = idx, bp2 = idx, ...), partition of 1:p; bp1 = highest priority. Prefer domain order (cheap/established blocks first). Without one, Herrmann ordered blocks by mean |coef| of separate per-block ridge fits; with that data-driven order, ibrier ≈ Kaplan–Meier.
2. Call: `prioritylasso(X, Y, weights, family = c("gaussian", "binomial", "cox"), type.measure, blocks, max.coef = NULL, block1.penalization = TRUE, lambda.type = "lambda.min", standardize = TRUE, nfolds = 10, foldid, cvoffset = FALSE, cvoffsetnfolds = 10, mcontrol = missing.control(), scale.y = FALSE, return.x = TRUE, ...)`. Set `family = "cox"` explicitly (default resolves to gaussian); Y = Surv object; cox → `type.measure = "deviance"` (partial likelihood).
3. Clinical favoring: clinical block first + `block1.penalization = FALSE` (unpenalized; recommended only when block-1 p < n). Error behaviour at p ≥ n unverified.
4. **Modifiable:** `lambda.type = "lambda.1se"` for sparser; `max.coef` caps coefficients per block; `cvoffset = TRUE` (CV-estimated offsets) slightly better but slower; Herrmann used FALSE.
5. Blockwise missing data: `mcontrol = missing.control(handle.missingdata = "none" | "ignore" | "impute.offset")`; default "none"; "ignore" drops samples missing the current block; "impute.offset" imputes their offset. Single missing values not supported. `cvoffset = TRUE` not supported with "ignore".
6. Predictions need new data on original X scale (coefs back-transformed; pkg source, unverified).
- Benchmark behaviour (Herrmann): selects from all blocks (~26 vars; ~30 when favoring clinical) → not group-sparse; more stable than plain Lasso on low-event data but slower (up to 50 h per fit); clinical-favoring variant lost to CoxBoost favoring.

**Source:** Herrmann2021-pt p.3, p.5, p.7-8; pkg docs prioritylasso (CRAN refman, not installed, verified 2026-12-11)
