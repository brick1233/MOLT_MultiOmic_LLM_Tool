---
name: random_forest_use_case
description: RF non-integrative baselines (RF_Concat early integration, RF_Max_Single_View) — always include; match/beat integrative methods when effect strong in all views; poor imbalance handling
metadata:
  type: stat-fact
---

Always include non-integrative baselines to quantify added value of integration:
- RF_Concat = early integration: concatenate blocks sample-wise, one RF.
- RF_Max_Single_View = RF per block, keep best-performing block (post-hoc max → optimistic, [[nested_cv_supervised_integration]]).
Results:
- Sims: as good as best integrative methods on average; outperformed them when main multi-omic effect strong (High_Main_MO). TCGA: slight edge RF_Concat.
- RF_Max_Single_View robust at n/5.
- Both improved MCC at 1:7 imbalance in sims, but authors note poor handling of imbalanced designs (majority-class prediction).
- Real data w/ signal concentrated in some blocks (RV144, COVID19): integrative methods ≥ RF baselines.
- Pick RF when per-block ANOVA shows strong effect in all views (workflow → [[supervised_integration_method_selection_guideline]]).
Cross-method MCC numbers → [[supervised_benchmark_verdict]].

**Source:** Novoloaca2024-mq p.4, p.6–8
