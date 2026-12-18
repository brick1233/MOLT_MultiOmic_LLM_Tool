---
name: stat_interaction_vs_main_effect_overlap
description: Interaction hits may re-read a main effect — correlate interaction coefs with each main effect across features before calling synergy/antagonism
metadata:
  type: stat-fact
  kind: pitfall
---

Interaction term count (e.g. `A * B`, n up-hits) not self-interpreting. Correlate interaction coefficients across features with each main effect. Substantial r (e.g. 0.57 → ~1/3 shared variance) = interaction partly re-reads that main effect, not distinct modification.

**Why:** Interaction interesting only where it says something main effects don't. Linear/dose coding → `:` term = per-unit modification (difference of slopes, [[limma_toptable_reading]]), easily confounded with plain slope of a factor when combination arms carry both.
<!-- improve: add your own language or context here -->
**How to apply:** Reporting interaction hits → give count + r vs each main effect; per candidate feature check main effect before calling interaction real; partial out main effect when r high.
<!-- improve: your shorthand or trigger condition -->
