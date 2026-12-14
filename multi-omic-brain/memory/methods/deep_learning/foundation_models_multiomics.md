---
name: foundation_models_multiomics
description: Transformer foundation models for omics (scGPT, scFoundation, GET, mosGraphGPT, scmFormer, DeePathNet, PathChat); caveat - cited preprints report they do not yet beat linear baselines for perturbation prediction
metadata:
  type: stat-fact
---

Self-attention transformers pre-trained on large diverse data, fine-tuned via transfer learning with far less data.
- scFoundation: tens of millions scRNA profiles; annotation, perturbation, gene modules.
- scGPT: >33 million cells; batch correction, perturbation, GRN; moving toward multi-omics.
- mosGraphGPT: multi-omic signalling graphs; phenotype prediction, pathways.
- scmFormer: multi-task transformer, transcriptomics + proteomics; label transfer, imputation, spatial.
- GET: chromatin accessibility + sequence → expression; TF networks.
- DeePathNet (Cai 2024): transformer integrating multi-omics with cancer pathways.
- PathChat: vision encoder >100 million patches, 13B LLM, 1.18 million image–caption pairs, >450 000 instructions.
Caveat: Baiao text = "concerns remain" on performance vs state-of-the-art ML; cites PertEval-scFM (Wenteler 2024) and Ahlmann-Eltze 2024 ("deep learning-based predictions of gene perturbation effects do not yet outperform simple linear methods") — both bioRxiv preprints, not read here → always compare vs linear baselines (general baseline rule: [[benchmark_sources_and_baselines]]).

**Source:** Baiao2025-kl p.11-12, p.18 (refs 189, 192, 193)
