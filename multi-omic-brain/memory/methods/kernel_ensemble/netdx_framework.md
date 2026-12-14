---
name: netdx_framework
description: netDx model — PSNs (nodes samples, edges similarity), LASSO variable selection + network-level class-homogeneity score, fusion by averaging, label propagation (GeneMANIA); needs correlated discriminant feature sets
metadata:
  type: stat-fact
---

1. Build PSN per data type or feature set: nodes = samples, edges = pairwise similarity.
2. Feature selection per class at network level: GeneMANIA query-driven regularized (constrained) regression over all PSNs, query = training patients of class L; network weight ↑ with enrichment of (+,+) edges (ideal PSN links all same-class patients, none across classes). Repeated over resamplings of training set; feature score = # resamplings w/ positive weight (0..featScoreMax). Features scoring ≥ cutoff (paper: ≥9/10) selected. **Modifiable:** cutoff ↑ → specificity ↑, sensitivity ↓.
   - LASSO = optional variable-level prefilter (within CV loop, non-zero-coef variables only), used when PSNs are per individual variable and few variables carry signal; not core step, not advised for pathway features.
3. Fuse selected PSNs by averaging similarity scores → integrated network.
4. Classify new samples by label propagation (GeneMANIA algorithm).
- Limit: similarity-based → needs correlated discriminant feature sets; full-block similarities uninformative when signal sparse.
- Prediction detail: per class, selected PSNs averaged → one integrated network per class; label propagation from that class's training patients ranks all patients; test patient → class with highest similarity rank. Test patients must be nodes in every PSN (similarity to training patients needed).
- Feature design trade-off: one PSN per data type (least interpretable, fewest features) vs per variable (interpretable, overfit/compute risk, e.g. SNPs) vs per pathway (gene sets 10-200 genes → ~2,000 PSNs from >20,000 genes; similarity = Pearson over member genes; genes outside pathways dropped).
- Similarity rules (paper base model): Pearson if data type >~5-6 variables; else normalized similarity S(a,b)=1-|a-b|/(max(G)-min(G)), averaged across ≤5 variables. Alternatives: Pearson/Euclidean + local exponential scaling (SNF-style), RBF.
- Sparsification = key tuning lever (attributed with GeneMANIA regularization for performance): edge cutoff (0.3 for Pearson; smallest non-zero if exp-scaled), topX strongest edges per patient (GeneMANIA default 50; 30-50 tuned), optional maxEdges cap (3,000-6,000) + re-add strongest edge for any dropped patient. Optimum dataset-specific. **Modifiable:** cutoff, topX, maxEdges.
- Diagnostic: integrated PSN of selected features → dissimilarity 1-similarity → Dijkstra mean shortest path within vs between class, one-sided WMW.
- Linear: averaging similarities; no non-linear network combination (single SVM beat it on LUSC). Pathway-level scoring more conservative than GSEA (80 vs 126 pathways, 48% overlap) due to regularized redundancy removal.
Sample-similarity family shares n-not-p scaling → [[mkl_framework]]; unsupervised PSN fusion → [[snf_framework]].

**Source:** Novoloaca2024-mq p.4, p.6; Pai2019-ba p.2-5, p.7-9; pkg docs netDx 1.12.0 R/buildPredictor.R @param preFilter (verified 2026-12-11)
