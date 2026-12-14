---
name: imputation_benchmark_design
description: Requirements for validating/benchmarking (multi-)omic imputation — observed values unchanged, recover deliberately masked values with minimal error, robust to noise/bias; vary mechanism, rate, n, overlap, noise
metadata:
  type: stat-fact
---

Minimum requirements for an imputation method/benchmark (Song2020-wr):
1. Non-missing input values unchanged after imputation.
2. Correctly predict fake missing values (observed entries deliberately removed), minimising error ratio — mask-and-impute recipe in [[diablo_missing_data_imputation]].
3. Robust to system noise and biases.
Scenario axes to vary when choosing/validating: missing mechanism (MCAR/MAR/MNAR), missing rate, sample size, sample overlap between omics, noise level. **Modifiable:** masking fraction + mechanism of fake missing values. Inference (not in paper): when left-censoring suspected, mask low values (MNAR-like) separately from random ones, since random masking alone overstates accuracy.
- Validate cross-omic imputation (e.g. GReX/TWAS expression prediction) on independent data; single-cell needs gold-standard datasets (Hou 2020 evaluated 18 scRNA imputers; pointer only).

**Source:** Song2020-wr p.4, p.9, p.12
