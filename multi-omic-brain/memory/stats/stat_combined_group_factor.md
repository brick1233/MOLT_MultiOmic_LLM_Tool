---
name: stat_combined_group_factor
description: Extra categorical covariates complicate main-outcome model → collapse into one combined group factor of all level combinations (e.g. <case>-<stratumA>, <case>-<stratumB>, <ctrl>-<stratumA>, <ctrl>-<stratumB>), fit ~0 + group, pull effects via contrasts
metadata:
  type: stat-fact
  kind: convention
---

Additional categorical covariates (e.g. `<stratum_covariate>`) make main outcome (e.g. case vs control `<outcome_factor>`) hard to model — unbalanced cross-tab, outcome entangled with covariate, awkward interaction coefs. Possible solution: combine into one factor of all level combinations (e.g. `<case>-<stratumA>`, `<case>-<stratumB>`, `<ctrl>-<stratumA>`, `<ctrl>-<stratumB>`), fit `~0 + group`, define effects in `makeContrasts`:
- within-stratum main effect: e.g. `<case>-<stratumA> − <ctrl>-<stratumA>`
- overall main effect: average of within-stratum differences
- interaction: difference of within-stratum differences

Guardrail: keep combined factor at ≤4 groups, especially when N <101 — more groups split pts into small cells and exacerbate class imbalance. More levels needed, or any cell too small → different method, e.g. regress covariates out (covariate-regressed assay) or additive covariate terms.

**Why:** Cell-means coding = same fit as full interaction model, but every coefficient is a group mean → contrasts explicit, no reference-level reading of interaction terms; within-stratum effects come out directly (useful when effect differs by stratum — see [[stat_pooled_estimate_is_mixture]]). Cells multiply per added factor → tiny, imbalanced cells give unstable or inestimable contrasts.
<!-- improve: add your own language or context here -->
**How to apply:** `table()` the combined factor first; small/empty cells → switch method per guardrail. Averaged main-effect contrast weights cells equally, not by n. Continuous covariates stay additive terms. Interaction hits → check overlap with main effects per [[stat_interaction_vs_main_effect_overlap]].
<!-- improve: your shorthand or trigger condition -->
