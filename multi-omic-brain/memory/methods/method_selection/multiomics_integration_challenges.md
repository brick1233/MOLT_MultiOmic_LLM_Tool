---
name: multiomics_integration_challenges
description: Why multi-omics integration is hard — p >> n, cross-platform heterogeneity, sparsity/missingness, data-type diversity (no one method fits all), interpretability, data scarcity for deep models
metadata:
  type: stat-fact
---

- High dimensionality: thousands of features ≫ samples → hurts inference; classical CCA ill-defined ([[cca_framework]]) (Baiao2025-kl; Novoloaca2024-mq).
- Heterogeneity: different lab techniques/platforms → inconsistent distributions across omics (continuous, count, discrete); technical heterogeneity dilutes biological signal (both).
- Data-type diversity → no "one method fits all omics" (Novoloaca2024-mq).
- Sparsity/missing values: experimental limits, QC failures, incomplete sampling → unbalanced, incomplete datasets (missing features or whole modalities) (Baiao2025-kl) → [[missing_data_method_choice]].
- Interpretation: huge selected feature sets (Novoloaca2024-mq); nonlinear models hard to interpret (Baiao2025-kl).
- Data scarcity for deep models: few large multi-omics cohorts (Baiao2025-kl) → [[deep_vs_classical_tradeoffs]].
- Joint embeddings attenuate omic-specific signal (Baiao2025-kl).
Method-level limits of linear latent integration (MOFA/DIABLO) → [[multiomics_integration_limitations]].

**Source:** Baiao2025-kl p.1, p.9, p.11; Novoloaca2024-mq p.1
