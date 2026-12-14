---
name: mcia_framework
description: MCIA (multiple co-inertia analysis) model — per-omic ordination (NSC/PCA-type) then axes maximising sum of squared covariances with a synthetic consensus axis; omics-specific factors tied by co-inertia; RV between blocks
metadata:
  type: stat-fact
---

MCIA (Bady 2004; Meng 2014 for omics): extends co-inertia analysis (CIA, 2 tables) to >2 omics. PCA-family extension.
- Step 1: dimension reduction of each omic separately. In omicade4 default `nsc = TRUE` this is non-symmetric correspondence analysis (`ade4::dudi.nsc`), not plain PCA.
- Step 2: maximise co-inertia: argmax over q_1..q_P of Σ_k cov²(X_k q_k, X q), with var(X_i q_i) = 1; q = global (synthetic) projection.
- Output: omics-specific factors (block scores) plus a synthetic consensus score (`SynVar`). Feature loadings per block share one space → features from different omics directly comparable on the same axis. Pairwise RV coefficients between tables.
- Factor type: omics-specific (like RGCCA; RGCCA maximises correlation instead). Authors find co-inertia enforces cross-omic relations more efficiently than correlation.
- Assumptions/limits: linear; unsupervised; complete matched samples (no NA/Inf allowed); continuous data; non-negative input under default NSC. No sparsity → all features load. Interpret via top-|loading| features or preranked GSEA.
- Number of axes = user-chosen `cia.nf` (no built-in rank estimation; `cia.scan` argument is ignored in current code).

**Source:** Cantini2021-zy p.4, p.10; pkg docs omicade4 1.54.0 (bioc devel R/mcia.R, man/mcia.Rd, vignette), ade4 (CRAN source R/dudi.nsc.R) (verified 2026-12-11)
