---
name: batch_and_confounder_adjustment
description: Cross-method batch/confounder handling before integration — per-omic exploration first, ComBat (sva) / removeBatchEffect before fitting, regress out clinical confounders, design-stage control, horizontal-integration and adversarial approaches
metadata:
  type: stat-fact
---

- Explore each omic separately first (e.g. PCA per block) to detect batch/confounder structure before integration; batch effects and confounders affect all benchmarked integration methods (Singh2019-wx; mixOmics tip, [[mixomics_method_selection]]). limma `plotMDS` detection → [[limma_implementation]].
- Known batches: apply ComBat or similar BEFORE DIABLO when samples processed in multiple batches (Anagho-Mattanovich2026-ju troubleshooting; not in main pipeline). Example linear batch removal with `limma::removeBatchEffect` → [[cosmos_implementation]].
- ComBat call (sva 3.58.0, installed; pkg docs verified 2026-12-11): `sva::ComBat(dat, batch, mod = NULL, par.prior = TRUE, prior.plots = FALSE, mean.only = FALSE, ref.batch = NULL)`; `dat` = features × samples, cleaned + normalized (log scale) → transpose mixOmics-style input ([[mofa_diablo_matrix_orientation]]); one batch factor only; `mod` = model matrix of outcome/covariates to protect. **Modifiable:** `mod`, `par.prior = FALSE` (non-parametric), `mean.only = TRUE` (location only, e.g. tiny batches), `ref.batch`. Caveat (inference): outcome in `mod` + unbalanced batch × outcome → inflated group differences downstream.
- Confounders: regress out from normalized omic data before integration (Novoloaca2024-mq; per-dataset confounder lists → [[supervised_integration_preprocessing]]).
- Multi-study / horizontal setting: MINT P-integration in mixOmics ([[mixomics_method_selection]]); deep models use adversarial/MMD terms or condition on batch covariates (MultiVI, Multigrate, scDisInFact) (Baiao2025-kl). Success = samples cluster by biology, not technical factor ([[vertical_horizontal_diagonal_mosaic_integration]]).
- Caveat (inference): regressing out a covariate confounded with outcome removes real signal; with batch confounded with condition, correction cannot separate them.
- MOFA guidance (Argelaguet2020-gn): regress out technical variation that factors should not capture before fitting (e.g. scRNA mitochondrial content, n expressed genes). If batch heterogeneity itself is of interest, use the batch label as the MOFA+ group instead: features centred per group (removes batch mean shifts); model reports which variation is shared across batches vs batch-specific → [[mofa_framework]].
- limma stance: model batch/nuisance as design terms in `lmFit` for inference; `removeBatchEffect(x, batch = NULL, batch2 = NULL, covariates = NULL, design = NULL, group = NULL)` (3.66.0) described for removing batch/covariates PRIOR TO PLOTTING so treatment effects visible (p.7). Feeding removeBatchEffect output into downstream integration = user choice outside paper's stated use (inference).
- sva-with-limma workflow (SV estimation, num.sv, SVs into design; derived features excluded from basis) → [[sva_limma_workflow]].
- Design-stage batch control (Ghaemi2019-nb): all timepoints of a subject assayed together on each platform → within-subject comparisons not split across runs, minimizes systematic technical confounding.
- Post-hoc confounder check (Ghaemi2019-nb): partial correlation of prediction vs outcome adjusting for age, BMI, parity (all P > 0.05 → signal not driven by them).

**Source:** Singh2019-wx p.3, p.7; Anagho-Mattanovich2026-ju p.11; Novoloaca2024-mq p.4-5; Baiao2025-kl p.10-11; Argelaguet2020-gn p.13; Ritchie2015-qv p.5, p.7; Ghaemi2019-nb p.3, p.7; pkg docs limma 3.66.0, sva 3.58.0 (verified 2026-12-11)
