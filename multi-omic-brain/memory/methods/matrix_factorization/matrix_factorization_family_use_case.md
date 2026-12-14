---
name: matrix_factorization_family_use_case
description: When/why matrix factorisation family (JIVE, jNMF, intNMF, LIGER/iNMF, UINMF) — unsupervised linear joint dim. reduction, shared vs omic-specific factors; which member per goal; avoid when missingness, uncertainty or nonlinearity matter
metadata:
  type: stat-fact
---

Question answered: which few factors summarise variation across omics, which are shared vs omic-specific → subtypes, shared molecular patterns, biomarkers. Unsupervised, linear. Family strengths/limits table → [[method_family_strengths_limitations]].
- Pick family when: exploratory joint dim. reduction, or foundation step feeding a later pipeline (interpretable + computationally efficient, Baiao p.11); matched samples ([[vertical_horizontal_diagonal_mosaic_integration]]); linear structure acceptable; no need for per-factor uncertainty.
- Member by goal:
  - Explicit split joint vs individual (block-specific) variation → JIVE ([[jive_framework]]).
  - Parts-based multi-omic modules (features co-loading on one factor), non-negative data → jNMF ([[jnmf_framework]]).
  - Hard cluster labels directly from factors → intNMF ([[intnmf_framework]]).
  - Single-cell, several datasets with shared features → LIGER/iNMF; features present in only some datasets (mosaic) → UINMF ([[liger_framework]]).
- Avoid / switch when:
  - Missing values or whole missing blocks: plain MF weak at missing data (Baiao p.4) → probabilistic family ([[probabilistic_family_use_case]]) or [[missing_data_method_choice]].
  - Need uncertainty in latent factors → probabilistic family.
  - Nonlinear cross-omic relations suspected → kernel/network sample-similarity methods ([[kernel_family_use_case]], [[similarity_network_family_use_case]]).
  - Known outcome to discriminate/predict → supervised ([[diablo_use_case]], [[supervised_integration_method_selection_guideline]]).
- Data traps: NMF members need non-negative input — z-scored data invalid without shift ([[preprocessing_requirements_by_family]]); package orientation differs ([[mofa_diablo_matrix_orientation]]).
- Evidence point: JIVE gave most enriched gene sets in kidney in DIABLO's TCGA benchmark ([[diablo_benchmark_results]]) → MF factors can be biologically rich even when not discriminative.
- Benchmark-based member choice (Cantini 2021, unsupervised jDR, cancer; [[jdr_benchmark_verdict]]):
  - Sample clustering/subtyping → intNMF ([[intnmf_framework]]).
  - Factor-level association with survival/clinical covariates → MCIA, JIVE, MOFA, RGCCA.
  - Metagene → pathway enrichment → MCIA or tICA.
  - Several or open questions → MCIA ([[mcia_use_case]]).
- Factor-constraint axis: shared (intNMF, iCluster, MOFA, tICA) vs omics-specific (MCIA, RGCCA) vs mixed (JIVE, MSFA). Omics-specific/mixed methods capture cross-omic complementarity. Omics-specific methods often performed better.

**Source:** Baiao2025-kl p.3–4, p.11 (Table 1); Singh2019-wx (via [[diablo_benchmark_results]]); member-by-goal mapping = synthesis of linked framework atoms; Cantini2021-zy p.4, p.8-10
