---
name: diablo_framework
description: DIABLO model — supervised sGCCA with dummy outcome block Y linked to every omics block, keepX replacing L1 lambda, component sets + deflation, default args; assumptions and limits (linear, continuous, matched samples, batch-sensitive)
metadata:
  type: stat-fact
---

- DIABLO = multiblock (s)PLS-DA = supervised sGCCA (Tenenhaus 2014): one block replaced by dummy indicator matrix Y (N × G, G = classes); outcome given as factor, converted internally. Base objective, constraints, deflation → [[sgcca_rgcca_framework]].
- Every omics block connected to Y internally, regardless of design between omics blocks → objective = design-weighted sum of covariances between omics components + covariance of each omics component with outcome. Balances integration (cross-block correlation) vs discrimination; design weights → [[diablo_design_matrix]].
- L1 bound lambda^(q) replaced by keepX = number of variables selected per block per component (direct correspondence; easier to use). Constraint form differs between sources: Singh2019-wx: ||a_h^(q)||_1 <= lambda^(q); Novoloaca2024-mq: ||a_h^(q)||_1 = lambda^(q).
- Component set per dimension h = one component per block; H sets; orthogonal across dimensions via deflation, but same variable may be selected on >1 component.
- Selected variables = highly correlated within and between omics AND discriminative of outcome.
- Default settings in Singh paper: scheme="horst", mode="regression", scale=TRUE, init="svd", tol=1e-06, max.iter=100. In installed mixOmics 6.34.0 `block.splsda` exposes only `scale = TRUE`, `tol = 1e-06`, `max.iter = 100`, `near.zero.var = FALSE`; scheme/mode/init fixed internally.
- Prediction mechanics + block-weight failure mode → [[diablo_prediction]].

Assumptions / limits:
- Linear: assumes linear relationships among selected features explain phenotype; shared linear latent structure (Novoloaca). May fail e.g. distance-based metagenomics → kernel methods (Mariette & Villa-Vialaneix 2018).
- Continuous normalized omics only; categorical data (e.g. genotypes) need further method development.
- Same samples across all blocks (N-integration); missing whole blocks tolerated only at prediction.
- Sensitive to batch effects and confounders (as all benchmarked methods).
- keepX tuning needs repeated CV; compute heavy for >50 000 features/block.
- Correlation–discrimination tradeoff → [[diablo_design_matrix]].
- Supervised selection → panel optimized for given labels; separation on training data alone optimistic.
- Ref: Singh, Shannon, Gautier, Rohart, Vacher, Tebbutt, Lê Cao 2019 Bioinformatics 35(17):3055–3062.

**Source:** Singh2019-wx p.3, p.4, p.7; supp p.7, p.23; Novoloaca2024-mq p.2-3; Baiao2025-kl p.2; mixomics.org/mixdiablo/ (accessed 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11)
