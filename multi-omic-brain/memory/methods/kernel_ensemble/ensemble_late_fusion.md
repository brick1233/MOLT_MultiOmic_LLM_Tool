---
name: ensemble_late_fusion
description: Ensemble/late-fusion classifiers — per-modality models (LR, SVM, RF, CNN) combined at output; Sammut 2022, Carrillo-Perez 2022; drop missing modality per patient
metadata:
  type: stat-fact
---

Late fusion = train per-modality models, combine outputs (integration-stage taxonomy → [[early_intermediate_late_integration]]; meta-learned weighting → [[stacked_generalization_use_case]]).
- Sammut 2022 (breast cancer therapy response): modality-specific feature selection, then unweighted ensemble of logistic regression, SVM, random forest over clinical, genomic, transcriptomic, digital pathology, treatment data → high predictive performance.
- Carrillo-Perez 2022 (NSCLC): CNN on histology + SVM on omics, outputs fused.
- Advantages: each modality modelled w/ suitable learner; missing modality can be dropped per patient (cf. DyAM zero-attention masking → [[early_intermediate_late_integration]]).

**Source:** Baiao2025-kl p.11
