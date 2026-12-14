---
name: omic_risk_score_added_value
description: Testing whether integration-selected omic features add predictive value over established clinical risk factors — weighted omic risk scores in a logistic model vs a clinical-only baseline, AUC compared on held-out data
metadata:
  type: stat-fact
---

Use: after a supervised integration method selects features, check whether they improve on known risk factors and do more than replicate them.
1. Train split: fit logistic regression of outcome on each selected feature → per-feature log-OR (effect size).
2. Test split: omic risk score per view = sum of selected features weighted by the train log-ORs (e.g. GRS for genes, MRS for metabolites).
3. Compare nested models on test AUC: M1 clinical baseline (e.g. age + sex), M2 = M1 + GRS, M3 = M1 + MRS, M4 = M1 + GRS + MRS.
4. Repeat over resplits (paper: 20) and report min/mean/median/max AUC.
- **Modifiable:** baseline covariates, which views get a score, how features are weighted (univariate log-OR used here).
- Caveat: per-feature univariate weights ignore correlation among the selected features. Features must be selected on the training split only, or the test is leaky.
- Example (Safo2022-pf Table 4): M1 (age + gender) mean AUC 0.79; adding SIDA/SIDANet/JACA risk scores raised mean AUC up to about 0.96 (per-cell assignment ambiguous in PDF text extraction).

**Source:** Safo2022-pf p.14, p.21 Table 4
