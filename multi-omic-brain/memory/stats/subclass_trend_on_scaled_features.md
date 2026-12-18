---
name: subclass_trend_on_scaled_features
description: Correlating effects against an ordered sub-class property (e.g. lipoprotein particle size) must use the per-feature SD-scaled fit — unscaled coefficients inherit any abundance gradient along the same axis as bias; inverse-variance weights from the same scaled fit; adjust within class
metadata:
  type: stat-fact
  kind: convention
---

Correlating a treatment/disease effect against an ordered sub-class property (e.g. lipoprotein particle SIZE: does the effect grow as particles get larger?) runs on the per-feature SD-normalised fit, not the unscaled one. When sub-classes differ systematically in abundance along that ordering (e.g. small lipoprotein particles are naturally far more abundant than large ones), unscaled coefficients carry an abundance gradient running along the same axis as the ranking — an unscaled effect-vs-rank correlation partly re-reports that gradient rather than a rank-dependent response.

Trend statistic is inverse-variance weighted: `SE = logFC / t` from the SAME scaled fit supplying the coefficients ([[limma_toptable_reading]], [[weighted_trend_on_scaled_effects]]), weights `1/SE^2`, with the weighted correlation and a weighted `lm` on the sub-class rank. Multiple testing adjusted WITHIN class (e.g. particle class), not across all classes at once. Lipoprotein class basis for the size ranking → [[nightingale_lp_definitions]].

**Why:** the scaled question ("is the effect pronounced relative to this feature's own dispersion") is the one that makes a rank gradient interpretable; the unscaled question conflates responsiveness with abundance. Consistent with the scaled-for-display / unscaled-for-inference split in [[scale_assay_before_modeling]] — per-feature significance marks always come off the unscaled fit; the trend p comes from the scaled fit.
<!-- improve: add your own wording for the abundance-gradient concern -->
**How to apply:** any trend of effects against an ordered sub-class property (particle size or similar) → scaled fit for the coefficients, `SE` from that same fit, BH within class; say on the figure that the stars come from the unscaled fit.
<!-- improve: your shorthand or trigger condition -->
