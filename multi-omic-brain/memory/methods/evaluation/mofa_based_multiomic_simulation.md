---
name: mofa_based_multiomic_simulation
description: Simulating multi-omic benchmark data with MOFA2 make_example_data-style generator - spike-and-slab weights, shared/confounding factors, SNR, scenario grid (n/p, imbalance, signal location, noise); MOFA2 function hardcodes differ from paper → copy + edit
metadata:
  type: stat-fact
---

Generator: MOFA linear latent variable model, Gaussian likelihood, X_q = Z W_q^T + noise; code derived from MOFA2 R `make_example_data`.
- Weights = Gaussian x Bernoulli (spike-and-slab); non-null weights Gaussian precision alpha = 0.1; sparsity theta = 0.1 (fraction of features with non-null weight per factor per view); 50% of signal features shared with >= 1 other factor; rest pure noise.
- Factors from 2-component Gaussian mixture centred 0, pi = 0.5, precisions tau = (0.1, 1) → orthogonal effects, equal magnitude.
- 3 factors: Main_MO (outcome, multi-omic), Conf_SO (single-omic confounder), Conf_MO (multi-omic confounder) → tests robustness to residual uncorrected confounding.
- Reference: Q = 3 views, N = 80 (40/40), p = (1000, 240, 60); SNR and sparsity estimated by MOFA on real datasets. p mirrors common practice of integrating only most-variable features.
- 15 scenarios = reference + 14 variants changing 1-2 parameters: n/5 (16), n x5 (400), p x5 (5000/1200/300), p/5 (200/48/12), case:control 1:7, High_Main_MO or High_Conf (tau = (0.01, 1)), confounder overlap 0.95, main effect only in 1-2 largest/smallest views, signal fraction 0.3, pure noise (0 signal). 40 reps each.
R deployment (MOFA2 1.20.2, verified 2026-12-11):
- Signature: `MOFA2::make_example_data(n_views = 3, n_features = 100, n_samples = 50, n_groups = 1, n_factors = 5, likelihood = "gaussian", lscales = 1, sample_cov = NULL, as.data.frame = FALSE)`.
- Hardcoded internals ≠ paper: weight sparsity theta_w = 0.5 (paper 0.1), weight precision alpha_w sampled from {1, 1000} per factor×view (paper 0.1), factor sparsity theta_z = 0.5, noise precision tau = 10; one `n_features` for all views (paper unequal p); no outcome/class labels, no shared-feature overlap control.
- → Copy the function body into the analysis script and edit theta/alpha/tau, per-view p, overlap; derive class labels from Main_MO (paper does not state how labels are built from the mixture; inference: mixture-component membership, 1:7 via unequal pi). Paper code: github.com/bioaster/benchmark-integrativemethods (not checked).
- **Modifiable:** N, p per view, theta, alpha, tau of factor mixture, overlap fraction, case:control ratio, which views carry Main_MO, reps.
Caveats: linear Gaussian latent factors may favour latent-variable methods (DIABLO, SIDA); simulations failed to reproduce real-data benefit of integration. Distribution-free alternative: [[intersim_multiomic_simulation]]. MOFA model itself: [[mofa_framework]].

**Source:** Novoloaca2024-mq p.4-5, p.7-8; pkg MOFA2 1.20.2 make_example_data formals + body (installed, verified 2026-12-11)
