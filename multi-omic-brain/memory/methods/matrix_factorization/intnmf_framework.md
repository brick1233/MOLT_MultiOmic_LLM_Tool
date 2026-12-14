---
name: intnmf_framework
description: intNMF — NMF-based integrative clustering; sample assigned to cluster with highest entry in shared F; IntNMF nmf.mnnals, k via nmf.opt.k
metadata:
  type: stat-fact
---

intNMF (Chalise & Fridley 2017): NMF extension for multi-omics clustering (NMF basics → [[jnmf_framework]]). After computing shared F, each sample assigned to one of k clusters by highest entry in its row of F.
- Use: unsupervised subtyping; non-negative input required.
- R `IntNMF` 1.3.0 (CRAN): `nmf.mnnals(dat = list(...), k)`; in `dat` samples = rows, features = columns; non-negative. Choose k: `nmf.opt.k(dat, n.runs = 30, n.fold = 5, k.range = 2:8, ...)` (pkg docs, verified 2026-12-10).
- Objective: min over W, H_i of Σ_i θ_i ||X_i − W H_i||_F, with W and H_i ≥ 0. θ_i = per-omic weight; `nmf.mnnals` arg `wt`, default `rep(1, length(dat))` = equal weights (pkg docs). **Modifiable:** `wt` to down-weight large or noisy blocks.
- Other `nmf.mnnals` defaults: `maxiter = 200`, `st.count = 20`, `n.ini = 30`, `ini.nndsvd = TRUE`, `seed = TRUE`. Returns `clusters` (= `apply(W, 1, which.max)`), `W` (n × k, run with lowest objective), `H` (list `H1`, `H2`, …).
- momix input prep: shift each block by `+abs(min)` if min < 0, then divide by its max → [0,1]; transpose to samples × features. Factors = `W`; metagenes = `t(H[[j]])`.
- Cantini benchmark: best at clustering. Simulated (InterSIM): JI ~1, 0.9 < ARI ≤ 1. Single-cell: 4th best, C-index 0.025. Weak at factor/metagene-level tasks: top-3 for clinical annotations in only 2/10 cancers. Breast subtype JI highly variable (0.2–0.8, ARI 0.28). → prioritise for sample clustering, not for interpreting individual factors.

**Source:** Baiao2025-kl p.4; github.com/cran/IntNMF man/nmf.mnnals.Rd, R/nmf.opt.k.R (pkg docs, verified 2026-12-10); Cantini2021-zy p.5, p.7-8, p.10; momix scripts/runfactorization.R; pkg docs IntNMF (CRAN source R/nmf.mnnals.R, verified 2026-12-11)
