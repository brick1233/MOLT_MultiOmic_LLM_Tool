---
name: cross_platform_feature_as_scaled_predictor
description: Cross-platform association (e.g. SomaScan protein → metabolites): one feature's values from platform A scale()d into platform-B SCE's colData, entered as continuous predictor so coef = per-SD-of-that-feature; B features stay outcomes
metadata:
  type: stat-fact
  kind: convention
---

Integrating one feature from another platform into a per-feature model (e.g. a SomaScan protein into a metabolite model): pull that feature's row from the source SCE's `logcounts`, transpose to one value per sample, `scale()` it, assign into the target SCE's `colData` as its own column. Enters `model.matrix` as continuous covariate alongside usual confounders; `topTable(coef = <that column>)` = effect of interest, adjustment terms are not.

Direction matters: imported feature (e.g. protein) = PREDICTOR, each target feature (e.g. metabolite) = OUTCOME → `logFC` = change in log-outcome per 1 SD of predictor (unit set by predictor's scale → [[limma_toptable_reading]]).

**Why:** `scale()` before fitting makes coefficient per-SD rather than per-raw-unit (e.g. RFU) — only interpretable unit for an arbitrary-scale readout, and makes coefficients comparable across imported features. Without it magnitude uninterpretable.
<!-- improve: add your own language or context here -->
**How to apply:** New cross-platform predictor → match samples on `<subject_key>`, scale into target colData, keep target features as outcome, read only that coefficient. Same colData-covariate mechanics as [[convention_coldata_baseline_covariate]], but cross-platform predictor rather than within-platform baseline.
<!-- improve: note here if a protein ever needs to be an outcome instead -->
