---
name: probabilistic_family_use_case
description: When/why probabilistic latent-variable family (MOFA, iCluster, iClusterPlus, iClusterBayes, LRAcluster, moCluster) — latent factors/subtypes with uncertainty, missing data, mixed data types; MOFA for factors vs iCluster family for cluster labels; cost/assumption caveats
metadata:
  type: stat-fact
---

Question answered: which latent factors (or latent subtypes) generate the omics data, with uncertainty explicitly modelled (Baiao p.11). Probabilistic MF motive (missing data, uncertainty, flexible regularisation) → [[icluster_framework]]. Strengths/limits table → [[method_family_strengths_limitations]].
- Pick family over plain MF ([[matrix_factorization_family_use_case]]) when: missing values, mixed data distributions, or uncertainty in latent factors matter.
- Member by goal:
  - Continuous latent factors, shared vs omic-specific, variance per omic, missing values/samples handled natively, multiple likelihoods → MOFA/MOFA+ (default; [[mofa_use_case]]).
  - Discrete subtype labels as primary output → iCluster family ([[icluster_framework]]): continuous ~Gaussian data → iCluster; binary/count/categorical omics → iClusterPlus (computationally intensive); need stability/speed → iClusterBayes; continuous + categorical, efficient estimation → LRAcluster; stable/efficient alternative to EM → moCluster.
- Avoid / caution when: compute budget tight or little capacity for tuning — family is computationally intensive, needs careful tuning, strong model assumptions (Baiao Table 1); data violate assumed likelihood (iCluster = Gaussian errors + latent → [[preprocessing_requirements_by_family]]); known outcome to discriminate → supervised ([[diablo_use_case]]).
- Small n: factor/cluster stability must be checked (repeat fits, resampling) → [[integration_robustness_sample_size]].
- MOFA vs GFA vs iCluster (Argelaguet2018-to simulations + CLL): GFA and iCluster inferred redundant factors and recovered shared-vs-specific activity patterns less accurately. iCluster uses the same regularisation for all factors within a view, handles no missing values, and must be refit over a penalty × dimension grid. GFA is Gaussian-only and Gibbs-sampled. MOFA was also more consistent across runs. CLL runtime: MOFA 25 min vs GFA 34 h vs iCluster 5–6 days.

**Source:** Baiao2025-kl p.3–4, p.11 (Table 1); member-by-goal mapping = synthesis of linked framework/use-case atoms; Argelaguet2018-to p.2-3, p.9-10
