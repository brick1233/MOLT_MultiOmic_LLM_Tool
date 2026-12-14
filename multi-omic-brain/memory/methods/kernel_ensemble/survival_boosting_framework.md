---
name: survival_boosting_framework
description: Statistical boosting for Cox survival — model-based (mboost glmboost, componentwise linear base learners, learning rate 0.1) vs likelihood-based (CoxBoost, penalized partial-likelihood updates, offset); mstop tuning, mandatory covariates
metadata:
  type: stat-fact
---

- Boosting = iterative fit of weak base learners minimizing expected loss; main tuning = number of steps mstop; with small learning rate gives implicit variable selection.
- Model-based (mboost::glmboost): componentwise linear base learners, update only loss-minimizing one per iteration; learning rate ν fixed small (0.1).
- Likelihood-based (CoxBoost): penalized partial likelihood as loss, shrinkage via penalty λ in each coefficient update; previous fit as offset. Supports mandatory unpenalized covariates (clinical) → 'favoring' strategy.
- Herrmann survival benchmark: favoring clinical turned likelihood-based boosting from one of the worst to one of the best learners; consistent with earlier findings cited by authors. Numbers → [[survival_multiomics_benchmark_verdict]]; R calls → [[coxboost_implementation]].
- Assumptions: PH, linear effects. Limits: naive versions ignore blocks and select no clinical vars; unstable on low-event data (frequent failed fits, naive CoxBoost + glmboost).

**Source:** Herrmann2021-pt p.3, p.5, p.7-8, p.12
