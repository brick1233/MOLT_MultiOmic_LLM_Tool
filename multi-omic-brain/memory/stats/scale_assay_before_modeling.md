---
name: scale_assay_before_modeling
description: Per-feature scaled fit is for effect-size display and "pronounced relative to own dispersion" comparisons — row z-score for absolute-level assays, SD-only no centering for baseline-subtracted (per-patient change) assays; all inference plus arrayWeights/sva/duplicateCorrelation stay unscaled
metadata:
  type: stat-fact
  kind: convention
---

Two fits, distinct jobs.

**Scaled fit** — input is a per-feature scaled assay; supplies plotted coefficients and scale-free comparisons. Form depends on the response:

- Absolute-level assay (`logcounts`, case-control): row z-score, `t(scale(t(...)))` per [[style_complexheatmap]]. Centering safe here.
- Per-patient differenced assay (baseline-subtracted, i.e. change from own baseline, not the level; longitudinal/treatment-response; [[convention_zero_scale_longitudinal]]): divide by per-feature SD, NEVER center. `base::scale()` with `center = FALSE` divides by RMS not SD, so pass the SD vector explicitly as `scale =`.

Label scaled objects/columns with a consistent suffix (e.g. `<scaled_suffix>`) so scaled results are only compared to scaled results.

**Unscaled fit** — `logcounts` / baseline-subtracted assay untouched. Authoritative: every p-value, `adj.P.Val`, FDR call, `decideTests` summary, significance annotation. `arrayWeights`, `sva` SVs, `duplicateCorrelation` all estimated here ([[sva_limma_workflow]]), then carried into either fit.

**Correlating two coefficient sets.** Different estimands; scaled is usually the intended one. Unscaled r = agreement in log2FC terms, but wide-dispersion features carry large coefficients on both axes just by moving more, so r partly reports which features are variable. Scaled r = is the effect more pronounced relative to that feature's own dispersion, independent of the underlying signal's behaviour. Both sides must come from fits scaled the same way (SD-norm vs SD-norm, z-norm vs z-norm). Ratio of two coefficients from the same assay → divisor cancels exactly, scaling moot.

**Why:** SD division sets the unit — SD units — with or without centering. Centering moves the reference point, not the unit: it re-references a baseline-subtracted value from "movement off own baseline" to "movement vs cohort average movement", flipping sign for anyone moving the right way but less than average. Absolute-level assays carry no meaning at zero; a design spanning the constant vector absorbs the shift into the intercept, but `~0 + group` reads coefficients as absolute movements so it does not. Scaled-fit SEs are correctly scaled yet slightly understated, so inference stays unscaled. arrayWeights and sva read real variance structure that per-feature scaling flattens by construction; `duplicateCorrelation` is invariant to the rescale, unscaled for basis consistency only.
<!-- improve: add your own language or context here -->
**How to apply:** Visualise effect sizes interpretably → plot coefficients from the scaled fit. Comparing two coefficient sets → same scaling both sides; scaled when asking whether the effect is pronounced relative to the feature's own variability, unscaled when shared log2FC units are needed (does treatment offset the disease effect in magnitude; cross-study → [[stat_sdnorm_cross_study_denominators]]). Weighting a regression on scaled effects → see [[weighted_trend_on_scaled_effects]]. Scaled-vs-unscaled disagreement → before calling it meaningful, check whether SD itself trends with the predictor regressed on, and whether that gradient tracks mean abundance (technical) or not (possibly real responsiveness); a divisor correlated with the predictor changes the estimand. Predictor-side scaling → [[limma_toptable_reading]].
<!-- improve: your shorthand or trigger condition -->
