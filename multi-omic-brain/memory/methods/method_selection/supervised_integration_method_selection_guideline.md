---
name: supervised_integration_method_selection_guideline
description: Decision rule for supervised multi-omic classifier (RF vs SIDA vs DIABLO vs PIMKL/netDx) from per-block ANOVA of signal strength and location (Novoloaca 2024)
metadata:
  type: stat-fact
---

Workflow before picking supervised integrative classifier:
1. Per-modality analysis of variance (outcome vs each feature, per block) → where main effect sits, how strong.
2. Main effect strong in ALL views → random forest (concatenated or per-block) can be considered; matched/beat integrative methods (High_Main_MO sim, TCGA) → [[random_forest_use_case]].
3. Large n AND main effect only in largest modality(ies) → SIDA ([[sida_use_case]]).
4. All other cases → DIABLO (stood out at p×5 and with signal only in smallest views) ([[diablo_use_case]]).
5. Goal = biological mechanisms → PIMKL ([[pimkl_use_case]]) or netDx ([[netdx_use_case]]) on pathway/gene-set feature sets (not whole blocks).
Why: model family drove performance more than individual method. Latent-variable models (DIABLO, SIDA) win when multi-omic effect present only in subset of views; RF-based win/tie when effect strong; similarity/kernel methods need high fraction of discriminant features.
Caveats: predictive criterion only (MCC), not biological relevance of selected features; binary outcomes only; simulations linear-Gaussian → may favour latent-variable models ([[mofa_based_multiomic_simulation]]).
Numbers → [[supervised_benchmark_verdict]]. CV design → [[nested_cv_supervised_integration]].
- Step 1 implementation option (inference): per-block per-feature ANOVA as limma moderated F — `fit <- eBayes(lmFit(block_features_x_samples, model.matrix(~ group + covariates)))`; `topTable(fit, coef = <group coef names, e.g. c("groupB","groupC")>, number = Inf)` → `F` column. Do NOT use `coef = NULL` when covariates are in the design: it drops only the intercept → F tests group + covariates jointly (limma 3.66.0, verified 2026-12-11). Default `number = 10` → set `number = Inf`. EB-stabilized variances at small n, covariate adjustment in design → [[limma_implementation]].

**Source:** Novoloaca2024-mq p.8; Ritchie2015-qv p.8; pkg docs limma 3.66.0 (verified 2026-12-11)
