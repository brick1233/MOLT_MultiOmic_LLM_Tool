---
name: stat_pooled_estimate_is_mixture
description: Within-stratum effect vectors disagreeing (low or negative r across features) → pooled estimate is a mixture; report stratified or interaction estimates; small strata = noise caveat
metadata:
  type: stat-fact
  kind: pitfall
---

Fit predictor separately per stratum (e.g. cases vs controls), correlate per-feature coefficients. Low/near-zero or negative r (e.g. ≈ −0.15) → pooled all-sample estimate blends two populations, not common effect. Interaction-model coef vs pooled coef also low (e.g. r ≈ 0.33).

**Why:** Pooled effect assumes homogeneity; disagreement makes stratified/interaction estimates primary readout, not robustness check.
<!-- improve: add your own language or context here -->
**How to apply:** Report effect stratified by group or via interaction term (cell-means coding → [[stat_combined_group_factor]]); flag pooled estimate as mixture, name population. Caveat: small strata (tens per arm) → near-zero r also consistent with both vectors mostly noise; magnitude of disagreement not established without power check.
<!-- improve: your shorthand or trigger condition -->
