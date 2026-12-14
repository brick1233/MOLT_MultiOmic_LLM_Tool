---
name: tica_msfa_scikitfusion_framework
description: Less common jDR methods in Cantini 2021 — tensorial ICA (tFOBI on correlation-of-correlation tensor), MSFA (shared + study-specific factor analysis), scikit-fusion (Python matrix tri-factorization with side information); brief model + caveats
metadata:
  type: stat-fact
---

- tICA (Teschendorff 2018): tensor extension of ICA, X = S ⊙ Ω_1 … Ω_P; S = mutually independent sources (E = 0, Var = I). Non-Gaussian, sparse sources suit biological processes.
  - Tensors need identical samples AND features across omics. Benchmark workaround: per-omic sample × sample correlation-of-correlation matrix (loses information); mapping features to gene symbols impossible for miRNA.
  - Results: weak in simulated clustering; best for metagene pathway enrichment (with MCIA); best single-cell (C-index 0, tied with MSFA).
  - R: tFOBI code from Teschendorff (momix `DoTICA`); CRAN `tensorBSS` has tensor FOBI (not installed; arg compatibility unverified).
- MSFA (De Vito 2019): factor analysis X_i = Φ F_i + Λ_i L_i + E_i, shared + data-specific factors, multivariate normal (mixed factors). R from github.com/rdevito/MSFA. Did not converge on TCGA; best on single-cell (C-index 0). Built for multi-study settings → not a default for clinical bulk cohorts.
- scikit-fusion (Zitnik 2015): Python-only pointer. Matrix tri-factorization R_ij ≈ G_i S_ij G_j^T on relation matrices, with constraint matrices (e.g. PPI, GO) as side information. Weak in the benchmark when run without side information; best Reactome enrichment in 4/10 cancers. Handles partially shared samples; previously applied to discrete data.
- Verdicts → [[jdr_benchmark_verdict]].

**Source:** Cantini2021-zy p.4-6, p.8, p.10-11
