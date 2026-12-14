---
name: elastic_net_framework
description: Elastic net as per-block learner — L1 sparsity + L2 grouping objective, alpha/lambda roles, why lasso alone drops correlated biomarkers, interpretation via correlated feature communities, independence assumption
metadata:
  type: stat-fact
---

- Objective: min ||Y - Xb||^2 + lambda[(1 - alpha)||b||_2^2 + alpha||b||_1] (Zou & Hastie 2005). lambda = sparsity (subset selection); alpha = smoothing of selection among correlated features. (Paper's notation; glmnet parametrizes L2 term as (1-alpha)/2.)
- Lasso alone (alpha = 1) picks one representative per community of highly correlated features, discards the rest even if biologically relevant → L2 term added for inter-correlated omics.
- Tuning = balance sparsity vs accuracy, confounded by block size + modularity → tune per block inside CV ([[stacked_elastic_net_implementation]]).
- Assumes independent observations → repeated samples per subject violate it; handle via subject-grouped (leave-one-subject-out) CV.
- Interpretation caveat: selected feature may proxy for correlated neighbour. Ghaemi example: model linked CSH-1 to T-cell STAT5; in vitro CSH-1 did not activate STAT5, but co-correlated IL-2 (same plasma community) did → inspect community of features correlated with each selected feature before mechanistic claims.
- Empirical comparison vs RF / GP / SVR / XGBoost (Ghaemi, n = 17 subjects) → [[supervised_benchmark_verdict]].
- Limit: p >> n raises false-positive risk; suggested aids: feature reduction, clustering with prototypes (Bien & Tibshirani 2011).

**Source:** Ghaemi2019-nb p.3, p.4, p.6-7
