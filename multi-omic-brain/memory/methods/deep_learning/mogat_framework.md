---
name: mogat_framework
description: MOGAT architecture - one 2-layer GAT per omic graph, all graphs share same concatenated all-omics node features, hidden embeddings concatenated then MLP classifier; hybrid early/late integration
metadata:
  type: stat-fact
---

Pipeline (paper):
1. Per omic: patient similarity graph, top-3 neighbours per patient (see [[gnn_patient_similarity_graph]]).
2. Node feature matrix = concatenation of selected features from ALL omics (TCGA 920 x 3577; METABRIC 1372 x 3345). Same X for every graph; only edges differ per omic.
3. One GAT per graph (8 TCGA, 6 METABRIC), supervised on subtype labels; same architecture each: 2 graph attention layers (layer math: [[gat_framework]]).
4. Hidden-layer embedding per GAT, 512-dim (8 x 512 = 4096 TCGA; 6 x 512 = 3072 METABRIC).
5. Concatenate embeddings → MLP classifier. (Repo deviation → [[mogat_implementation]].)

Integration type: hybrid. Early integration in node features (all omics concatenated; authors' "interaction between omics"), per-omic graph structure, late/intermediate fusion by embedding concatenation. No learned cross-omic fusion module (contrast MOGONET VCDN, [[mogonet_framework]]).

Assumption (stated): patients similar in an omic likely share outcome; not all similar neighbours equally important → attention.

Overfitting: authors flag high dimensionality (~80K raw features vs 920 patients) → Boruta selection. No dropout/regularization described in paper text (repo uses dropout p=0.5).

Transductive setup → [[mogat_implementation]].

**Source:** Tanvir2024-oq p.3, 12-14; repo github.com/MezbahJUCSE39/MOGAT (repo, verified 2026-12-10)
