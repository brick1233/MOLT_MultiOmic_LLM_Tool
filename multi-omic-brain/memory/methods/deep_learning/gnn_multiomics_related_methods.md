---
name: gnn_multiomics_related_methods
description: Other GNN multi-omic methods - MoGCN, M-GCN, Li 2021 GCN, Guo 2022 attention-GCN, AEMVC, MODIG, scMoGNN; patient-node vs gene-node design choice
metadata:
  type: stat-fact
---

- Li et al. 2021: GCN, 28 cancer types (pan-cancer), expression + CNA features, gene-level knowledge graphs (GGI, PPI, co-expression).
- AEMVC (Zhou 2022): anchors for sample similarity networks + graph convolutional autoencoder; unsupervised clustering for novel subtypes (breast, brain, colon, kidney).
- Guo 2022: GCN on PPI graph (expression, CNA, methylation) + attention on GCN embeddings; breast subtypes.
- MoGCN (Li 2022): autoencoder feature extraction + similarity network fusion (SNF, [[snf_framework]]) for patient graph + GCN; breast subtypes, pan-kidney; expression, CNA, RPPA.
- M-GCN (Yin 2022): HSIC LASSO feature selection, Pearson patient graph; expression, SNV, CNA; breast, stomach.
- MODIG (Zhao 2022): GAT for cancer driver gene identification (not subtyping).
- scMoGNN: single-cell modality prediction, matching, joint embedding (Baiao2025-kl).
- Core methods with own atoms: [[mogonet_framework]], [[supreme_framework]], [[mogat_framework]].
Design choice (MOGAT discussion): patient-as-node (node classification) lets any omic be features incl. miRNA, lncRNA, eigengenes; gene-as-node (graph classification) restricts to gene-mapped omics (expression, mutation, CNV, methylation) unless separate GATs per omic.
Inference: metabolomics/PRS lack one-to-one gene mapping → patient-node design is the workable one.

**Source:** Tanvir2024-oq p.2, 8; Baiao2025-kl p.5
