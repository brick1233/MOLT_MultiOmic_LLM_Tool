---
name: clinical_omics_block_prioritization
description: Clinical + omics prediction — few dense clinical vars underused by high-dim learners; block-aware methods, forcing clinical vars in (try, not default), clinical + one omics often enough
metadata:
  type: stat-fact
---

- Clinical covariates: few (mean 4.5 vars vs 780–57888 per omics block in Hornung's 20 TCGA sets) but often highly prognostic → prioritize over / use alongside omics.
- Methods not distinguishing clinical from omics underuse them: RSF and SplitWeights select clinical vars very infrequently; small blocks underrepresented in mtry draw. Lasso/boosting on concatenated data: Herrmann naive Lasso/CoxBoost/glmboost selected 0 clinical vars, ≤1 miRNA ([[feature_scaling_and_block_size]]); naive learners < structured ([[survival_multiomics_benchmark_verdict]]).
- Options: block-aware RF ([[blockforest_use_case]]); TS IPF-Lasso (block penalty factors ~ inverse block importance → [[ipf_lasso_implementation]]); priority-Lasso (user block priority order, e.g. assay cost; low-priority blocks often dropped → cheap, applicable rules → [[priority_lasso_implementation]]); sparse group lasso (ignores differing block informativeness); TANDEM (down-prioritizes gene expression).
- How to favor clinical (unpenalized offset / mandatory candidates) — calls in implementation atoms (ipflasso, prioritylasso, CoxBoost, blockForest not installed locally; signatures checked from CRAN source/refman 2026-12-11): priority-Lasso clinical block first + `block1.penalization = FALSE`; CoxBoost `unpen.index = <clinical cols>` ([[coxboost_implementation]]); glmnet `penalty.factor = 0` for clinical columns (glmnet 5.2 installed); `blockfor(..., always.select.block = <clinical block index>)` ([[blockforest_implementation]]).
- Evidence: forcing all clinical vars into every split's candidate set improved most RF variants (Hornung); favoring lifted CoxBoost from among worst to among best, priority-Lasso by C only (Herrmann; numbers → [[survival_multiomics_benchmark_verdict]]).
- **Modifiable:** favoring is not a default. Gain depends on clinical informativeness; weak clinical covariates → can hurt (both papers). Try it, compare via nested CV ([[nested_cv_supervised_integration]]), always report clinical-only baseline.
- Less gain expected from prioritizing between omics blocks of similar size (Hornung).
- Hornung benchmark ranks: IPF-LASSO highly variable (sometimes best, mostly mediocre); priority-Lasso (data-driven order) worst in multi-omics setting.
- Clinical + single omics (RNA) often matched/beat all-blocks models: overlapping info between strong blocks (mutation vs RNA: strongly negative correlation of RandomBlock block weights) + weak extra blocks. Practical: fewer assays to build/apply rule, fewer block tuning params. Check added value per block; more blocks ≠ better.
- Added predictive value of omics over clinical: Boulesteix & Sauerbrei 2011, De Bin 2014 (cited, not read).

**Source:** Hornung2019-mb p.2, p.4-9, p.14-15; Herrmann2021-pt p.5, p.12-13 (Table 4); pkg docs glmnet 5.2 (verified 2026-12-11)
