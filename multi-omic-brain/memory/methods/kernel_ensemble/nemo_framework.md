---
name: nemo_framework
description: NEMO — neighbourhood-based multi-omic similarity clustering; per-omic RBF kNN relative affinities averaged over shared omics; handles partial samples without imputation; GitHub-only R NEMO
metadata:
  type: stat-fact
---

NEMO (Rappoport & Shamir 2019): per-omic patient similarity via RBF kernel adjusted for local neighbourhoods (relative similarity within k nearest neighbours); average relative similarity matrices across omics (each pair over omics where both observed) → shared matrix; spectral clustering → subtypes.
- Use: unsupervised subtyping when samples partially observed across omics; no imputation needed (vs [[snf_framework]] needing matched samples).
- Reported superior clustering vs other state-of-the-art methods (in original).
- Code path (pkg docs, verified 2026-12-10): per-omic `affinityMatrix(dist2(...))` → per-row kNN (`non.sym.knn`) → union of patients across omics, averaged by `shared.omic.count`; pairs sharing no omic set to mean affinity; default k = n_samples / NUM.NEIGHBORS.RATIO.
- R `NEMO`: `nemo.clustering(omics.list, num.clusters = NULL, num.neighbors = NA)`; `omics.list` entries features × samples. GitHub-only: `devtools::install_github('Shamir-Lab/NEMO/NEMO')`; depends on SNFtool (pkg docs, verified 2026-12-10).

**Source:** Baiao2025-kl p.4; github.com/Shamir-Lab/NEMO NEMO/R/NEMO.R (pkg docs, verified 2026-12-10)
