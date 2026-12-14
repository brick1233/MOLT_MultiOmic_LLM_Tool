---
name: integration_robustness_sample_size
description: Sample size + robustness for multi-omic integration (MOFA/DIABLO) - no universal minimum n; small n overfits; check via repeated CV and factor/feature stability; power/simulation for planning
metadata:
  type: stat-fact
---

- No universal minimal n. Depends on effect size, biological heterogeneity, technical variation, number of layers, feature dimensionality, missingness, number of groups.
- MOFA: OK for exploration at relatively small n, but evaluate stability and reproducibility of factors.
- DIABLO: needs more samples per group than MOFA (replicate minimum → [[diablo_implementation]]).
- Small n → factors/components overfit, fail to generalize to independent data.
- Robustness checks: repeated cross-validation; stability of factors (MOFA) or selected features (DIABLO) across resamples.
- Design phase: simulation- or power-based approaches to set n (simulation design example: [[mofa_based_multiomic_simulation]]).
- Small groups: CV folds must not exceed per-class n (protocol used folds = 3, call → [[diablo_implementation]]). Note: built-in tune/perf CV on full data is not an unbiased performance estimate → [[nested_cv_supervised_integration]].
- Deep models at small n: no small-n evidence for GNN classifiers ([[mogat_use_case]]); unstable training ([[benchmark_sources_and_baselines]]).
- MOFA robustness checks used in the original paper: refit from multiple random initialisations (compare factors across runs) and on subsamples of the data; refit leaving out each view to see which factors depend on one data type. Calls → [[mofa_implementation]].

**Source:** Anagho-Mattanovich2026-ju p.8–10; Argelaguet2018-to p.2-3, p.9
