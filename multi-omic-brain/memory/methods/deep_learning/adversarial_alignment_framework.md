---
name: adversarial_alignment_framework
description: GANs (omicsGAN, Wasserstein) and adversarial latent alignment in VAEs - discriminator on modality/batch; SCIM, GLUE, scCross; why GANs usually become VAE regularisers
metadata:
  type: stat-fact
---

GAN (Goodfellow): generator maps noise → data; discriminator separates real vs synthetic; jointly (adversarially) optimised.
- omicsGAN (Ahmed 2021): Wasserstein GAN; generator synthesises one omic from other omics + interaction-network adjacency; discriminator real vs synthetic; learns inter-modality relations (mRNA/miRNA).
Limits of standalone GANs: training two networks complex/unstable, scales poorly to many modalities, needs large n → adversarial terms usually embedded in VAEs as regulariser instead.

Adversarial alignment in VAEs: discriminator predicts modality or batch from latent samples; encoders trained to fool it → modality/batch-invariant latent, attenuated batch effects (penalty added to VAE loss).
- SCIM (Stark 2020): diagonal integration; technology-invariant latent; cells paired across technologies via fast bipartite matching on latents.
- GLUE (Cao & Gao 2022): diagonal; omic-specific VAEs for cell latents + graph VAE on prior-knowledge feature graph for feature latents; inner product of cell × feature latents reconstructs data; discriminator aligns cell embeddings across omics + batches; also regulatory inference.
- scCross (Yang 2024): modality-specific VAEs → FFNN aligner to shared latent; global discriminator on omic origin; cross-modal translation (encode one omic, decode another); modality-specific discriminators real vs cross-generated; in silico perturbation.
- MultiVI adversarial batch penalty: [[multivi_framework]]. Cycle-consistency variants with discriminators (sciCAN, Portal): [[cycle_consistency_training]].

**Source:** Baiao2025-kl p.9 (Table 2 p.7)
