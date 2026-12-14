---
name: lpp_sizetrend_scaled_basis_rationale
description: Lipoprotein size-trend correlations must be computed on the SD-normalised fit — unscaled effect-vs-size correlation inherits the particle-abundance gradient as bias
metadata:
  type: stat-fact
---

Correlating a treatment/disease effect against lipoprotein particle SIZE (does the effect grow as particles get larger?) runs on the per-feature SD-normalised fit, not the unscaled one. Small particles are naturally far more abundant than large ones, so unscaled coefficients carry an abundance gradient that runs along the same axis as the size ranking — an unscaled effect-vs-size correlation partly re-reports that gradient rather than a size-dependent response.

Trend statistic is inverse-variance weighted: `SE = logFC / t` from the SAME scaled fit supplying the coefficients ([[limma_toptable_reading]], [[weighted_trend_on_scaled_effects]]), weights `1/SE^2`, with the weighted correlation and a weighted `lm` on the particle size rank. Multiple testing adjusted WITHIN particle class, not across all classes at once. Class basis for the size ranking → [[nightingale_lp_definitions]].

**Why:** the scaled question ("is the effect pronounced relative to this feature's own dispersion") is the one that makes a size gradient interpretable; the unscaled question conflates responsiveness with abundance. Consistent with the scaled-for-display / unscaled-for-inference split in [[scale_assay_before_modeling]] — significance annotation on these figures still comes off the unscaled fit.
<!-- improve: add your own wording for the abundance-gradient concern -->
**How to apply:** any particle-size-gradient correlation → scaled fit for the coefficients, `SE` from that same fit, BH within class, and say on the figure that the star comes from the unscaled fit.
<!-- improve: your shorthand or trigger condition -->
