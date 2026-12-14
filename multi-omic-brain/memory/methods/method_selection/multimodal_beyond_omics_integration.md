---
name: multimodal_beyond_omics_integration
description: Adding clinical, imaging, EHR, wearable data to omics — structured vs unstructured, numeric vs categorical covariates as blocks, example frameworks
metadata:
  type: stat-fact
---

- Structured tabular data (expression, clinical measures) easy to align across samples; unstructured (images, clinical text/EHR needing language models) needs advanced modelling (Baiao2025-kl).
- Numeric phenotype/clinical variables can be added as separate block in MOFA or DIABLO. Categorical (nominal/ordinal) cannot be included directly — category distances not comparable, numeric recoding misleading → test associations with omics features separately (partial correlation, association tests) (Anagho-Mattanovich2026-ju). mixOmics accepts non-omics blocks (clinical, spectral imaging) ([[mixomics_method_selection]]).
- Label leakage: clinical features that define the outcome (e.g. ER/PR/HER2 for PAM50) must not be predictors ([[deep_vs_classical_tradeoffs]]); Singh removed PAM50 genes from mRNA block for same reason ([[diablo_implementation]]).
- Example frameworks (Baiao2025-kl): Cheerla & Gevaert — modality-specific FFNNs + CNN (histopathology) → unified embedding, Cox loss for survival; DyAM (Vanguri 2022) — attention fusion of clinical, genomic, CT radiomic, pathology for PD-(L)1 response (mechanism → [[early_intermediate_late_integration]]); Sammut, Carrillo-Perez late fusion → [[ensemble_late_fusion]].
- Supervised prediction with established clinical predictors + omics: consider favoring clinical block (unpenalized offset / mandatory split candidates; not a default, gain depends on clinical informativeness); always report clinical-only baseline → [[clinical_omics_block_prioritization]].

**Source:** Baiao2025-kl p.11; Anagho-Mattanovich2026-ju p.9; Herrmann2021-pt p.2, p.5, p.12-13
