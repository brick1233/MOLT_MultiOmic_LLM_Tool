---
name: mofa_downstream_analysis
description: MOFA2 post-fit analysis steps — variance decomposition, factor annotation (weights + enrichment), ordination, k-means clustering on factors, outlier/mislabel check vs clinical labels, imputation, covariate correlation; exact MOFA2 calls + defaults
metadata:
  type: stat-fact
---

Post-fit order (Argelaguet2018-to Fig 1B, Methods): variance decomposition → per-factor characterisation (ordination, top weights, feature-set enrichment) → uses (clustering, outlier QC, imputation, outcome prediction). Fit + variance plots + weights → [[mofa_implementation]]. Full interpretation runbook (factor robustness refits, annotation + link grading, reader document) → `multi-omic-brain/protocols/mofa_interpretation_protocol.md` (templates `multi-omic-brain/protocols/mofa_interpretation_template.Rmd`, `multi-omic-brain/protocols/mofa_summary_template.Rmd`).

1. Variance decomposition: R² per factor per view → shared vs view-specific factors (formula → [[mofa_framework]]).
2. Ordination: plot samples on factor pairs (`plot_factors`), colour by clinical covariates.
3. Top weights per view: weights are not comparable across views (scale differences) → scale within view first (`get_weights(scale = TRUE)`; per-view only with list output, global with `as.data.frame = TRUE` → [[mofa_implementation]]).
4. Enrichment on weights → [[factor_component_pathway_enrichment]] (`run_enrichment`).
5. Covariate association: `correlate_factors_with_covariates(object, covariates, factors = "all", groups = "all", abs = FALSE, plot = c("log_pval", "r"), alpha = 0.05, return_data = FALSE, transpose = FALSE, ...)`. Roxygen says `abs` defaults TRUE; code default FALSE. Factor scores: `get_factors(object, groups = "all", factors = "all", scale = FALSE, as.data.frame = FALSE)`.
6. Clustering: `cluster_samples(object, k, factors = "all", ...)` = `kmeans` on factor values (`...` → kmeans), drops samples with NA on any factor (warning), returns kmeans output. Paper: 3-means on a single factor → low/intermediate/high groups where clinical marker is binary. **Modifiable:** k, factors used.
7. Outlier / mislabel QC: compare a continuous factor with the clinical label it tracks. Discordant samples → inspect raw data: borderline (intermediate signature) vs clearly discordant (possible mislabel/swap). Paper confirmed with independent assays.
8. Imputation: `object <- impute(object, views = "all", groups = "all", factors = "all", add_intercept = TRUE)` → reconstruction from Z W^T (via `predict`), replaces only missing entries, stored in `object@imputed_data` (re-running warns + overwrites). Read with `get_imputed_data(object, views = "all", groups = "all", features = "all", as.data.frame = FALSE)`. Point estimates only. Paper evaluated by masking values or whole samples' view in the complete subset (N = 121) and scoring MSE; fixed K = 10 (K = 1…20 sensitivity). **Modifiable:** K used for imputation.
- Caveat: imputed values come from linear low-rank reconstruction → shrunk toward factor structure. Do not treat as measured values in downstream feature-level tests (general knowledge, not stated in source).

**Source:** Argelaguet2018-to p.2-5, p.9-10; pkg MOFA2 1.20.2 installed (formals + function bodies of correlate_factors_with_covariates, get_factors, get_weights, cluster_samples, impute, get_imputed_data; verified 2026-12-11); pkg docs MOFA2 1.24.0 GitHub R/correlate_covariates.R, R/cluster_samples.R, R/impute.R, R/get_methods.R; `multi-omic-brain/protocols/mofa_interpretation_protocol.md` (pointer)
