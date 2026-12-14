---
name: survival_multiomics_family_use_case
description: When/which multi-omics survival prediction learner — naive vs block-aware vs clinical-favoring; blockForest, CoxBoost-favoring, IPF-Lasso, priority-Lasso, GRridge, Lasso; pick by performance vs sparsity vs prior knowledge
metadata:
  type: stat-fact
---

Question: predict censored time-to-event from clinical + several omics blocks (supervised, early/intermediate integration on concatenated features). Not for latent factors or classification.
Three strategies (compare only within same strategy):
1. Naive — ignores blocks: Cox Lasso (glmnet), CoxBoost, mboost glmboost, ranger RSF. Low-dim blocks (clinical, miRNA) get lost ([[feature_scaling_and_block_size]]). Avoid as main model.
2. Block-aware, not favoring clinical: blockForest, TS IPF-Lasso, priority-Lasso (data-driven order), GRridge.
3. Clinical-favoring (clinical unpenalized offset/mandatory): CoxBoost with clinical mandatory, priority-Lasso with clinical first + unpenalized (+ blockfor always.select.block). How/when → [[clinical_omics_block_prioritization]].
Pick:
- Max prediction, pure tool, interpretability unneeded → blockForest ([[blockforest_use_case]]); slow.
- Sparse interpretable Cox model, fast, near-top performance → CoxBoost favoring clinical ([[coxboost_implementation]]).
- Sparsest model, group-level sparsity → TS IPF-Lasso ([[ipf_lasso_implementation]]).
- Real prior knowledge of block priority (cheap/established blocks first) → priority-Lasso with user order ([[priority_lasso_implementation]]); data-driven order underperformed.
- GRridge: designed for co-data, not group selection → no real sparsity; SGL: impractical at p ~100k.
- Always fit clinical-only Cox (+ KM) baseline; trying many learners without external data → optimistic best CV estimate → shortlist a few reasonable ones.
Models/assumptions → [[block_penalized_lasso_framework]], [[survival_boosting_framework]], [[blockforest_framework]]. Evidence → [[survival_multiomics_benchmark_verdict]].

**Source:** Herrmann2021-pt p.2-5, p.7-8, p.12-13
