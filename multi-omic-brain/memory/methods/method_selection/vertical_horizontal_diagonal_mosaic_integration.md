---
name: vertical_horizontal_diagonal_mosaic_integration
description: Integration settings by sample/modality overlap — vertical, horizontal, diagonal, mosaic — and the core tasks (dim. reduction, batch correction, imputation) each implies; pick setting before method
metadata:
  type: stat-fact
---

Setting = which samples share which omics (notation: M matrices X_i ∈ R^{n_i × p_i}, i=1..M):
- **Vertical**: different omics, same samples (matched). Default for CCA/PLS/DIABLO, JIVE, iCluster, MOFA, SNF. mixOmics calls this N-integration ([[mixomics_method_selection]]).
- **Horizontal**: same omics, different sample groups (batches, cell models) → mainly batch effect correction. mixOmics analogue: P-integration (MINT).
- **Diagonal**: different omics, different sample groups (no shared samples) → infer inter-modality relationships; needs latent-space alignment (SCIM, GLUE adversarial) or feature-link graph.
- **Mosaic**: modalities overlap partially across samples → leverage overlap to infer relationships + impute missing modalities (UINMF, Multigrate, MIDAS, scVAEIT, StabMap, scMoMaT).
Rule: pick by setting first. Most classical methods (CCA, PLS, JIVE, iCluster) assume matched samples; NEMO tolerates partial samples ([[nemo_framework]]).

Core tasks:
- Dimensionality reduction: low-dim joint space capturing variability across omics → clustering (subtyping), classification.
- Batch effect correction: attenuate technical bias, keep biology; success = samples cluster by tissue/cell type, not technical artifact → [[batch_and_confounder_adjustment]].
- Imputation: denoising + augmentation; randomly missing features vs entire missing modality (latter = mosaic) → [[missing_data_method_choice]].

**Source:** Baiao2025-kl p.1-2 (Fig. 1), p.4, p.10
