---
name: mogonet_framework
description: MOGONET - per-omic sample-similarity graphs + GCN per omic + VCDN cross-omic label-correlation fusion; supervised classification + biomarkers; no biological priors; Python/PyTorch
metadata:
  type: stat-fact
---

GNN background: GNNs process graph-structured data; GCNs = dominant type (convolution over graph neighbourhoods, fixed normalized-degree neighbour weights).
MOGONET (Wang et al. 2021 Nat Commun): supervised classification. Builds sample similarity network per omic; GCN per omic learns omic-specific embeddings / label predictions from omic-specific network + node features; combined via View Correlation Discovery Network (VCDN) exploiting cross-omic label correlation (VCDN described in Tanvir2024-oq; not described in Baiao2025-kl). Original inputs mRNA, DNA methylation, miRNA; datasets BRCA, brain, pan-kidney. Also biomarker identification.
Outcome type: categorical; matched samples; bulk.
Limitations: sample similarity only, no biological interaction priors (PPI) (Baiao2025-kl); GCN fixed neighbour weights, no neighbour importance (Tanvir2024-oq — motivation for [[mogat_framework]]). Did not run with 8 omics in MOGAT benchmark; scores there: [[mogat_benchmark_results]].
Implementation: Python/PyTorch, GitHub txWang/MOGONET (`main_mogonet.py`, `models.py`) (pkg docs, verified 2026-12-10).
Related GNN methods: [[gnn_multiomics_related_methods]].
Name clash: Leng2022-ql calls MOGONET 'moGCN' (≠ MoGCN Li 2022 in [[gnn_multiomics_related_methods]]). Leng's 'moGAT' = MOGONET with each per-omic GCN replaced by a GAT, VCDN kept; ≠ Tanvir2024 [[mogat_framework]]. Leng's graph: cosine similarity between samples, edges kept if ≥ threshold ε; GCN adjacency normalised D^-1/2(A+I)D^-1/2; total loss = Σ per-omic GCN CE + γ·VCDN CE (γ trade-off). Benchmark results → [[dl_fusion_benchmark_leng2022]].

**Source:** Baiao2025-kl p.5; Tanvir2024-oq p.2, 4; github.com/txWang/MOGONET (verified 2026-12-10); Leng2022-ql p.3, p.5, p.21-22
