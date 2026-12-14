---
name: sida_use_case
description: When to pick SIDA (Sparse Integrative Discriminant Analysis) — supervised multi-omic classification with large n, signal in largest blocks, many confounders; covariate adjustment, SIDANet network prior; fails with small n, imbalance, signal only in small blocks
metadata:
  type: stat-fact
---

Supervised, intermediate integration, categorical outcome; joint separation (LDA) + association (CCA) problem ([[sida_framework]]).
- Pick when: large n and main effect present in largest modality(ies); many confounders and features shared across factors (best recovery in High_Conf overlap scenarios); best on real RV144 + COVID19 (signal concentrated in largest blocks). Can include adjustment covariates to guide variable selection; SIDANet extension adds network prior knowledge.
- Avoid when (Novoloaca2024-mq simulation, median MCC vs reference): small n (sharp drop at n/5); class imbalance (1:7 → ~0.1 drop); main effect absent from largest block (signal only in 1 or 2 smallest blocks: drops 0.09 and 0.19) — accuracy mainly driven by largest views.
- Contrast DIABLO: better when signal only in smallest block(s) or n not large ([[diablo_use_case]]). Cross-method MCC numbers → [[supervised_benchmark_verdict]].
- Original paper (Safo2022-pf): joint association + classification. Aim = discriminant vectors that both correlate the views and separate classes, vs two-step (sCCA then classify) or classify-only (stack / per-view ensemble). Simulation (n=240, p=q=2000, 3 classes): SIDA ≈ or beats JACA (the strongest joint competitor) when views are moderately or strongly correlated and class separation is not weak. Beats sCCA and MGSDA stack/ensemble on error and F1 (p.12, Table 1).
- Real data (n=142, 2 classes, genes + metabolomics): stacked data gave the best classification rate but poor between-view correlation. Pick SIDA when cross-omic coherence of the panel matters, not when only accuracy does (p.14, Table 3). Adding a clinical covariate view did not improve error or correlation there (p.14).
- Pick over JACA when: (a) clinical covariates must guide selection without being penalized out, (b) a network prior is wanted (SIDANet), or (c) only covariance summaries can be shared. JACA penalizes covariates added as a view (p.15).
- SIDANet (network prior) vs fused sparse LDA (FNSLDA): lower FPR, higher F1, competitive error (p.13, Table 2).
- Avoid: data with missing values (complete cases only); network priors where connected features act in opposite directions (p.15).

**Source:** Novoloaca2024-mq p.3, p.6-8; Safo2022-pf p.12-15, Tables 1-3
