---
name: benchmark_sources_and_baselines
description: Cited multi-omic integration benchmark studies (Cantini 2021, Rappoport & Shamir 2018, Leng 2022, Herrmann 2021, etc.), reusable public benchmark data, neutral-benchmark design rules, and rule - always compare deep/complex models vs linear/classical baselines
metadata:
  type: stat-fact
---

Baiao2025-kl review gives no own benchmark. Points to:
- Cantini 2021: joint dimensionality reduction (9 jDR methods) in cancer. Evaluation protocol → [[jdr_factor_evaluation_protocol]]; reusable R code → [[momix_jdr_pipeline_implementation]]; simulation generator → [[intersim_multiomic_simulation]].
- Rappoport & Shamir 2018: multi-view clustering cancer benchmark (9 methods, 10 TCGA cancers; results + evaluation protocol → [[rappoport2018_clustering_benchmark_results]]).
- Brombacher 2022: deep generative joint embeddings, single-cell.
- Lee 2023, Xiao 2024, Hu 2024: single-cell RNA+ATAC integration/prediction.
- Cai 2022: ML in cancer multi-omics.
- Supervised bulk benchmark: Novoloaca2024-mq ([[supervised_benchmark_verdict]]).
- Leng 2022: 16 DL fusion methods (classification + embedding clustering) on simulated, single-cell and TCGA data → [[dl_fusion_benchmark_leng2022]]. Compares DL only with DL → no evidence DL beats classical methods. Metrics → [[embedding_clustering_evaluation_metrics]].
- Herrmann 2021: survival multi-omics benchmark (13 learners = 11 omics learners + clinical-only Cox + KM, 18 TCGA datasets, R mlr); evaluation design → [[survival_prediction_evaluation]].
Cross-category runtime comparison not possible precisely.
Reusable public data: Rappoport & Shamir 10-cancer TCGA benchmark (expression, methylation, miRNA + survival/clinical) at http://acgt.cs.tau.ac.il/multi_omic_benchmark/download.html. Also used by Leng 2022 (clustering) and Cantini 2021.
Benchmark design rules (Herrmann 2021, after Boulesteix 2013/2017): neutral comparison (disclose authors' involvement in methods; ask package maintainers to review configs); datasets ≈ patients in a trial → many datasets, inclusion criteria fixed before seeing results; with 3–10 datasets method rankings unstable.
Rule: deep models unstable at small n ([[deep_vs_classical_tradeoffs]]) → evaluate stability across seeds/resamples and compare vs linear/classical baselines on same splits. Example of deep model evaluated only vs other deep models: [[mogat_benchmark_results]]. Foundation-model evidence: [[foundation_models_multiomics]].

**Source:** Baiao2025-kl p.11-12; Leng2022-ql p.11, p.29; Rappoport2018-mj p.10-12; Herrmann2021-pt p.3-4, p.12; Cantini2021-zy p.1-2, p.8
