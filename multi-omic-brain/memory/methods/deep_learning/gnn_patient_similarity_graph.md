---
name: gnn_patient_similarity_graph
description: Building per-omic patient similarity graphs for GNN classifiers (MOGAT) - Pearson (continuous), Jaccard (binary mutation), Gower (mixed clinical), kNN k=3; transductive
metadata:
  type: stat-fact
---

One graph per data type; node = patient; edge = high similarity.
Metric by data type (MOGAT):
- Pearson correlation: mRNA, miRNA, lncRNA, co-expression eigengenes, CNA, DNA methylation.
- Jaccard: binary mutation matrix.
- Gower: clinical (mixed categorical + continuous).
Sparsification: per patient keep top 3 most similar patients as edges (kNN, k=3).
Edge counts: TCGA (920 nodes) 2108–2752 per graph; METABRIC (1372 nodes) 4593–5329.
Similarity computed on selected (post-Boruta), z-scored features (UNVERIFIED which exact matrix; paper says similarity matrix per data type).
Transductive: graph built on all patients incl. test (labels masked) — implied by single-graph training; repo loads precomputed `edges_<network>.pkl` (graph-building code not in main scripts — UNVERIFIED location).
Similarity values stored as 3rd edge-list column but ignored by repo's GATConv → effectively unweighted kNN graph (verified; [[mogat_implementation]]).
No sensitivity analysis on k or metric reported.
Leakage note: graph construction and feature selection should sit inside CV folds if test nodes must stay unseen.

Portable (inference): proteomics/metabolomics → Pearson/Spearman or cosine; PRS (single/few continuous scores) gives weak graph; mixed clinical → Gower.

**Source:** Tanvir2024-oq p.12-13, Table 3 p.9, Table 4 p.11; repo mogat1.py L201 (repo, verified 2026-12-10)
