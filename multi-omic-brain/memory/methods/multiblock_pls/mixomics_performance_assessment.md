---
name: mixomics_performance_assessment
description: mixOmics perf.assess() vs perf() — CV performance of final supervised models (PLS-DA, PLS, DIABLO, MINT PLS-DA): error rate, BER, MSEP, AUC/ROC; default folds differ (3 vs 10); signature stability; predict() on unseen data
metadata:
  type: stat-fact
---

- `perf.assess()`: assesses final supervised model after tuning + training, by cross-validation. Supports (s)PLS-DA, (s)PLS, block (s)PLS-DA (DIABLO, `perf.assess.sgccda`), MINT (s)PLS-DA. Distinct from `perf()`; both exported (verified installed 6.34.0). `perf.assess` returns error rates but no `$choice.ncomp` → ncomp choice needs `perf()`.
- Default folds differ: `perf.assess` for DIABLO `folds = 3`; `perf.sgccda` (`perf()` on DIABLO) `folds = 10`; both `nrepeat = 1` → set explicitly. `perf.assess` on (s)PLS-DA has NO `folds` default → must pass it; `perf()` on (s)PLS-DA `folds = 10`.
- Metrics: classification → misclassification error rate, Balanced Error Rate (BER = class-size-weighted error; preferred for unbalanced classes, Singh2019-wx citing Rohart 2017), AUC/ROC (`auroc()`); regression → Mean Squared Error of Prediction (MSEP).
- `predict()`: apply model to unseen/test samples. `perf()` / `predict()` default `dist = "all"` → compares max/centroids/mahalanobis in one run ([[mixomics_prediction_distances]]).
- Workflow order: tune → train final on whole X → perf.assess / repeated-CV `perf()` → predict. Final-model CV error on the same data that chose ncomp/keepX = same-data optimism → [[nested_cv_supervised_integration]].
- Signature stability: `perf()` on sparse models returns `$features$stable`, a list per component (`comp1`, `comp2`, …) giving the proportion of CV runs (folds × nrepeat) that selected each feature → reproducibility of the signature (verified on splsda, 6.34.0). DIABLO: `$features$stable[[rep]][[block]][[comp]]` lists only features picked in that repeat (absent = 0) → [[diablo_interpretation_implementation]].
- ROC/AUC caveat: AUC is computed on predicted dummy values, one-vs-all when K > 2. mixOmics classifies with prediction distances (an implicit fixed cutoff) → AUC is not very informative for these models; report it only alongside error rate/BER. Example: srbct AUC = 1 for all classes at 3 comps.
- MINT: Leave-One-Group-Out CV, each study left out once; faster. `tune.mint.splsda` / `perf.mint.splsda` have no `validation` / `folds` / `nrepeat` args.
- Example data `srbct`, `liver.toxicity`, `linnerud`.

**Source:** mixomics.org/performance-assessment/ (accessed 2026-12-10); Singh2019-wx p.4; Rohart2017-eg p.8, p.11; pkg source github.com/mixOmicsTeam/mixOmics NAMESPACE, R/perf.assess.diablo.R (verified 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11; perf.assess.mixo_splsda / perf.mixo_splsda formals re-checked 2026-12-13)
