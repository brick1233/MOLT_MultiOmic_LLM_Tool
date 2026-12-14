---
name: mofa_use_case
description: When/why MOFA — unsupervised label-free discovery of latent factors shared across or specific to omics layers; tolerates missing values; exploratory at small n; pick over DIABLO when missingness high
metadata:
  type: stat-fact
---

Question answered: which coordinated variation patterns exist across layers (e.g. transcriptome/proteome/metabolome), and which layers drive each pattern — without labels ("what are main axes of variation, which layers share them?").
- Outcome: per-sample factor scores + per-feature weights per view + R² per factor per view → shared vs layer-specific factors; top-weight features → pathway enrichment ([[factor_component_pathway_enrichment]]).
- Unsupervised; contrast DIABLO = supervised discrimination of known groups ([[diablo_use_case]]). Parallel MOFA + DIABLO workflow → [[unsupervised_then_supervised_workflow]].
- Pick over DIABLO when missingness high: MOFA handles missing values natively; thresholds → [[missing_data_method_choice]].
- Small n: usable for exploration, but factor stability/reproducibility must be checked (see [[mofa_framework]]).
- Clinical covariates as extra view (numeric only) → [[multimodal_beyond_omics_integration]].
- Bulk + single-cell with sample-group structure → MOFA+ (Baiao2025-kl).
- Typical yield: few active factors together explain 30%–50% of total variance across layers (Anagho-Mattanovich2026-ju; protocol data, not general rule).
- Correlational only ([[multiomics_integration_limitations]]). For mechanistic paths, hybrid MOFA weights → COSMOS exists ([[cosmos_use_case]]).
Primary-paper use cases (Argelaguet2018-to):
- Continuous gradients, not only clusters: factors recovered a continuous differentiation trajectory that SNF/iCluster (discrete clusters) could not → pick MOFA when heterogeneity may be a continuum; clusters can still be cut afterwards (k-means on factors).
- Partially overlapping samples: designed for cohorts where some samples lack whole assays (CLL: ~40% of 200).
- Outlier/mislabel QC: continuous factor vs clinical binary marker → flags borderline cases, mislabels, sample swaps (CLL: 176/200 agreed, 12 discordant, 12 unlabeled samples classified).
- Imputation of missing values and whole missing assays.
- Factors as low-dim predictors of clinical outcome (Cox) → [[latent_factor_survival_prediction]].
- View redundancy probe: refit leaving out one view; factors shared by several views are still found, view-specific ones are lost.
- Downstream recipe → [[mofa_downstream_analysis]].
- Multi-group question (MOFA+): which sources of variation are shared across sample groups (conditions, batches, sites, cohorts) and which are exclusive to one → [[mofa_multigroup]]. Not for testing mean differences between groups (that is differential analysis).
- Views need not be distinct assays: data-driven views (e.g. one assay split by feature context or annotation class) let you test hypotheses about which feature subsets share variation (Argelaguet2020-gn).
- Factors double as a low-dim input for clustering / UMAP / t-SNE (in sc data they separated subpopulations better than PCA) (Argelaguet2020-gn).
- Benchmark evidence (Cantini 2021, 9 jDR methods, matched samples only): MOFA was among the top 3 non-clustering methods for simulated clustering (top-3 JI 6/6 scenarios) and top-3 for factor-clinical annotation association in 5/10 TCGA cancers. Middling on single-cell (C-index 0.12) → [[jdr_benchmark_verdict]].

**Source:** Anagho-Mattanovich2026-ju p.3, p.6–9, p.11; Baiao2025-kl p.4; Argelaguet2018-to p.2-8, p.10; Argelaguet2020-gn p.6, p.13-14; Cantini2021-zy p.5, p.7-8
