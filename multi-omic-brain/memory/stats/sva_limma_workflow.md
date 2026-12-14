---
name: sva_limma_workflow
description: sva-with-limma for pooled multi-study case-control — derived features (e.g. Unit == "%") excluded from the basis for arrayWeights/duplicateCorrelation/sva; mod/mod0, num.sv (be+leek), SVs into colData SV1.. then rebuilt design → lmFit; SV count changes hit count
metadata:
  type: stat-fact
---

**Why sva over a `Study` term.** Pooled multi-study case-control → batch via `sva`, not explicit `Study` fixed effect: `Study` term burns df / loses power, can't capture unmeasured technical confounders; sva estimates minimum set of orthogonal surrogate factors absorbing batch-like variation → disease term (e.g. `CaseStatus`) estimated cleanly across pooled cohort. Motivation check: `plotReducedDim(sce, "PCA"/"TSNE", colour_by = "Study")` on scaled non-derived assay — samples separate by `Study` in early PCs → between-study batch dominates, adjust. General batch options (ComBat, removeBatchEffect, design terms) → [[batch_and_confounder_adjustment]].

**Basis.** Derived features (ratios, %, linear combinations of measured species; e.g. `rowData$Unit == "%"`) excluded from the basis for `arrayWeights`, `duplicateCorrelation` AND `sva` — one basis for all three. Final model fit on full assay ([[limma_fit_full_panel_never_sig_subset]]). Longitudinal designs used same rule, additionally dropping derived signature rows (e.g. `Disease_signature_Nightingale`).

```r
sce_nonDerived <- sce[rowData(sce)$Unit != "%", ]
weights <- arrayWeights(assay(sce_nonDerived, "logcounts"), design = design)                                # fixed-effect weights
cor     <- duplicateCorrelation(assay(sce_nonDerived, "logcounts"), design = design, block = sce$subject_id)  # random-effect intra-patient corr
# sva surrogate-variable estimation also uses this same basis
```

Pass `cor$consensus.correlation` into `lmFit(block=, correlation=)`; block = subject ID key (e.g. `sce$subject_id`). Generic call order/defaults → [[limma_implementation]].

**Workflow** (example covariates):

```r
# full model includes the exposure of interest; null model omits it
mod  <- model.matrix(~ CaseStatus + Comorbidity + Sex + Age + BMI, data = colData(sce_nonDerived))
mod0 <- model.matrix(~              Comorbidity + Sex + Age + BMI, data = colData(sce_nonDerived))

# number of surrogate variables via two methods
n_sv_be   <- num.sv(assay(sce_nonDerived, "logcounts"), mod, method = "be")
n_sv_leek <- num.sv(assay(sce_nonDerived, "logcounts"), mod, method = "leek")
n_sv      <- min(n_sv_leek, n_sv_be)   # fixed-effect fit; the random-effect fit uses n_sv_leek alone

svobj <- sva(assay(sce_nonDerived, "logcounts"), mod = mod, mod0 = mod0, n.sv = n_sv)

# store SVs in colData as SV1, SV2, ... then REBUILD the design to include them
sv_mat <- as.data.frame(svobj$sv)
colnames(sv_mat) <- paste0("SV", seq_len(ncol(sv_mat)))
for(sv in colnames(sv_mat)){ colData(sce)[[sv]] <- sv_mat[[sv]] }
sv_terms       <- paste(colnames(sv_mat), collapse = " + ")
design_formula <- as.formula(paste0("~ CaseStatus + Comorbidity + Sex + Age + BMI + ", sv_terms))
design         <- model.matrix(design_formula, data = as.data.frame(colData(sce)))
```

**SV count is consequential.** Example case-control fit: differentially abundant mets 57 (1 SV) → 47 (2 SV) → 129 (3 SV). Too many SVs strip true signal, too few leave batch confounding → principled `num.sv`, never arbitrary count.

**Why:** Derived features have error capped/constrained at bounds or are linear combinations of measured species → variance/correlation estimated on them biases per-sample weights, consensus intra-patient correlation, SV estimation; measured features give honest variability; one basis keeps the three consistent. sva estimates hidden factors as full-model residual variation NOT explained by null model → SVs capture confounding orthogonal to the disease signal; as SV1.. covariates they soak up between-study/batch variance, sharpen disease coefficient. `num.sv` be = liberal, leek = conservative: `min()` parsimonious for fixed-effect fit, `n_sv_leek` alone for random-effect fit. Design rebuilt AFTER SVs in colData, not pre-computed and reused. All estimated on unscaled assay ([[scale_assay_before_modeling]]).
<!-- improve: add your own language or context here -->
**How to apply:** Pooled case-control with batch concern → filter derived features → mod/mod0 on that basis → n_sv (min(be,leek) fixed / leek random) → `sva(n.sv=)` → append SV1.. to colData → rebuild design → arrayWeights/duplicateCorrelation on same basis → lmFit on full assay. Report SV count; consider sensitivity across counts. SVs whole cohort before subsetting → [[pre_integration_data_readiness]].
<!-- improve: your shorthand or trigger condition -->
