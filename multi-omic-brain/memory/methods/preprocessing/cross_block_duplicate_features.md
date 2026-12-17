---
name: cross_block_duplicate_features
description: Same analyte measured twice (2 blocks, e.g. NMR + MS, or untargeted + targeted panel) → keep one copy before multi-block integration; inflates between-block correlation, splits sparse loadings; copies not interchangeable
metadata:
  type: stat-fact
---

- Same analyte in ≥2 blocks (cross-platform) or twice in one block (e.g. untargeted + targeted panel) → keep one copy before integration. Applies to most multi-block methods.
- Why (inference; no direct literature found 2026-12-12): methods rewarding between-block covariance (DIABLO non-null design, sGCCA/RGCCA, CCA, MOFA shared factors) pick duplicate pairs as strongest cross-block links → technical not biological; circosPlot/network edges between copies = artefacts. Sparse selection (keepX, lasso): copies compete/split loading. Concatenation/ensembles: analyte double-weighted. Least affected: null design, per-block models, late integration.
- Empirical observation (matched NMR + MS data, not literature): cross-platform copies of the same analyte were the top cross-block correlations, far above the background between-platform |r|.
- Copies not interchangeable: untargeted vs targeted-panel copies of same analyte only moderately concordant, varies by analyte. NMR/MS overlap partial, platforms complementary (Eicher2020, Bhinderwala2018). Score-level analogue → [[stat_cross_platform_scores_not_interchangeable]].
- **Modifiable:** which copy kept — default higher-fidelity/absolute-quantified platform, or copy sharing error structure with rest of its block; drop vs average (average only if same scale + concordant); low copy concordance → flag measurement quality, dropped copy usable as QC.

**Source:** empirical Spearman check on matched multi-platform data (observation, not literature); Eicher2020 primer pmc.ncbi.nlm.nih.gov/articles/PMC8003953 and Bhinderwala2018 pmc.ncbi.nlm.nih.gov/articles/PMC6668615 (search summaries only, PDFs not read)
