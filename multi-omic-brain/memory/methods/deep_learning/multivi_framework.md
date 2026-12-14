---
name: multivi_framework
description: MultiVI - scvi-tools MVAE, covariate conditioning, omic-specific noise models, weighted latent average + symmetric KL alignment; mosaic single-cell (RNA, ATAC, protein)
metadata:
  type: stat-fact
---

MultiVI (Ashuach 2023), built on scVI/totalVI. Trained conditional on covariates (batch); tailored noise model per omic. Joint latent = distributional average: z = w1 z1 + w2 z2, w1 + w2 = 1 (Eq.7); weights sample-specific or global, learned. Single-modality sample → latent from that modality only → mosaic (paired + unpaired cells).
Alignment penalty between modality latents: symmetric Jeffrey's divergence L = D_KL(q(z1)||q(z2)) + D_KL(q(z2)||q(z1)) (Eq.8); MMD alternative explored. Plus adversarial penalty for batch effects ([[adversarial_alignment_framework]]).
Tasks: joint embedding, differential expression, imputation of missing features/modalities, batch correction; scRNA, scATAC, surface protein.
Implementation: Python `scvi-tools` (library named in source); class `scvi.model.MULTIVI` (pkg docs, verified 2026-12-10; scvi-tools 1.5.3 on PyPI).

**Source:** Baiao2025-kl p.7-8; github.com/scverse/scvi-tools src/scvi/model/__init__.py (verified 2026-12-10)
