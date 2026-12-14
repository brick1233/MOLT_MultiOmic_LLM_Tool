---
name: bootstrap_feature_reduction
description: Bootstrap + piecewise-regression model reduction for sparse per-block models — 100 bootstrap fits, rank by mean coefficient, pick feature count at elbow of performance curve; then Spearman MST correlation network for cross-omic interpretation
metadata:
  type: stat-fact
---

Model reduction (Ghaemi2019-nb, after Aghaeepour 2017):
1. Per block, 100 bootstrap iterations (sampled with replacement; paper states 57 samples per draw, p.4 — exceeds its 51 total samples, p.2; paper inconsistency); fit EN each time. **Modifiable:** #iterations.
2. Mean coefficient per feature across bootstraps; apply range of thresholds → nested feature sets.
3. Performance vs #features curve; piecewise (segmented) regression locates breakpoint → #features kept per block. R implementation not named in paper (e.g. `segmented` package; not installed here, unverified).
- Result in paper: 226 features across 7 blocks.
- Caveat (inference): if reduction uses full data, reduced-model performance is not CV-honest; use for interpretation, or nest inside outer CV.
Cross-omic interpretation of reduced set:
- Nodes = features; edges = minimum spanning tree over Spearman correlations (edge width ~ -log10 P); Fruchterman-Reingold layout. R: `igraph::mst()`, `igraph::layout_with_fr()` exist (igraph 2.3.4, verified 2026-12-11); exact Ghaemi code not stated.
- P-values Bonferroni-adjusted (n = #features).
- L1/EN-selected features are representatives of communities of correlated features → inspect correlated neighbours before biological claims (Ghaemi: CSH-1 → STAT5 link explained by correlated IL-2).

**Source:** Ghaemi2019-nb p.3, p.4, p.5, p.7; pkg docs igraph 2.3.4 (verified 2026-12-11)
