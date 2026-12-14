---
name: multiview_association_rv_metric
description: Scoring cross-view association of a supervised integration model — mean pairwise RV coefficient of test-set projections; use alongside error rate to tell joint methods from stacked classifiers; FactoMineR::coeffRV call
metadata:
  type: stat-fact
---

Use: supervised multi-omic models (SIDA, DIABLO, JACA, stacked sparse LDA) need 2 scores. Error rate alone favours stacking, which ignores between-view correlation ([[sida_use_case]]).
- RV(X, Y) = tr(Sigma_XY Sigma_YX) / sqrt(tr(Sigma_XX^2) tr(Sigma_YY^2)), on centered matrices. Multivariate generalization of squared Pearson r, range [0,1].
- Estimated correlation = 2/(D(D-1)) * sum over view pairs d<j of RV(X_d^test Gamma_d, X_j^test Gamma_j), using the projections (discriminant scores) of the TEST data.
- Report it next to test error and selection metrics (TPR/FPR/F1 in simulation). Real data (Safo2022-pf Table 3, 20 resamples; real-data RV computed on training data, p.13, vs test-data formula p.12): stacked sparse LDA had the lowest error (19.15%) but the poorest cross-view correlation; SIDANet had 21.83% error with clearly higher correlation (exact Table 3 correlation values ambiguous in PDF text extraction; check the table image).
- R (FactoMineR 2.18, verified 2026-12-11): `FactoMineR::coeffRV(X, Y)$rv` — centres internally (matches formula above); also returns `rvstd`, `p.value` (permutation-moment test). Mean pairwise score: `proj <- Map(function(X, G) X %*% G, X_test, Gamma); pr <- combn(length(proj), 2); mean(apply(pr, 2, function(ij) FactoMineR::coeffRV(proj[[ij[1]]], proj[[ij[2]]])$rv))`. SIDA software output name for this score (`sidacorrelation`) unverified (SIDA not installed).

**Source:** Safo2022-pf p.12, p.14, p.20 Table 3; pkg FactoMineR 2.18 coeffRV (installed, verified 2026-12-11)
