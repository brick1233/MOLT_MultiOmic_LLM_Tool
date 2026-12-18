---
name: stat_sdnorm_cross_study_denominators
description: SD-normalised effects compare across studies only if SDs share variance structure — within-pt change SD ≠ between-pt SD; cross-study magnitude claims use unscaled log FC or stay ordinal
metadata:
  type: stat-fact
  kind: pitfall
---

Per-feature SD-normalised coefficients fine for ranking/heatmaps within one study. Across studies/designs, SD denominators may come from different variance structures — e.g. longitudinal within-patient change SD vs case-control between-patient SD. Their ratio varies across the panel → cross-study magnitude ratio from SD-normalised coefficients distorted (can inflate magnitude ratios, e.g. ~2×, vs unscaled).

**Why:** SD normalisation makes coefficients comparable only when SD measures same quantity. General scaled-vs-unscaled roles in [[scale_assay_before_modeling]]; this = cross-study instance.
<!-- improve: add your own language or context here -->
**How to apply:** Within-study ranking → SD-norm OK. Statement putting two studies'/platforms' magnitudes against each other ("treatment offsets X% of disease effect") → unscaled log FC both sides, or state comparison ordinal. Cross-study correlation of effects → [[reference_tradetools_bivariate]].
<!-- improve: your shorthand or trigger condition -->
