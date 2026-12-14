---
name: jdr_factor_evaluation_protocol
description: Evaluating unsupervised jDR factors without labels (Cantini 2021) — consensus k-means on factor matrix + JI/ARI, per-factor Cox with Bonferroni, Kruskal-Wallis/Wilcoxon vs clinical covariates, selectivity score, fgsea preranked on metagenes, C-index
metadata:
  type: stat-fact
---

Applicable to MOFA, MCIA, JIVE, RGCCA, intNMF and similar outputs (factor matrix F = samples × k; weights A_i = features × k; transcriptome weight columns = 'metagenes'). Metric definitions + generic R calls → [[embedding_clustering_evaluation_metrics]].

1. Choose the factor matrix: shared methods → F; mixed (JIVE, MSFA) → joint F; omics-specific (MCIA, RGCCA) → the paper used the transcriptome block. Other blocks can hold signal (RGCCA miRNA factor was the only survival hit in ovarian) → **Modifiable:** evaluate every block's factors.
2. Clusters from factors: `stats::kmeans(F, centers = K)` repeated 1000× (k-means is stochastic) → consensus = most frequent sample-cluster assignment. intNMF/iCluster give clusters directly. Note `kmeans` defaults `nstart = 1`, `iter.max = 10`; consensus procedure details beyond 'most frequent associations' unverified.
3. Agreement with known groups: Jaccard index and ARI (`mclust::adjustedRandIndex(x, y)`). ARI corrects RI for chance (RI is high for random partitions).
4. Survival: Cox PH per factor, Bonferroni across factors, threshold 0.05. Whether factors were tested singly or jointly is not stated.
5. Clinical covariates: Kruskal-Wallis for multi-class annotations (age, days to new tumour) and Wilcoxon rank-sum for binary ones (gender, neoadjuvant therapy). Covariate filter: drop redundant ones, those missing in >50% of samples, and non-biological IDs (vial number, patient id).
6. Selectivity score over factor × annotation links (formula in [[embedding_clustering_evaluation_metrics]]). Good method: many associated factors with S above the cross-method average.
7. Biology: each metagene = gene ranking → preranked GSEA. `fgsea::fgsea(pathways, stats, minSize = 1, maxSize = length(stats) - 1, ...)` (installed 1.36.2; benchmark 1.16). Gene sets: Reactome, GO, MSigDB Hallmarks. Count metagenes with ≥1 enriched set plus selectivity. **Modifiable:** minSize/maxSize (defaults include tiny sets; restricting e.g. 15–500 is common practice, not from paper), FDR cutoff. Enrichment workflow → [[factor_component_pathway_enrichment]].
8. Known groups, no clustering needed (paper: single-cell cell lines): C-index on factors 1–2 (intra- vs inter-group distances, 0 = best).

Caveats:
- Without ground truth, agreement with existing subtypings (PAM50-like, COCA) is not validation.
- Imposing one k on all methods is fair but suboptimal per method.

**Source:** Cantini2021-zy p.4-8, p.11; pkg docs fgsea 1.36.2, survival 3.8.3, mclust 6.1.4, stats kmeans (installed, verified 2026-12-11)
