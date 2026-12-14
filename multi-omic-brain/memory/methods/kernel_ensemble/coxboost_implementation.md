---
name: coxboost_implementation
description: CoxBoost and mboost Cox boosting in R — cv.CoxBoost→CoxBoost with unpen.index for clinical, penalty default 9×events; glmboost(family=CoxPH()) + cvrisk k-fold (boost_control default mstop 100, nu 0.1); defaults and pitfalls
metadata:
  type: stat-fact
---

CoxBoost 1.5.3 (not installed, re-checked 2026-12-11 → CRAN source R/CoxBoost.R):
1. x = numeric matrix (dummy-code categorical clinical); time, status vectors.
2. **Modifiable:** clinical favoring: `unpen.index = <clinical column indices>` (mandatory, unpenalized, not standardized).
3. Tune steps: `cv.CoxBoost(time, status, x, maxstepno = 100, K = 10, type = c("verweij","naive"), folds = NULL, parallel = FALSE, ..., unpen.index = ...)` (extra args passed to CoxBoost); optimum in `$optimal.step`. Herrmann: maxstepno default 100, 10-fold CV.
4. Fit: `CoxBoost(time, status, x, unpen.index = NULL, standardize = TRUE, stepno = cv$optimal.step, penalty = 9*sum(status==1), criterion = "pscore", stepsize.factor = 1, ...)` (shown = defaults except stepno).
5. **Modifiable:** `penalty` (default 9 × #events; Herrmann kept default) or tune via `optimCoxBoostPenalty(time, status, x, minstepno = 50, maxstepno = 200, start.penalty = 9*sum(status==1), iter.max = 10, upper.margin = 0.05, ...)`; raise `maxstepno` if CV optimum hits 100.
- `K ≥ #events` → cv.CoxBoost switches to leave-one-out CV (needs ≥2 events).
mboost glmboost (not installed, re-checked 2026-12-11; CRAN source R/control.R + rdrr cvrisk docs):
1. `m <- glmboost(x, y = Surv(time, status), family = CoxPH(), control = boost_control(mstop = 1000, nu = 0.1))` — boost_control defaults `mstop = 100, nu = 0.1, risk = "inbag", stopintern = FALSE, center = TRUE, trace = FALSE` → set mstop = 1000 explicitly for Herrmann grid 1–1000.
2. `cvrisk(m, folds = cv(model.weights(m), type = "kfold"), grid = 0:mstop(m))` → `m[mstop(cv)]`. Pitfall: cvrisk default `folds = cv(model.weights(object))` = 25 bootstrap samples, not k-fold; kfold B default 10 (Herrmann: 10-fold).
- Cost (Herrmann, n 35–735, p ~100k): CoxBoost variants ~13–14 min per CV fit, glmboost ~12 min; benchmark stability/sparsity → [[survival_boosting_framework]].

**Source:** Herrmann2021-pt p.5, p.7-8, p.12; pkg docs CoxBoost 1.5.3 (CRAN source), mboost CRAN source R/control.R + rdrr.io man cvrisk (verified 2026-12-11; neither installed, not run)
