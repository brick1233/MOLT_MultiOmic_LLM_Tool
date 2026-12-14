---
name: disentanglement_learning
description: Disentangled representation learning in VAEs - scDisInFact (MMD on shared/condition latents, group lasso), MIDAS (information bottleneck, bio vs technical)
metadata:
  type: stat-fact
---

DRL: latent separates independent factors of variation → interpretability, generalisability.
- scDisInFact (Zhang 2024): scRNA multi-batch multi-condition; shared-bio latent z_s and unshared-bio (condition) latent z_u. MMD term on z_s (Eq.12): Σ_c Σ_{i∈B_c} MMD(z_s^ref || z_s^i) → z_s independent of condition + batch. MMD on z_u (Eq.13) within condition → independent of batch, keeps condition signal. + group lasso feature selection + cross-entropy condition prediction from z_u → batch removal, condition-associated genes, perturbation prediction. (MMD definition: [[vae_framework]].)
- MIDAS (He 2024): PoE MVAE, mosaic single-cell; self-supervised + information-theoretic disentanglement (Information Bottleneck loss) splitting joint embedding into biological state vs technical noise; alignment term; dimension reduction, imputation, batch correction, knowledge transfer. Missing-modality mechanism: [[missing_modality_handling]].

**Source:** Baiao2025-kl p.10
