---
name: diablo_use_case
description: When to pick DIABLO (mixOmics block.splsda) — supervised N-integration of several omics on same samples vs categorical outcome; correlated + discriminative multi-omic biomarker panel, predicts new samples; vs unsupervised, concatenation/ensemble, SIDA, MOGONET
metadata:
  type: stat-fact
---

DIABLO = Data Integration Analysis for Biomarker discovery using Latent cOmponents (Singh2019-wx p.2).

Question answered: which small feature subset, spanning several omics measured on SAME samples, jointly (a) correlates across omics (trans-omics relationships) and (b) discriminates known phenotype groups? Plus predictive model applicable to new samples.

- Outcome: categorical factor, 2+ classes (e.g. high/low survival, PAM50 subtypes, time points, treatments, pre/post challenge). Classification only. Continuous outcome with >2 blocks → block (s)PLS; no outcome → sGCCA [[sgcca_use_case]] (mixOmics docs). mixOmics guide positions DIABLO for >2 blocks; full method map → [[mixomics_method_selection]].
- Authors' claim: first multivariate integrative classification method of its kind building predictive model for new samples; PLS-based → strong visualisation (Singh2019-wx).
- Pick over unsupervised (sGCCA, MOFA, JIVE, SNF): those find interconnected networks / label-free variance structure but discriminate poorly. Complement to MOFA: MOFA = label-free variance structure; DIABLO = label-driven discrimination → biomarker panel (Anagho-Mattanovich2026-ju).
- Pick over multi-step supervised (concatenation, ensemble): those ignore inter-omics relationships, can bias toward one omics type [[early_intermediate_late_integration]]. But accuracy only comparable to, not better than, concatenation/ensemble (Singh2019-wx) → pick for balanced cross-omics panel + interpretability, not raw accuracy.
- vs SIDA (Novoloaca2024-mq): DIABLO favoured when main effect only in smallest block(s), high dimensionality (p×5), or n not large; SIDA favoured with large n + signal in largest blocks, and SIDA recovered signal better under strong confounding w/ feature overlap. DIABLO MCC drops 0.12 when main effect absent from largest block → [[sida_use_case]].
- vs MOGONET: supervised nonlinear; DIABLO linear (Baiao2025-kl).
- Flexible designs: single time point, repeated measures / cross-over (multilevel), pathway/module-level blocks instead of raw features → [[diablo_multilevel_and_modules]].
- Data-driven, hypothesis-free; no curated prior knowledge (PPI etc.) except optionally via design matrix or module summaries.
- Fit when biological interpretability (correlated drivers across layers) matters alongside accuracy; full design trades slight discrimination for more enriched gene sets (DIABLO_full top in 3/4 TCGA cancers; JIVE top in kidney) → [[diablo_design_matrix]].
- Weak when: main effect absent from largest block; class imbalance 1:7 (→ [[mcc_vs_f1_metric_choice]]); strong-effect settings where random forest wins (Novoloaca2024-mq; numbers → [[diablo_benchmark_results]]).
- Not suitable when conditions lack strong molecular differences — not all phenotypes leave clear omics signatures (Anagho-Mattanovich2026-ju).
- Applied e.g. Lee et al. 2019 Nat Commun 10:1092 (first week of life); Gavin et al. 2018 Diabetes Care 41(10) (metaproteomics, T1D). Unsupervised kernel N-integration alternative: mixKernel (mixOmics docs).

**Source:** Singh2019-wx p.2, p.7; supp p.12, p.15; Anagho-Mattanovich2026-ju p.3, p.9–10; Baiao2025-kl p.2; Novoloaca2024-mq p.2-3, p.6, p.8; mixomics.org/mixdiablo/, mixomics.org/getting-started/selecting-your-method/ (accessed 2026-12-10)
