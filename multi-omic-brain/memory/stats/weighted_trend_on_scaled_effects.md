---
name: weighted_trend_on_scaled_effects
description: Weighted regression on per-SD-scaled coefficients needs weight SD^2/SE^2 = 1/SE_scaled^2, i.e. the scaled fit's own SE — coefficients and weights must come from the same fit, never a hybrid
metadata:
  type: stat-fact
  kind: convention
---

Regressing `logFC_i / SD_i` on a predictor: that response has variance `SE_i^2 / SD_i^2` (SE_i = unscaled-fit SE), so weight = `SD_i^2 / SE_i^2`, NOT `1 / SE_i^2`. That weight equals `1 / SE_scaled_i^2`, the scaled fit's own SE — `lmFit` treats the divisor as fixed, dividing every SE by the same `SD_i`.

Coefficients and weights come from the SAME fit. A scaled-coefficient / unscaled-SE hybrid mis-weights each point by its own SD ratio — precisely the quantity under dispute whenever scaling is being argued about — and is worse than either consistent choice.

**Why:** Weighted least squares needs weights proportional to the inverse variance of what is actually regressed. Swap in the unscaled SE and the weights are in the wrong units per feature. The consistent scaled version's only cost is a mildly anticonservative p-value, since the divisor is treated as known when it was estimated (relative error ~`1/sqrt(2n)`) — the scale itself is right.
<!-- improve: add your own language or context here -->
**How to apply:** Trend/regression run on per-feature SD-normalised coefficients → take weights (`1 / SE^2` of that fit) and p-value from that same scaled fit. On unscaled coefficients → `1 / SE^2` from the unscaled fit. Never cross them. Scaled-fit p-value reads as approximate, not exact — see [[scale_assay_before_modeling]] for why inference otherwise stays unscaled. SE from limma output → [[limma_toptable_reading]]; worked application (trend across ordered sub-classes) → [[subclass_trend_on_scaled_features]].
<!-- improve: your shorthand or trigger condition -->
