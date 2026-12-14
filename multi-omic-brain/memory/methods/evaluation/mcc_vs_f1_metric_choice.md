---
name: mcc_vs_f1_metric_choice
description: Prefer Matthews Correlation Coefficient over accuracy/F1 for binary classification, especially under class imbalance; formulas; inspect confusion matrix
metadata:
  type: stat-fact
---

MCC = (TP*TN - FP*FN) / sqrt((TP+FP)(TP+FN)(TN+FP)(TN+FN)); range -1..1; ±1 perfect (mis)classification, 0 random.
F1 = 2TP / (2TP + FP + FN).
Prefer MCC (Chicco & Jurman 2020): robust under class imbalance, invariant to class swapping. Report F1 as secondary.
Imbalance check: at 1:7 case:control most methods (all but netDx) almost systematically predicted majority class → low discriminatory power; inspect confusion matrix, not just a score.
Multiclass with tiny minority classes: macro-F1 becomes unstable (e.g. TCGA-BRCA Normal-like n=34 of 920 → macro-F1 SD up to 0.088; [[mogat_preprocessing]]).

**Source:** Novoloaca2024-mq p.5-6; Tanvir2024-oq p.9
