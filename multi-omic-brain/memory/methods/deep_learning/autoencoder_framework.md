---
name: autoencoder_framework
description: Autoencoders - encoder/decoder compression to joint embedding; uses in cross-modality translation, prognosis/subtyping, clustering, batch correction
metadata:
  type: stat-fact
---

Unsupervised; encoder compresses input to low-dim latent (embedding), decoder reconstructs; trained on reconstruction loss.
Multi-omics uses: cross-modality translation (BABEL; imaging↔sequencing); joint dim. reduction with latent used downstream for prognosis/subtyping (Chaudhary 2018 liver cancer survival, DeepProg, MultiGATAE, DeepAutoGlioma); clustering (scDCCA-type, MOCSS shared + specific latents); drug synergy; batch correction (SMILE; AIME confounder adjustment).
Most prominent extension: VAE (probabilistic, generative) → [[vae_framework]].
- Caveat Chaudhary 2018 (HCC; RNA-seq + methylation + miRNA): early-integration AE; latent features filtered by survival association before clustering → not unsupervised; survival difference between resulting clusters expected by construction (inference). Compared only vs original features and PCA features. Liang 2015 (ovarian; expression + methylation + miRNA; Deep Belief Network, per-omic hidden layers → shared layers; binary 3-dim code → 2^3 = 8 clusters): compared only vs k-means on concatenated omics, no other multi-omic method. Both use few layers because n ≪ p (overfitting risk) → [[deep_vs_classical_tradeoffs]].
- AE/DAE early vs late fusion embeddings + k-means benchmarked (no classical baselines) → [[dl_fusion_benchmark_leng2022]].

**Source:** Baiao2025-kl p.5; Rappoport2018-mj p.10
