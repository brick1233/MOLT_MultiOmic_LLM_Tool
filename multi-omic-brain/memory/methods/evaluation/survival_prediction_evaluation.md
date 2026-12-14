---
name: survival_prediction_evaluation
description: Evaluating multi-omics survival predictors — integrated Brier score primary, Uno C secondary, time range, event-stratified repeated CV, inner tuning, failure handling (>20% rule), C undefined under heavy censoring, clinical-only + KM baselines, added-value test, dataset-level inference
metadata:
  type: stat-fact
---

Metrics:
- Integrated Brier score (ibrier): proper scoring rule, discrimination + calibration → primary for prognostic accuracy. Uno's C: discrimination only, not proper → secondary, OK when goal = risk ranking/classes; widely reported. Rankings can flip between metrics → report both.
- Time range: up to max event time of each test fold.
- R: Uno C via `survival::concordance(Surv(time, status) ~ risk, timewt = "n/G2", ymax = <tau>, reverse = TRUE)` (reverse = TRUE when larger score = higher risk; default FALSE; `timewt` choices "n" (default = Harrell), "S", "S/G", "n/G2", "I"; also `ymin`; survival 3.8.3, formals verified 2026-12-11). ibrier: Herrmann used mlr; R alternatives (pec, riskRegression) not installed → unverified.
Resampling:
- Outer repeated 5-fold CV (Herrmann: 10× for datasets < 92 MB, 5× for > 112 MB, for compute); stratify folds by event status so training sets keep comparable censoring and ≥ some events.
- Inner tuning inside training folds: 10-fold CV (penalized/boosting) or OOB (forests).
- **Modifiable:** exclude datasets/designs with <5% events; event ratio ~0.2 common; events ("effective cases"), not n, drive power.
Failures: if learner fails >20% of CV iterations on a dataset → assign random-prediction values (ibrier 0.25, C 0.5) to failed iterations; <20% → average successful ones. No standard; choice can change rankings.
- C index undefined when too few comparable pairs (heavy censoring, e.g. 2% events) → very unstable estimates and tuning; iterations w/o result dropped from averages (Hornung2019-mb).
Baselines + added value:
- Always include Kaplan–Meier (no predictors) and clinical-only Cox; test added value of omics by comparing clinical-only vs combined models (Boulesteix & Sauerbrei approach A); combined model should not be naive concatenation.
Inference:
- CI/t-tests with one observation per dataset (CV iterations not independent → per-iteration CIs invalid).
- No external data → don't try many learners and report the best (optimistic maximum); CV may overstate external performance, esp. for overfitting learners.

**Source:** Herrmann2021-pt p.4, p.6, p.9, p.11-13; Hornung2019-mb p.5-6, p.15; pkg docs survival 3.8.3 (installed; concordance.formula formals, verified 2026-12-11)
