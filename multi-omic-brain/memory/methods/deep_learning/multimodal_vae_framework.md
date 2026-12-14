---
name: multimodal_vae_framework
description: Multimodal VAEs - per-modality encoders, joint posterior by concatenation / mixture-of-experts / product-of-experts / MoPoE; scMVAE, scMM, Cobolt, Multigrate (PoE + MMD, reference mapping)
metadata:
  type: stat-fact
---

MVAE: encoder-decoder per omic + shared latent. Dominant deep strategy for integration. Joint posterior strategies:
(a) concatenation;
(b) MoE (Shi 2019): q(z|x_1:M) = Σ_i α_i q_i(z|x_i), usually α_i = 1/M; ELBO = weighted average of per-modality ELBOs; supports cross-modal generation;
(c) PoE: q(z|x_1:M) = Π_i q_i(z|x_i) — precision-weighted, sharper; missing modality simply dropped from product (posterior set to 1);
(d) mixture-of-product-of-experts (Sutter 2021, generalized multimodal ELBO).
Caveat: joint embeddings attenuate omic-specific patterns → cross-learning alternatives ([[deep_cca_cross_learning]]).

Examples:
- scMVAE: concatenation / NN concatenation / PoE; GMM prior → disentangled, interpretable latent; single-modal enc/dec for normalisation, denoising, imputation.
- scMM: MoE; latent traversals = pseudo cells varying one latent dim → correlate with features for interpretability; bidirectional cross-modal generation.
- Cobolt: PoE; mixes multi- and single-modality platforms.
- Multigrate (Lotfollahi 2022): PoE MVAE for mosaic integration, conditional on study labels; extra MMD loss minimising distance between joint latents of dataset pairs (batch alignment; MMD def: [[vae_framework]]); modality-specific enc/dec + shared decoder (common biology + omic-specific); missing modality via PoE posterior = 1 → joint from available modalities, reconstructs all. Supports multimodal reference atlas building, query mapping by transfer learning (scArches), imputation of missing omics.
- MultiVI (weighted-average joint latent): [[multivi_framework]].

**Source:** Baiao2025-kl p.8-10
