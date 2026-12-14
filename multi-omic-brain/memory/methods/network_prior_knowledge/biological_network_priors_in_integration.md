---
name: biological_network_priors_in_integration
description: Biological interaction networks (PPI, regulatory, pathway) as prior structure in integration — PPI-GCN, GLUE, omicsGAN, mosGraphGPT, DeePathNet; classical R option SIDANet; contrast sample-similarity GNNs
metadata:
  type: stat-fact
---

Sample-similarity GNNs (e.g. MOGONET, [[mogonet_framework]]) ignore biological interaction data. Prior-knowledge variants:
- Zhuang 2023: GCN for COPD classification integrating transcriptomics + proteomics on PPI network.
- GLUE: graph VAE over prior regulatory feature graph (e.g. ATAC peak–gene links) guides cross-omic feature embeddings (detail → [[adversarial_alignment_framework]]).
- omicsGAN: inter-omic interaction network adjacency matrix used to generate one omics from another ([[adversarial_alignment_framework]]).
- mosGraphGPT: multi-omic profiles as signalling graphs ([[foundation_models_multiomics]]).
- DeePathNet: transformer over cancer pathways ([[foundation_models_multiomics]]).
Network methods aim to reveal pathways/key biomarkers via topology. Causal signed-PKN alternative → [[cosmos_use_case]]; pathway kernels → [[pimkl_use_case]].
- Classical (non-deep) R option: SIDANet = supervised sparse LDA+CCA with per-view network-Laplacian penalty (connected features selected/dropped together; fails on opposite-sign connected features; complete data only) → [[sida_use_case]], [[sida_framework]]. PPI prior e.g. HPRD; PHI application: HPRD gene–gene network (519 edges) on gene-expression view only; no metabolomics network stated.

**Source:** Baiao2025-kl p.4–5, p.9, p.12; Safo2022-pf p.9, p.13, p.15
