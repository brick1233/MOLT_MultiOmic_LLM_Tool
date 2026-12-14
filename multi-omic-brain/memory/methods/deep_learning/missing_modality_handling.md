---
name: missing_modality_handling
description: How mosaic/missing-modality methods handle absent omics - PoE dropping, random masks, zero padding + decoder masking, whole-omic dropout, single-modality latent, zero attention; deep transfer-learning imputers; non-deep alternatives
metadata:
  type: stat-fact
---

Mosaic challenges: batch variation, robust imputation.
Deep mechanisms:
- PoE dropping (missing posterior = 1): Multigrate, Cobolt ([[multimodal_vae_framework]]).
- Random masks during training (scVAEIT, Du 2022): conditional VI predicts masked features from observed → imputation + denoising.
- Zero-pad missing features to fixed size + decoder masking removes padding → imputed values (MIDAS).
- Whole-omic dropout (MOSA, [[mosa_framework]]).
- Latent from available modality only (MultiVI, [[multivi_framework]]).
- Zero attention for absent modality (DyAM, [[early_intermediate_late_integration]]).
Non-deep: UINMF, scMoMaT (matrix factorization); StabMap (Ghazanfar 2024, stabilised mosaic using unshared features); NEMO handles partial samples ([[nemo_framework]]); MOFA handles missing values natively ([[mofa_framework]]).
Contrast: MOGAT/MOGONET/SUPREME need complete cases ([[mogat_preprocessing]]).
- Deep transfer-learning imputers of a whole missing omic (Song 2020 review, Table 5): TDimpute (Zhou X. 2019; DNN maps methylation→expression; trained only on samples with both layers; TCGA pan-cancer 8,856 samples, 33 cancers); cTP-net (scRNA→surface protein; SAVER-X denoise + multi-branch DNN, L1 loss; UMI input only, weak on unrelated cell types); Seurat v3 (R; CCA + MNN anchors, reference→query transfer; cTP-net slightly better on CITE-seq PBMC). Single-cell tools = pointer only.
- Sample-overlap rule for any cross-omic imputer → [[integrative_multiomics_imputation]]; validation design → [[imputation_benchmark_design]].
- Multi-view AE for imputation (per-omic sub-encoders → concatenated layer → shared bottleneck → per-omic decoders; omic-specific loss functions) = authors' future-work proposal, not implemented or tested.

**Source:** Baiao2025-kl p.4, p.8, p.10-11; Tanvir2024-oq p.9; Song2020-wr p.7 (Table 5), p.10-13
