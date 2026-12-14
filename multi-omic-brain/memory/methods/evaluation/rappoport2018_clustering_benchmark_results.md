---
name: rappoport2018_clustering_benchmark_results
description: Rappoport & Shamir 2018 unsupervised multi-omic clustering benchmark — 9 methods × 10 TCGA cancers (expr+methyl+miRNA), survival/clinical results, k chosen, runtimes, single-omic often as good; repo k-selection bug inflates MCCA/LRAcluster k
metadata:
  type: stat-fact
---

Design: 10 TCGA cancers (AML, BIC, COAD, GBM, KIRC, LIHC, LUSC, SKCM, OV, SARC), 3 omics each (gene expression, DNA methylation, miRNA), n = 170 (AML) – 621 (BIC). Methods: early = k-means + spectral on concatenation, LRAcluster; similarity = SNF, rMKL-LPP; DR = MCCA, MultiNMF; statistical = iClusterBayes; late = PINS. Author-suggested parameters + author-suggested parameter search, selection without looking at survival/clinical; runtime includes search.
Evaluation protocol (reusable):
- Survival: logrank test between clusters; p from permutation of cluster labels (chi2 approximation inaccurate for small n / unbalanced clusters / large statistics).
- Clinical enrichment: 6 labels (gender, age at diagnosis, pathologic T, M, N, stage); chi2 independence for discrete, Kruskal-Wallis for numeric; permutation p; Bonferroni per cancer × method at 0.05. 41 label-cancer pairs available.
- Silhouette/homogeneity deliberately not used: methods normalise/select features differently, so internal indices are not comparable across methods.
Results (multi-omic):
- No method best on all criteria or all cancers; no single best integration strategy; top 2 for survival both DR methods.
- Total survival significance (Σ −log10 permutation logrank p): MCCA 17.53, MultiNMF 16.07, LRAcluster 15.72.
- # cancers with significant survival / ≥1 enriched clinical label: k-means 2/7, spectral 3/8, LRAcluster 5/8, PINS 4/6, SNF 4/7, rMKL-LPP 4/8, MCCA 5/8, MultiNMF 4/6, iClusterBayes 2/5.
- Total enriched clinical labels (of 41): rMKL-LPP 16, spectral 14, LRAcluster 13, MCCA 12, MultiNMF 10.
- Generic multi-view ML methods (MCCA, MultiNMF) competitive with omics-specific ones.
- Mean k chosen: k-means 2.6, spectral 3.3, LRAcluster 9.4, PINS 4.6, SNF 2.8, rMKL-LPP 6.7, MCCA 10.6, MultiNMF 2.2, iClusterBayes 2.2. Paper suggests more clusters may help prognosis — CAVEAT: repo code (benchmark.R) comments that MCCA + LRAcluster k was picked by MINIMAL silhouette by mistake (`which.min(sils)`) → their high k likely artefact; claim weak.
- Mean runtime/dataset (s): k-means 394, spectral 4, LRAcluster 3388, PINS 147, SNF 13, rMKL-LPP 233, MCCA 20, MultiNMF 28, iClusterBayes 4298 (multi-core). All <10 min except LRAcluster (~56 min), iClusterBayes (~72 min).
- PINS crashed on BIC in 32-bit R (memory); post-publication: fine in 64-bit R (BIC: 4 enriched labels, logrank p 0.05) → run on 64-bit R.
Single- vs multi-omic:
- Single omics sometimes beat multi-omic input: rMKL-LPP on gene expression alone = 18 enriched labels (best overall) + better survival than its multi-omic run.
- Best single omic per cancer (chosen post hoc): rMKL-LPP 21 labels, Σ survival 21.86 → multi-omics did not consistently add prognostic/clinical value. Post-hoc omic choice optimistic (unavailable in real data).
Transferable lessons: always run single-omic baselines with the same method; pick method by need, not by leaderboard ([[similarity_network_family_use_case]], [[matrix_factorization_family_use_case]]); fine-tuning may change ranking; benchmark scores clustering only (feature-level outputs untested).

**Source:** Rappoport2018-mj p.10-13 (Tables 2-4); github.com/Shamir-Lab/Multi-Omics-Cancer-Benchmark benchmark.R (fetched 2026-12-11)
