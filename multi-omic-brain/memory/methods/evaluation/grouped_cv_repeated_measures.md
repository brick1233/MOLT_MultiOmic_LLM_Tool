---
name: grouped_cv_repeated_measures
description: Subject-grouped (leave-one-subject-out) nested CV for repeated-measures multi-omic prediction — all samples of a subject held out together, inner tuning grouped too, folds synchronized across base and meta models; R fold-construction pitfalls
metadata:
  type: stat-fact
---

- Problem: several samples per subject (timepoints) are not independent; sample-level CV lets model see same subject in train and test → optimistic.
- Outer layer: leave-one-subject-out (all timepoints of subject held out), repeated until every sample has a blinded prediction; report only those.
- Inner layer: hyperparameter tuning within outer training set (Ghaemi: exhaustive alpha x lambda grid). Inner folds must also group by subject (inference; paper not explicit).
- Multi-level models (stacking): same fold assignment at all levels so meta-learner inputs are blinded to the same subject ([[stacked_generalization_implementation]]).
- Alternative modelling (not CV): mixed-effects models across timepoints (suggested as future work by Ghaemi); within-subject decomposition in mixOmics → [[mixomics_multilevel]].
- R fold construction (verified 2026-12-11):
  - glmnet: `cv.glmnet(..., foldid = as.integer(factor(<subject_key>)))`. Its `grouped` arg (default TRUE) is about per-fold CV error computation, NOT subject grouping.
  - `caret::groupKFold(group, k = length(unique(group)))` returns TRAINING indices; assigns groups to folds via `sample(k, m, replace = TRUE)` → for k < #subjects folds uneven, some can be empty (fewer than k folds). Prefer explicit `foldid` vector.
- Generic CV design (repetitions, leakage of built-in tune/perf) → [[nested_cv_supervised_integration]].

**Source:** Ghaemi2019-nb p.3, p.5, p.7; pkg docs glmnet 5.2, caret 7.1.0 (verified 2026-12-11)
