---
name: momix_jdr_pipeline_implementation
description: momix (Cantini 2021) R pipeline running 9 jDR methods on one input — shared filtering, per-method calls/args and factor/metagene extraction; legacy package APIs (MOFA v1, RGCCA 2.1.2, iCluster) need porting
metadata:
  type: general-fact
---

Repo: github.com/ComputationalSystemsBiology/momix-notebook (Zenodo doi 10.5281/zenodo.4194102). R Jupyter notebooks + conda env (anaconda.org/lcantini/momix). Core function `runfactorization(folder, file.names, num.factors, sep = " ", filtering = "none")` in scripts/runfactorization.R. Versions used: iCluster 2.1, IntNMF 1.2, r.jive 2.1, omicade4 1.3, MOFA 1, MSFA 1, RGCCA 2.1.2, InterSIM 2.2, fgsea 1.16; scikit-fusion 1 (Python).

Shared steps:
- Read files as features × samples (`read.table(row.names = 1, header = TRUE)`).
- Intersect samples across omics.
- Optional SD filter, top 5000 ("stringent") / 6000 (other non-"none") features per block ([[feature_scaling_and_block_size]]). Possible bug: selection uses `rownames()` of an `apply(..., 1, sd)` result that may be unnamed → can drop all features; check before reuse.

Per method (call → factors / metagenes):
- intNMF: shift to ≥0 and divide by max; `nmf.mnnals(dat = lapply(x, t), k)` → `W` / `t(H[[j]])` ([[intnmf_framework]]).
- JIVE: `jive(omics, rankJ = k, rankA = rep(k, P), method = "given", conv = "default", maxiter = 100)` → SVD of stacked `joint` ([[jive_framework]]).
- MCIA (omicade4): shifted data, `mcia(omics_pos, cia.nf = k)` → `mcoa$SynVar` / `mcoa$axis` rows.
- MOFA v1 API: `createMOFAobject`, `getDefault*Options`, `prepareMOFA`, `runMOFA`, `getFactors`/`getWeights`. Deprecated; port to MOFA2 `create_mofa` → `run_mofa` ([[mofa_implementation]]).
- RGCCA 2.1.2 API: `rgcca(lapply(omics, t), ncomp = rep(k, P), scheme = "centroid", scale = TRUE, init = "svd", bias = TRUE, tol = 1e-08)` → `Y[[1]]` (first block) / `a[[j]]`. Current RGCCA 3.x signature differs ([[sgcca_implementation]]). Arg compatibility of `bias`/`init` in 3.x unverified.
- iCluster: `iCluster2(lapply(omics, t), k = k + 1)` → `t(expZ)` / `W` ([[icluster_framework]]).
- tICA: Spearman sample × sample correlation per omic → stack into a 3D array → `DoTICA(S, k, method = "FOBI")` (Teschendorff code, not a CRAN function) → `signals`; metagenes = `X %*% ginv(t(signals))`.
- MSFA: commented out (slow): `start_msfa` + `ecm_msfa`.
- scikit-fusion: Python via `system()` call.

Use: drop-in benchmark harness for a new cohort. Swap file reading for an existing loading block, update APIs, keep the extraction logic.
Caveat: paper text says transcriptome factors were used for omics-specific methods; code uses MCIA `SynVar` (consensus) and RGCCA block 1 (file order).

**Source:** Cantini2021-zy p.2, p.8, p.11-12; momix repo README + scripts/runfactorization.R (fetched 2026-12-11)
