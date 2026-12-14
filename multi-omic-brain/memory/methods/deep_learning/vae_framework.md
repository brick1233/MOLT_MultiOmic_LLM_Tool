---
name: vae_framework
description: VAE - variational posterior, reparameterisation, ELBO = reconstruction − λ·KL, noise models; failure modes (posterior collapse) + MMD replacement; supervised task heads (OmiVAE, XOmiVAE, OmiEmbed, MMD-VAE)
metadata:
  type: stat-fact
---

## Model
Deep generative models learn data distribution → can generate realistic synthetic data. VAE (Kingma & Welling 2014): sample x ∈ R^p generated from latent z ∈ R^k, k ≪ p; prior p_θ(z), likelihood p_θ(x|z) (decoder params θ). Marginal p_θ(x) intractable → variational inference: encoder q_φ(z|x) approximates posterior p_θ(z|x); encoder outputs μ, σ. Reparameterisation: z = μ + σ ε, ε ~ N(0,1) → gradients flow through sampling.
Objective (Baiao Eq.5): ELBO = E_q[log p_θ(x|z)] − λ D_KL(q_φ(z|x) || p_θ(z)); loss = −ELBO. Term 1 reconstruction (e.g. MSE for Gaussian); term 2 KL regulariser pulling posterior to prior, weight λ hyperparameter (λ>1 ≈ β-VAE; general knowledge, not in source). Posterior usually Gaussian; single-cell counts → negative binomial likelihood better (sparsity, count nature).
Uses: imputation, denoising, augmentation, batch correction, joint embeddings; handles high-dim + incomplete data. Multimodal extension: [[multimodal_vae_framework]].

## Failure modes + MMD fix
(1) Imbalance — input dim ≫ latent dim → model prioritises reconstruction over matching posterior → poor generalisation, overfitting. (2) Decoder reconstructs without using z → uninformative latent (Baiao p.5-6); term "posterior collapse" + InfoVAE (Zhao 2019) = general knowledge, not in source.
Fix: replace KL with Maximum Mean Discrepancy (Gretton 2006) (Eq.6): MMD(p||q) = E_{p,p'}[k(z,z')] + E_{q,q'}[k(z,z')] − 2 E_{p,q}[k(z,z')], k positive-definite kernel (Gaussian common) → compares all moments of prior p(z) and aggregate posterior q(z). Used by MMD-VAE, CustOmics. MMD also used as modality/batch-alignment loss (Multigrate, MultiVI: [[multimodal_vae_framework]], [[multivi_framework]]) and for disentanglement (scDisInFact: [[disentanglement_learning]]).

## Supervised task heads
Plain VAE latent too general for a specific task → connect μ or z to NN head; add downstream loss to VAE loss (task-specific regulariser) → latent informative for reconstruction + task.
- OmiVAE (Zhang 2019): expression + methylation, pan-cancer classification.
- XOmiVAE (Withnell 2021): + Deep SHAP explaining feature and latent-dimension contributions → biomarkers.
- OmiEmbed (Zhang 2021): multi-task (classification, demographic/clinical reconstruction, survival); shared latent; downstream loss = weighted sum of task losses.
- MMD-VAE (Hira 2021): ovarian cancer tri-omics; subtype clustering, classification, survival; MMD instead of KL; improved performance on most omics datasets.
Tuning: loss weights between reconstruction, KL/MMD, task terms.
Benchmark evidence (VAE / stacked VAE / MMD-VAE as early vs late fusion embeddings + k-means): MMD-VAE and plain efVAE cluster most consistently; stacked VAE clusters worst but gives most clinically selective embeddings → [[dl_fusion_benchmark_leng2022]].

**Source:** Baiao2025-kl p.5-8 (Table 2); Leng2022-ql p.13, p.16-17, p.25-26
