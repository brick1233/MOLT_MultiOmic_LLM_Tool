---
name: limma_framework
description: limma model — per-feature linear model E(y_g)=Xβ_g, var=σ²_g/w_gj, EB moderated variances (trend, robust), quantitative weights, consensus-correlation blocking, moderated t/F/B, TREAT, no permutation and why
metadata:
  type: stat-fact
---

- Input: matrix features (rows) × samples (cols), log-scale values. Per feature g: E(y_g) = X β_g; var(y_gj) = σ²_g / w_gj (w = observation/sample/feature weights) (p.3 Fig.1).
- Whole-experiment fit: one design for all samples, comparisons via contrasts → shares residual df across groups, models correlations; not piecemeal pairwise subsets (p.2).
- Empirical Bayes (Smyth 2004): gene-wise s²_g shrunk toward global prior → posterior s²*_g; raises effective df; exact small-sample inference with moderated t (p.3). Cuts false positives from tiny-variance features, raises power for larger-variance ones (p.8).
- Prior variance can follow a mean-variance trend (low-intensity/abundance less reliable) (p.3). Robust EB: feature-specific shrinkage, hypervariable/outlier features squeezed less so they do not appear falsely significant (p.3, p.8).
- Weights: at normalization, model fit, gene set tests; per feature, sample, or observation; preset (external QC) or estimated; model-based alternative to ad hoc dropping of samples/observations; raise power (p.3). Probe × array weights combine by multiplication (p.8).
- Heteroscedasticity: mean-variance trend → EB prior or observation weights (voom); group-specific variances (e.g. tumours more variable than normal) via weights by group/covariates; replaces low-intensity filtering or Welch t (p.4).
- Blocking: `duplicateCorrelation` = random-effect-like, but ONE consensus intra-block correlation shared by all features; carried into all tests (p.8).
- Outputs per coefficient/contrast: moderated t + P, B = Bayesian log-odds of DE; moderated F across contrasts per feature (p.8).
- TREAT: tests |log2FC| > threshold instead of ≠ 0 → biologically + statistically meaningful ranking (p.8).
- Multiplicity: FWER or BH FDR across features; also error control across features AND contrasts jointly (decideTests) (p.8).
- propTrueNull: proportion of non-DE features (default local-FDR averaging; also histogram, convex decreasing density, mean-P) → how much DE remains undetected (p.9).
- RNA-seq: voom converts counts to logCPM + precision weights from empirical mean-variance trend; performance comparable to best negative-binomial tools, faster/more reliable on large data (p.3).
- No permutation, deliberately: two-group-only permutation → low power at small n; permuting all samples in multifactor design tests uninteresting composite null; assumes iid under null; cannot respect blocking or quality weights. Parametric variance modelling judged better in small complex designs (p.5).
- Pre-processing principle: preserve information, avoid missing values/inflated variances; offset intensities from zero before log (p.4).
- Limits (inference): univariate, linear, Gaussian-on-log-scale; no cross-feature joint model; FDR depends on representative feature set for EB priors → [[limma_fit_full_panel_never_sig_subset]].

**Source:** Ritchie2015-qv p.2-5, p.8-9
