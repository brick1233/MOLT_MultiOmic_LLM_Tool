---
name: survival_multiomics_benchmark_verdict
description: Herrmann 2021 neutral benchmark — 11 survival learners (Lasso variants, CoxBoost/glmboost, ranger/blockForest) + clinical Cox + KM on 18 TCGA multi-omics datasets; ibrier/Uno C, sparsity, runtime, failure rates
metadata:
  type: stat-fact
---

Design: 18 TCGA cancers, blocks clinical (5–11 vars), cnv (~58k), mirna (593–1002), mutation (2k–21k), rna (~20–32k); n 35–735 per Table 2 (abstract says 35–1000; inconsistent in paper), events 14–152 (event ratio 0.09–0.50); OS outcome. Learners → [[survival_multiomics_family_use_case]]; evaluation protocol → [[survival_prediction_evaluation]].
Mean over datasets (ibrier ↓ / Uno C ↑ / mean #selected features / min per CV fit / % failed fits):
- blockForest 0.174 / 0.620 / – / 80 / 0
- CoxBoost favoring clinical 0.174 / 0.618 / 13 / 13 / 0
- Clinical-only Cox 0.175 / 0.618 / – / 0 / 0
- CoxBoost (naive) 0.175 / 0.552 / 10 / 14 / 28.6
- IPF-Lasso 0.176 / 0.578 / 7 / 33 / 9.7
- ranger 0.179 / 0.562 / – / 10 / 0
- priority-Lasso 0.180 / 0.591 / 26 / 32 / 1.2
- Kaplan–Meier 0.180 / 0.500
- priority-Lasso favoring 0.181 / 0.607 / 30 / 39 / 1.9
- GRridge 0.181 / 0.587 / 984 / 28 / 1.4
- glmboost 0.188 / 0.542 / 22 / 12 / 19.7
- Lasso 0.198 / 0.546 / 16 / 8 / 31.2
- SGL: dropped — days per fit on large data, R crash on Windows; on 4 small datasets C 0.58, ibrier 0.24, ~4083 features, not sparse.
Findings:
- Clinical-only Cox very competitive; only blockForest beat it, not significantly (paired t p 0.81/0.86 C, 0.95/0.78 ibrier vs CoxBoost-fav / clinical). Omics added value only in some datasets (e.g. LAML, COAD); 6/18 datasets no omics learner beat Cox.
- Structured (block-aware/clinical-favoring) > naive: per dataset structured mean C better in 17/18; one-sided t p 0.0002 (C), 0.127 (ibrier).
- Favoring clinical helps (strongly for CoxBoost; priority-Lasso by C, not ibrier).
- Rankings flip by metric (CoxBoost poor by C, 3rd by ibrier); between-dataset variability dominates → no single universal winner.
- Sparsity: IPF-Lasso sparsest (7, mostly clinical; group-sparse, no cnv/rna); grridge ≈ maxsel cap → no real selection; priority-Lasso + GRridge select from all blocks.
- Stability: plain Lasso, CoxBoost, glmboost fail often on low-event datasets (COAD 17, KIRP 20 events); IPF-/priority-Lasso survive those folds but with fits up to 50 h.
- Limits: CV only (no external validation), TCGA only, no methylation, no deep learning, PH-based except RF; blockForest variant previously selected on same data (slight optimism).
Transfer to ~100s-sample cohorts: expect small/no gain of omics over good clinical model; always benchmark vs clinical-only.

**Source:** Herrmann2021-pt p.1, p.5-13 (Tables 2-6)
