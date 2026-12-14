---
name: deep_cca_cross_learning
description: Deep/nonlinear CCA-type and cross-learning models keeping separate coordinated latents - SDGCCA, VIPCCA, VIMCCA, DCCA teacher-student attention, JAMIE correspondence matrix
metadata:
  type: stat-fact
---

Why: linear CCA lacks nonlinearity + scalability (linear CCA/SGCCA: [[sgcca_rgcca_framework]]); joint MVAE embeddings lose omic-specific signal and need all modalities at training → keep separate per-omic latents, coordinate them.
- SDGCCA (supervised deep GCCA, Moon 2022): bulk multi-omics classification.
- VIPCCA (Hu 2022): nonlinear CCA for unpaired single-cell alignment.
- VIMCCA (Wang 2023): multi-view latent variable model for paired single-cell multimodal data.
- DCCA (Zuo 2021): separate VAE per omic; mutual supervision via cross-omics attention transfer (trained teacher network on one modality guides student on other); alignment term L = β Σ_k (z2_k − z1_k)^2 (Eq.9).
- JAMIE (Cohen Kalafut 2023): di-omics; cross-modal correspondence matrix F for partially aligned samples; correlation-based latent aggregation via F; combination loss (separate ≈ aggregate latents) + alignment loss (cross-modal cell similarity); cross-modal imputation; SHAP feature prioritisation.

**Source:** Baiao2025-kl p.2-3, p.9
