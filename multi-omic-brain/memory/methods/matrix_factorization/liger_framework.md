---
name: liger_framework
description: LIGER / iNMF — integrative NMF with shared W and dataset-specific V_i, λ penalty; single-cell joint clustering; UINMF extension adds unshared features for mosaic integration; rliger
metadata:
  type: stat-fact
---

LIGER (Welch 2019) applies iNMF (Yang & Michailidis 2016) (NMF basics → [[jnmf_framework]]). Each dataset X_i → cell factors F_i, shared weights W, dataset-specific weights V_i.
Objective: min Σ_i ||X_i − F_i (W + V_i)||_F^2 + λ Σ_i ||F_i V_i||_F^2, all ≥ 0.
- λ limits dataset-specific part → handles omic-specific noise/heterogeneity; larger λ = more shared.
- Post-hoc: each cell assigned to factor w/ highest loading; shared-factor neighbourhood graph connects cells w/ similar loading profiles → robust joint clustering.
- Single-cell; across datasets (horizontal/diagonal, needs shared features).
UINMF (Kriebel & Welch 2022): adds unshared-weights matrix term to iNMF objective → uses features present in only one or a subset of datasets → mosaic integration.
Package: R `rliger` 2.2.1 (CRAN; repo welch-lab/liger): `runINMF`, `runUINMF()`, `runIntegration(..., method = "UINMF")` (pkg docs, verified 2026-12-10).

**Source:** Baiao2025-kl p.4, p.10; cran.r-project.org/package=rliger, github.com/welch-lab/liger NAMESPACE (pkg docs, verified 2026-12-10)
