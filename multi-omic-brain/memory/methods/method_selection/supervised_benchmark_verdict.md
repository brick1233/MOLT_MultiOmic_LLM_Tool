---
name: supervised_benchmark_verdict
description: Novoloaca 2024 benchmark — 6 supervised integrative classifiers vs RF, median MCC on simulations + TCGA/RV144/COVID19; plus verdicts of earlier supervised benchmarks (Cai, Cantini, Herrmann, SurvBoard, Leng, Ghaemi)
metadata:
  type: stat-fact
---

Novoloaca2024-mq design: DIABLO, SIDA, PIMKL, netDx, Stacked Generalization, BlockForest + non-integrative RF_Concat, RF_Max_Single_View; binary classification; metric MCC. Scenarios → [[mofa_based_multiomic_simulation]]; CV design → [[nested_cv_supervised_integration]]. Real data: TCGA, RV144, COVID19.
Reference simulation median MCC: DIABLO 0.52 (best); BlockForest 0.51; RF-based range 0.46 (Stacked Gen.)-0.51; SIDA 0.44; netDx and PIMKL 0.33.
- DIABLO best in 6/15 scenarios; stood out at p x5 and when signal only in smallest view(s).
- High_Main_MO (main effect larger SNR than confounders): four RF-based methods median MCC = 0.8, 0.1-0.2 above other four.
- Noise-only: median MCC -0.08 (SIDA) to 0.13 (RF_Max_Single_View; inflation → [[nested_cv_supervised_integration]]).
- n/5: sharp drop for all except netDx and RF_Max_Single_View; BlockForest, Stacked Gen., SIDA ~0.2 median MCC drop. n x5: dispersion shrinks, PIMKL/netDx reach ~0.40; methods converge to common MCC when n large.
- Number of features: limited effect except PIMKL (no feature selection).
Real data:
- TCGA breast (ductal vs lobular): all except netDx MCC >= 0.75, slight edge RF_Concat; high-SNR oncology behaves like High_Main_MO.
- RV144 (only transcriptomics discriminant) and COVID19 (all but metabolomics discriminant): SIDA highest median MCC; PIMKL, netDx 2nd/3rd in COVID19; BlockForest lagged other RF in RV144 (mechanism → [[blockforest_use_case]]).
- Real data: integrative >= non-integrative; integration benefit clearer on real than simulated → simulations don't fully recapitulate multi-omic signal.
Decision rule derived → [[supervised_integration_method_selection_guideline]].

Other benchmarks (mostly survival/drug response/regression, not classification; Cai, SurvBoard cited by Novoloaca2024-mq, rest read directly):
- Cai 2022: drug response best predicted by early integration (concatenation) or moCluster, each + RF.
- Cantini 2021: unsupervised jDR, not a supervised classifier benchmark → [[jdr_benchmark_verdict]].
- Herrmann 2021 (survival, 18 TCGA datasets): clinical-only Cox hard to beat (only blockForest above it, not significantly); block-aware > naive → full verdict + numbers [[survival_multiomics_benchmark_verdict]].
- Wissel 2022 (SurvBoard, bioRxiv): confirmed on TCGA, opposite on ICGC and TARGET (multi-omics improved over clinical-only); penalized Cox and random survival forest better calibrated than neural nets.
- Leng 2022 (Leng2022-ql): 16 DL fusion methods; moGAT ranks first by unified score but is not best on every TCGA dataset; DL-only comparison, no classical baseline → [[dl_fusion_benchmark_leng2022]].
- Unsupervised methods extensively reviewed; supervised classification had no gold standard as of 2024.
- Ghaemi2019-nb (regression, gestational age, 7 blocks, 17 subjects / 51 samples; same two-layer leave-one-subject-out CV for all): Elastic Net best on most blocks, SVR second (text p.4/6; stack ranking only in Fig 5, not verified); XGBoost best on microbiome block. Comparators RF, Gaussian process, SVR, XGBoost at package defaults (randomForest, kernlab, xgboost); GP/SVR tuned over all kernlab kernels + initial noise variance 0.001–10000. Metric = Spearman correlation P-value predicted vs true (no error-scale metric). Tiny n → weak evidence. Model detail → [[elastic_net_framework]].

**Source:** Novoloaca2024-mq p.1-2, p.6-8; Leng2022-ql p.11-12 (Table 5), p.16-17 (Fig. 9), p.22; Ghaemi2019-nb p.4, p.6; Herrmann2021-pt p.1, p.8-9, p.12-13 (correction of secondhand Novoloaca2024-mq summary); Cantini2021-zy p.6-8
