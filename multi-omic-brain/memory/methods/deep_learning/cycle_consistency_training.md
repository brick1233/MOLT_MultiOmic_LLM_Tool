---
name: cycle_consistency_training
description: Cycle-consistency losses (cycleGAN-inspired) for intra/cross-modal consistency - scMVP, sciCAN, Portal
metadata:
  type: stat-fact
---

Intra-modal: re-encode decoded output with same encoder, match original latent. Cross-modal: decode embedding into other modality, re-encode with that modality's encoder, match original.
- scMVP (Li 2022): di-omics vertical; GMM prior; multi-head self-attention for scATAC, simpler attention for scRNA; consistency loss L = D_KL(q(z|x1,x2)||q(z|x̂1)) + D_KL(q(z|x1,x2)||q(z|x̂2)) (Eq.10) → robust integration, imputation.
- sciCAN (Xu 2022): shared encoder with noise contrastive estimation + cycleGAN; two discriminators (latent modality; real vs generated); cycle loss.
- Portal (Zhao 2022): dual encoders/generators/discriminators; autoencoder loss + alignment loss + cosine similarity loss; atlas-scale.
Gains: attenuated batch effects, consistency, better reconstruction, cross-omics translation. Discriminator basics: [[adversarial_alignment_framework]].

**Source:** Baiao2025-kl p.9-10
