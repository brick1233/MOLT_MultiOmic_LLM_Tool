---
name: cosmos_use_case
description: When COSMOS — knowledge-driven causal integration on signed directed PKN; mechanistic hypotheses linking TFs, kinases/phosphatases, metabolites from one differential contrast; not for latent factors/prediction; fit for plasma/no-RNA designs undocumented
metadata:
  type: stat-fact
---

COSMOS (Causal Oriented Search of Multi-Omics Space) = knowledge-driven, not statistical, integration. Question: "which signed causal paths in curated prior knowledge coherently connect deregulated TFs, kinases/phosphatases and metabolites seen in contrast X vs Y?"

Pick when:
- Per-omic differential results for one contrast (paper: tumor vs adjacent healthy tissue).
- Omics mappable to functional PKN nodes: TF activities (from transcriptomics), kinase/phosphatase activities (from phosphoproteomics), metabolite abundances/fluxes (input details → [[cosmos_implementation]]).
- Want mechanism (activation/inhibition chains, crosstalk between layers), not dimensionality reduction/latent factors/prediction.

Vs alternatives:
- Statistical integration (MOFA, DIABLO, RGCCA): groups of measurements + integrated statistics, global view; "additional processing is required to extract mechanistic insights" ([[mofa_use_case]], [[diablo_use_case]]; framing → [[prior_knowledge_network_integration_vs_statistical]]).
- Diffusion (TieDIE): ignores sign → only local causality. COSMOS enforces global sign coherence via ILP ([[cosmos_framework]]).
- Hybrid COSMOS+ (Dugourd2024-ik): MOFA factor weights → TF/kinase/LR footprints → MOON network per factor; no contrast or predefined groups needed → suits cohorts/cell-line panels → [[moon_use_case]].

Output: smallest sign-coherent subnetwork connecting as many deregulated nodes as possible = mechanistic hypotheses for experimental follow-up. Authors: aim "is to integrate measured data with prior knowledge in a consistent and systematic manner, not to explicitly predict the outcome of new experiments"; not to "recapitulate all the molecular interactions".

Scope: demonstrated (1) ccRCC tissue RNA+phospho+metabolomics; (2) CPTAC ccRCC RNA+phospho (no metabolomics); (3) MCF7 RNA + 13C fluxomics (44 Recon3D reactions). Extensible in principle to any input linkable to functional insight (deleterious mutations, miRNAs, fluxes, DNA accessibility, other PTMs). Designed for bulk; single-cell = future work.

Plasma metabolomics + total-protein (e.g. SomaScan) + PRS, no transcriptomics (inference, not stated in source): no documented COSMOS design; without RNA, expressed-gene filter + TF-target correction unavailable (larger, less context-specific network); plasma metabolites lack cell compartment/tissue origin; SomaScan abundance ≠ activity; PRS has no native node type (paper only says mutations could in principle be linked). Treat as exploratory adaptation; statistical methods first.

**Source:** Dugourd2021-oo p.1–2, 7–9, 14; cosmosR docs (current docs); Dugourd2024-ik p.3, 5, 18
