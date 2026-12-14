---
name: pre_integration_data_readiness
description: Data should arrive preprocessed + analysis-ready; preprocessing/ atoms = catch-all checks for user oversights, applied only if inspection calls for it; SVs/regression whole-cohort then subset + scale; signatures case by case; one-project worked examples
metadata:
  type: rule
---

Input to multi-omic methods should already be clean: normalised, batch/plate corrected, technical variation removed, filtered, z-scored. Tool does not redo user preprocessing. `methods/preprocessing/` atoms = checks for oversights; apply only when data inspection calls for it.

Clear-cut steps (worked example: one project's omics-only bundle, done upstream by user):
- Technical variation: sva SVs predicted in upstream univariate analysis (whole cohort); same SVs regressed out of covariates-retained version (somascan, nightingale) and included with covariates in covariates-regressed design. SVs themselves excluded as analysis features: uninterpretable, but clean the data (shown in univariate analysis). SVs not stored in bundles → provenance from user only. [[batch_and_confounder_adjustment]], [[sva_limma_workflow]]
- Order (user ruling 2026-12-12): SVs + covariate regression always fit on whole cohort → then subset → then scale. Residual covariate correlation within the subset expected, not a failed regression. Bundle execution of this order → [[multiomic_bundle_construction]].
- Low-information features: somascan bottom ~10% CV dropped upstream, disease-vs-ctrl significant features protected. User's call; tool only asks when a large block may drown smaller ones. [[feature_scaling_and_block_size]]
- Scaling: all blocks z-scored (mean 0, sd 1). [[multiomics_filter_log_zscore_pipeline]]
- Static features: filter only if method fails. Floor-tied features (mostly below detection) dropped when CV training folds hit zero variance.

Judgement calls (no fixed rule; inspect, decide with user):
- Same analyte twice (across or within platform) → keep one; evidence + which copy → [[cross_block_duplicate_features]].
- Derived/ratio/compositional features (nightingale %, ratios, ukbnmr) → collinear by construction; nightingale effective rank far below feature count; ukbnmr-computed ratios = first drop candidates. Runtime filter of ukbnmr-computed rows via `nmr_info` → [[ukb_nightingale_panel_diff]]; derived features also out of limma weights/sva basis → [[sva_limma_workflow]].
- Calculated signatures (user ruling 2026-12-12): no single rule. Case by case by a technical person weighing user's needs + purpose; decide empirically via sensitivity checks (run with vs without). Facts to weigh: reduce collinearity only if they replace their components — alongside components they add more; signature built against outcome = leakage (optimistic CV error + loadings without outer hold-out), may overtake more clinically relevant features; but can serve as a pure-outcome reference to see how other features (somamers, lipids) associate with it.

**Why:** unclean input → method fits technical/redundant structure; collinear blocks dominate sparse selection + split loadings; leakage makes CV optimistic.
<!-- improve: add your own language or context here -->
**How to apply:** new project → `touch` intake (provenance + checks). Before any integration run: check missingness, duplicates, collinearity, near-zero variance, block size; report discrepancies to user; apply preprocessing atoms only if called for.
<!-- improve: your shorthand or trigger condition -->

**Source:** user rulings 2026-12-12 (order whole cohort → subset → scale; signatures case by case); worked examples from an internal DIABLO project (metabolon tie filter, duplicate measurements, signatures kept)
