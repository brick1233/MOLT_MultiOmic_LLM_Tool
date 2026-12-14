---
name: jnmf_framework
description: Joint NMF — shared non-negative basis F across omics with omic-specific coefficients W_i; Frobenius objective; parts-based modules; non-negative input
metadata:
  type: stat-fact
---

NMF: decompose data into two non-negative matrices. Non-negativity → parts-based, additive, interpretable factors. Shared NMF basics for [[intnmf_framework]], [[liger_framework]].
jNMF (Zhang 2012): X_i ≈ F W_i; shared basis F ∈ R^{n×k}, omic-specific coefficients W_i ∈ R^{k×p_i}.
Objective: min_{F,W_i} Σ_i ||X_i − F W_i||_F^2 s.t. F, W_i ≥ 0.
- Detects multi-dimensional modules (features across omics co-loading on same factor).
- Requires non-negative input; k chosen by user.
- Joint NMF with shared W across omics (X_m ≈ W H_m) ≡ NMF on concatenated matrix → effectively early integration. Zhang 2012 did not cluster directly: reduced to large k = 200; high W/H_m entries assign samples + features to 'md-modules'. EquiNMF extends Joint NMF so original-omic sample similarities are kept in low dimension.
- Contrast MultiNMF (Liu 2013): per-omic X_m ≈ W_m H_m, W_m pulled toward consensus W* by λ·Σ‖W_m − W*‖² → omics may keep different representations (λ controls agreement); clusters from W*. Matlab only (no R). Extensions: similarity-preserving W*; PVC = partial multi-view clustering (samples missing views).
- Rappoport benchmark: MultiNMF 2nd-best total survival significance (sum −log10 p 16.07) but few clusters (mean 2.2) and fewer enriched clinical labels (10) → [[rappoport2018_clustering_benchmark_results]].

**Source:** Baiao2025-kl p.3–4; Rappoport2018-mj p.3, p.7-8, p.11-13
