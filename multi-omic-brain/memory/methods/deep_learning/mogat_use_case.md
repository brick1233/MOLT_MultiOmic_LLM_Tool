---
name: mogat_use_case
description: MOGAT (GAT on per-omic patient similarity graphs) for supervised multi-omic subtype classification; tested only at n=920/1372, only vs GNN comparators; exploratory at small n
metadata:
  type: stat-fact
---

Question answered: supervised node classification. Node = patient, one patient similarity graph per omic. Output = class label (paper: 5 PAM50 subtypes Basal, HER2, LumA, LumB, Normal-like). Embeddings also reused for PCA/tSNE visualization and Cox risk scores (see [[mogat_benchmark_results]]).

Pick when: known class labels; several omic layers on same patients; belief that neighbour patients should be weighted unequally (GCN averages neighbours with fixed weights, GAT learns per-neighbour weights; see [[gat_framework]]).

Requirements / limits (stated or implied):
- Supervised only; number of classes known beforehand. Authors suggest pairing with clustering for unknown-k (future work, not done).
- Complete cases only (intersection of samples across omics; see [[mogat_preprocessing]]). No missing-omic handling.
- Evaluated only at n=920 (TCGA-BRCA) and n=1372 (METABRIC). NO small-n evaluation (no subsampling, no learning curves); behaviour at n in low 100s untested.
- No comparison vs classical/non-graph multi-omic methods (no DIABLO, MOFA, RF, SVM, elastic net). Only GNN comparators (MOGONET, SUPREME) → paper cannot show GAT beats simpler methods.
- Authors: attention adds compute overhead; slower on large graphs.
- Authors excluded protein expression as possibly redundant with mRNA ("integrating seven omics might be an overkill"); untested claim.
- No feature-level interpretability (no attention-weight or biomarker analysis); only omic-level leave-one-out ablation.

Small clinical cohorts (proteomics, metabolomics, PRS; n~100s): treat as exploratory. Per-class n becomes tiny (e.g. 5 classes, 20% test set). Benchmark vs regularized linear / DIABLO baselines on same splits before trusting. Reference repo has confirmed test-set leakage — do not reuse its training loop as-is (see [[mogat_implementation]]).

**Source:** Tanvir2024-oq p.1-2, 7-8, 12
