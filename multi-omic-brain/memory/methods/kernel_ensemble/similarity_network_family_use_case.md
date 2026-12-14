---
name: similarity_network_family_use_case
description: When/why patient-similarity-network family (SNF, NEMO, netDx) — sample graphs fused across omics for subtyping/patient similarity; NEMO for partially observed samples, netDx for supervised pathway-level classification; metric/tuning sensitivity; not the same as prior-knowledge networks
metadata:
  type: stat-fact
---

Question answered: which patients cluster together when per-omic similarity networks are fused → subtypes, patient similarity, regulatory mechanisms (Baiao Table 1). Nonlinear, sample space, cost scales with n not p ([[mkl_framework]]). Strengths/limits table → [[method_family_strengths_limitations]].
- Pick family when: goal = subtyping / patient similarity; nonlinear sample relations; want method typically robust to missing data (Baiao Table 1).
- Member by goal:
  - Matched samples, unsupervised subtypes → SNF ([[snf_framework]]).
  - Samples missing whole omics, no imputation wanted → NEMO ([[nemo_framework]]; [[missing_data_method_choice]]).
  - Supervised outcome classification, pathway-level interpretation, small n / imbalance robustness → netDx ([[netdx_use_case]]).
  - Deep patient-graph classifiers (MOGONET, MOGAT) → separate trade-offs ([[deep_vs_classical_tradeoffs]]).
- Avoid / caution when:
  - Similarity metric can't be justified or hyperparameters (SNF K, sigma, t) can't be tuned — results sensitive ([[snf_framework]]).
  - Blocks differ in scale or type: SNF Euclidean distance scale-sensitive, doesn't distinguish data types ([[preprocessing_requirements_by_family]]).
  - Need feature-level loadings/biomarkers (output = sample graph/clusters; inference from model structure).
  - Supervised with sparse signal: netDx tied lowest reference-sim MCC ([[supervised_benchmark_verdict]]).
- Not to confuse: these graphs connect patients; biological prior-knowledge networks (PPI, signed PKN) connect molecules → [[biological_network_priors_in_integration]], [[prior_knowledge_network_integration_vs_statistical]].
- Extra pros (Rappoport): only a per-omic similarity measure needed → categorical/ordinal omics easy; integration on n×n matrices → usually faster than feature-level methods when p ≫ n. Con: hard to relate clusters back to original features (dimension-reduction methods better when cluster–feature association needed). SNF fused network reusable beyond clustering (e.g. Cox model constrained so network-similar patients get similar prognosis).
- Relatives (not in R memory yet): multi-view spectral clustering generalizations (shared vs per-omic eigenvectors; salient-point variant for very large n) and random-walk consensus methods.
- Rappoport TCGA clustering benchmark (10 cancers): no method consistently best; labels/survival/runtime/k per method → [[rappoport2018_clustering_benchmark_results]].

**Source:** Baiao2025-kl p.3–5 (Table 1); Novoloaca2024-mq p.4, p.6–8 (via linked atoms); member-by-goal mapping = synthesis of linked atoms; Rappoport2018-mj p.5-6, p.11-14
