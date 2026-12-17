---
name: pre_integration_data_readiness
description: Data should arrive preprocessed + analysis-ready; preprocessing/ atoms = catch-all checks for user oversights, applied only if inspection calls for it; check (don't redo) upstream steps; SVs/covariate regression whole-cohort then subset then scale; derived/signature features case by case
metadata:
  type: rule
---

Input to multi-omic methods should already be clean: normalised, batch/plate corrected, technical variation removed, filtered, z-scored. Tool does not redo user preprocessing. `methods/preprocessing/` atoms = checks for oversights; apply only when data inspection calls for it.

Clear-cut steps usually done upstream (check, don't redo):
- Technical variation: sva SVs predicted in upstream univariate analysis (whole cohort); SVs from the upstream univariate analysis (whole cohort) are regressed out of the data version that keeps covariates and included alongside covariates in the covariate-regressed version. SVs themselves excluded as analysis features: uninterpretable, but clean the data (shown in univariate analysis). SVs often not shipped with the data → record SV provenance (n, how estimated) or ask the user. [[batch_and_confounder_adjustment]], [[sva_limma_workflow]]
- Order (user ruling 2026-12-12): SVs + covariate regression always fit on whole cohort → then subset → then scale. Residual covariate correlation within the subset expected, not a failed regression. Input-bundle execution of this order → [[multiomic_input_bundle_practices]].
- Low-information features: may have been dropped upstream (e.g. bottom-decile CV), sometimes protecting univariately significant features (→ circularity caveat, [[univariate_results_support_integration]]); ask. User's call; tool only asks when a large block may drown smaller ones. [[feature_scaling_and_block_size]]
- Scaling: all blocks z-scored (mean 0, sd 1). [[multiomics_filter_log_zscore_pipeline]]
- Static features: filter only if method fails. Floor-tied features (mostly below detection) dropped when CV training folds hit zero variance.

Judgement calls (no fixed rule; inspect, decide with user):
- Same analyte twice (across or within platform) → keep one; evidence + which copy → [[cross_block_duplicate_features]].
- Derived/ratio/compositional features (nightingale %, ratios, ukbnmr) → collinear by construction; nightingale effective rank far below feature count; ukbnmr-computed ratios = first drop candidates. Runtime filter of ukbnmr-computed rows via `nmr_info` → [[ukb_nightingale_panel_diff]]; derived features also out of limma weights/sva basis → [[sva_limma_workflow]].
- Calculated signatures (user ruling 2026-12-12): no single rule. Case by case by a technical person weighing user's needs + purpose; decide empirically via sensitivity checks (run with vs without). Facts to weigh: reduce collinearity only if they replace their components — alongside components they add more; signature built against outcome = leakage (optimistic CV error + loadings without outer hold-out), may overtake more clinically relevant features; but can serve as a pure-outcome reference to see how other features (e.g. proteins, lipids) associate with it.

**Why:** unclean input → method fits technical/redundant structure; collinear blocks dominate sparse selection + split loadings; leakage makes CV optimistic.
<!-- improve: add your own language or context here -->
**How to apply:** new project → `touch` intake (provenance + checks). Before any integration run: check missingness, duplicates, collinearity, near-zero variance, block size; report discrepancies to user; apply preprocessing atoms only if called for.
<!-- improve: your shorthand or trigger condition -->

**Source:** user rulings 2026-12-12 (order whole cohort → subset → scale; signatures case by case)
