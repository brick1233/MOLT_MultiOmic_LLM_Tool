---
name: blockforest_use_case
description: When BlockForest — supervised RF respecting block structure (clinical + omics); strong in sims, robust to confounders, but sensitive to small n and can miss single informative block
metadata:
  type: stat-fact
---

Supervised, intermediate integration via RF that uses block (group) structure when choosing split candidates; designed for clinical + one or several omics blocks; any outcome w/ RF variant (classification, regression, survival) (Hornung2019-mb p.1-2).
- Results: near top in reference sim and strong-effect (High_Main_MO) settings w/ other RF methods; robust to high confounder overlap.
- Sensitive to small n (sharp drop at n/5).
- Failure mode: RV144 (only transcriptomics informative) lagged other RF approaches — estimated block weights near uniform, transcriptomic signal not detected.
Cross-method MCC numbers → [[supervised_benchmark_verdict]].
Original evaluation (Hornung2019-mb; 20 TCGA survival sets, n 121-863, blocks clinical/miRNA/mutation/CNV/RNA; 5x repeated 5-fold CV, Harrell C):
- Multi-omics: BlockForest best mean rank 2.95, RandomBlock 3.55, RSF/IPF-LASSO 5.45, boosting 5.6, Lasso 6.45, priority-Lasso 7.05 (worst). BlockForest > RSF in 14/20 sets; Holm-adj one-sided p = 0.027 (RandomBlock 0.056).
- Clinical + single omics (RNA): gain larger — BlockForest > RSF in 17/20 sets, adj p = 0.01; 4/5 variants beat RSF → treating clinical covariates differently from omics is key.
- Gains vary strongly across datasets (>0.05 C only in 4-5/20); larger for larger n (multi-omics), for strongly predictive clinical covariates, and weaker signal; slightly smaller when one block dominates.
- Pick BlockForest over other variants (VarProb, SplitWeights, BlockVarSel, RandomBlock); exception: w/ clinical forced in and multiple omics blocks, RandomBlock variant may be preferable.
- Benefit vs plain RF expected largest when informative blocks differ greatly in size (small informative block vs huge noise block); little benefit from reweighting omics blocks of similar size.
- Only survival evaluated; other outcome types untested by authors.
Survival evidence (Herrmann 2021, 18 TCGA datasets, clinical + cnv/rna/mirna/mutation; repeated 5-fold CV: 10× for 11 datasets, 5× for 7 larger ones; Uno's C + integrated Brier): best average ibrier (Table 4: 0.174; discussion text p.12: 0.172) + cindex (0.620) of all learners; only learner beating clinical-only Cox (0.175 / 0.618) — margin tiny, paired two-sided t-tests n.s. (vs clinical-only p 0.86 cindex / 0.78 ibrier; vs CoxBoost favoring p 0.81 / 0.95). Pick when performance is main criterion, model is pure prediction tool, sparsity/interpretability unimportant (variable importance only); otherwise CoxBoost favoring clinical or clinical-only Cox competitive ([[coxboost_implementation]]). Possible slight optimism: same TCGA datasets used to select BlockForest variant in Hornung & Wright 2019. `always.select.block` not available at time of benchmark.

**Source:** Novoloaca2024-mq p.4, p.6–7; Hornung2019-mb p.1-10, p.14; Herrmann2021-pt p.6, p.8-9, p.12-13
