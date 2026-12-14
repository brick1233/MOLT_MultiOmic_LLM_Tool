---
name: prior_knowledge_network_integration_vs_statistical
description: Choosing knowledge-driven causal network integration (COSMOS/CARNIVAL) vs statistical/latent integration (MOFA, DIABLO, RGCCA) vs enrichment/footprint vs diffusion (TieDIE)
metadata:
  type: stat-fact
---

Spectrum (Dugourd2021-oo):
- Statistical integration (MOFA, DIABLO, RGCCA/SGCCA, MOLI, ICA): group measurements, integrated statistics, dim. reduction → global view; needs extra processing for mechanism.
- Enrichment/footprint: prior-knowledge sets per omic → activity proxies per layer; layers stay disconnected.
- Diffusion/random walk (TieDIE): connects footprints across layers, ignores activation/inhibition sign → local causality only.
- Causal ILP on signed PKN (CARNIVAL, COSMOS): connects activities across layers with global sign coherence → mechanistic hypotheses.
Decision cues:
- Need mechanistic paths between layers + differential contrast available + omics mappable to PKN node types → COSMOS-type ([[cosmos_use_case]]).
- Need unsupervised structure, sample-level factors, prediction, or omics lacking PKN mapping (e.g. PRS, plasma total proteins) → statistical methods first ([[mofa_use_case]], [[diablo_use_case]]).
- Hybrid (COSMOS+, Dugourd2024-ik): factor analysis first, then footprint/LR scoring on weights + MOON network per factor ([[moon_use_case]], [[factor_weight_footprint_analysis]]). Agnostic to factor method if it yields a weight matrix (MOFA, MCFA, MEFISTO).
- Prior knowledge before vs after factor analysis (Dugourd2024-ik p.19-20): BEFORE (e.g. TF scores first, then factor analysis on TF scores; methods constraining factor space with PK) → coordinated axes within known knowledge space, but misses associations driven by pivotal features outside PK. AFTER (factors on full feature space, then TF/pathway scoring of weights) → explores data variance first, then tests PK coherence; latent model more exposed to data noise, may miss relevant biological signal. Choice depends on intended scope of the latent space. **Modifiable:** order.
Trade-off: PKN-driven results only as good/complete as prior knowledge; biased to well-studied genes; outputs = hypotheses.
- Footprint/enrichment tier in R: decoupleR (11 methods + consensus, one shared syntax, OmniPath resources) → [[decoupler_use_case]].

**Source:** Dugourd2021-oo p.1–2, 8; cosmosR docs (current docs); Dugourd2024-ik p.18-20; Badia-I-Mompel2022-mf p.1-2
