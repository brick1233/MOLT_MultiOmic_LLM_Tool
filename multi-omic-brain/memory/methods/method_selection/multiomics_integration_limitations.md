---
name: multiomics_integration_limitations
description: Interpretive limits of linear latent integration (MOFA, DIABLO, correlation networks) — correlation not causation, linear only, no temporal modelling, categorical covariates not directly usable, enrichment bounded by annotation
metadata:
  type: stat-fact
---

- Causality: cross-layer correlations may reflect shared regulation but don't prove direct regulatory links; experimental validation needed. Mechanistic hypotheses → [[prior_knowledge_network_integration_vs_statistical]].
- Linearity: MOFA, DIABLO, correlation networks capture linear relations only; non-linear regulation / interaction effects missed → if linear yields little, consider non-linear (kernel, deep; [[method_family_strengths_limitations]]).
- Time: usable on time-series / multi-condition data but doesn't model temporal dynamics; for dynamics use time-series-specific or ODE-based methods.
- Phenotype/clinical covariates → [[multimodal_beyond_omics_integration]].
- Enrichment of factor/component features depends on knowledge-base completeness: poorly annotated organisms/processes, unidentified metabolites → few hits ≠ no biology.

**Source:** Anagho-Mattanovich2026-ju p.9
