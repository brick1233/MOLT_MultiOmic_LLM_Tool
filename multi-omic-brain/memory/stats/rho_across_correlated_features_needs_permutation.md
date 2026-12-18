---
name: rho_across_correlated_features_needs_permutation
description: Correlation (or sign-concordance count) between two effect vectors across correlated features has no valid parametric p-value — features aren't independent; use a permutation null
metadata:
  type: stat-fact
  kind: pitfall
---

Spearman rho (or binomial sign-opposition test) across N correlated features — e.g. 249 Nightingale measures, heavily collinear lipoprotein blocks — treats N as independent observations; effective N far smaller, so cor.test / binom.test p is anti-conservative and invalid. Valid null = permute sample labels, re-fit the model, recompute rho; preserves feature correlation. Two-study summary-stat version (no individual data) → [[reference_tradetools_bivariate]].
Fixed model output vs per-feature anchor rho → permute anchor across samples (≥ 1000), recompute, weights fixed; no refit, provided model, feature screen and choice of factor/component never used the anchor. Factor chosen because it tracks the anchor → take max over factors inside each permutation, or state p as conditional on that choice. Permute within case/control strata. Used in `multi-omic-brain/protocols/mofa_interpretation_protocol.md` Step 5 and `multi-omic-brain/protocols/anchor_synthesis_protocol.md` (test b) → [[anchor_feature_triangulation]].
<!-- improve: name the permutation unit you'd use (within-patient label swap for longitudinal contrasts) -->
