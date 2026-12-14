---
name: multigsea_framework
description: multiGSEA model: per-layer fgsea prerank GSEA then cross-layer p-value combination — Fisher (small-p emphasis, asymmetric), Stouffer/weighted Z (balanced, default; weights ∝ sqrt(n)), Edgington (conservative); independence assumption, limits
metadata:
  type: stat-fact
---

Model (3 steps):
1. Pathway definitions from graphite DBs; features mapped to the user's ID types.
2. Per layer: rank features by local statistic sign(logFC) * -log10(p) → fgsea prerank GSEA. fgsea speeds this up by reusing random gene-set samples across pathways (cumulative statistic) and can compute arbitrarily low p. Output per layer: ES, p, padj.
3. Combine per-pathway p over k layers (k ≤ 3) → one multi-omics p; optional multiple-testing adjustment.
Combination methods (Loughin 2004 rule: pick by which p-values to emphasise):
- Fisher: X² = -2 Σ ln(p_i) ~ χ²(2k) under H0. Emphasises small p and is asymmetric: one layer p≈1 + one small p can still give a significant result.
- Stouffer (Z-transform; default): Z_i = Φ⁻¹(p_i), Z_s = Σ Z_i / √k ~ N(0,1). Treats p equally; smoother, more balanced.
- Weighted Z: Z_s = Σ w_i Z_i / √(Σ w_i²). Optimal weights reported ∝ √(sample size) per layer (Liptak 1958; Zaykin 2011). Whether weighted beats unweighted is still debated. **Modifiable:** weights, e.g. √n per layer when layer sample sizes differ.
- Edgington: additive, based on S = Σ p_i, with an alternating correction series when S > 1. Emphasises large p; much more conservative.
- Error control: Fisher and Stouffer both control type I/II well; weighted Z is better for type II errors (Whitlock 2005). No comparable evaluation exists for Edgington.
Assumptions / limits:
- Combination assumes independent tests. Layers measured on the same samples/biology are correlated, so combined p may be anti-conservative (paper does not address this; inference from the χ²/normal null derivations).
- No topology: pure gene-set method (class 1 vs topology-based class 2).
- Results depend on the rank metric choice and on ID-mapping coverage. Metabolite pathway coverage is DB-dependent.
- Further guidance on choosing a combination method: Heard & Rubin-Delanchy 2018.

**Source:** Canzler2020-vj p.2–3, p.5–7, p.10
