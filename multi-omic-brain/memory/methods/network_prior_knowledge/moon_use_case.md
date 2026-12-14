---
name: moon_use_case
description: When MOON / COSMOS+ — greedy PKN network scoring per factor, sample or contrast without ILP solver; cohorts via MOFA factor weights; vs CARNIVAL ILP; data requirements; not for interactions absent from PKN
metadata:
  type: stat-fact
---

MOON (Meta-fOOtprint aNalysis) = lightweight network scoring in COSMOS+ (cosmosR); greedy alternative to CARNIVAL ILP ([[cosmos_framework]]). Mechanics → [[moon_framework]]; R steps → [[moon_implementation]].

Question: which upstream regulators (receptors, kinases, ligands, metabolite-sensing nodes) in signed directed PKN are sign-consistent with downstream footprints (TF activities, metabolite changes) of a factor / contrast / sample?

Pick when:
- Many things to analyse (several factors, single samples, many contrasts): ILP network methods too costly at that scale (stated limitation p.4). Paper scored >1,300 Cytosig signatures.
- Cohort without natural group comparison: many heterogeneous groups → factor analysis first (MOFA), then MOON per factor → factor-specific mechanistic hypotheses (p.3, p.18).
- Data: transcriptomics only, or ≥2 of transcriptomics, phosphoproteomics, metabolomics; "can be adapted to other scenarios" (p.5).
- Factor method: any yielding a weight matrix (MOFA, MCFA, MEFISTO) (p.18).
- No CPLEX licence (inference: MOON needs decoupleR ULM only, no ILP solver).

Pick CARNIVAL/COSMOS ILP instead: one contrast, want globally optimised parsimonious sign-coherent subnetwork, solver available ([[cosmos_use_case]]).
Footprint + LR scores on weights usable alone, without network step (p.18) → [[factor_weight_footprint_analysis]].

Not for:
- Finding interactions missing from PKN: fully constrained to PKN (p.20).
- Negative feedback loops without time points (p.21).
- Outputs = hypotheses; prioritise by cross-checking PKN edges (p.20).

Cohort fit (inference): factor-space route needs no case/control contrast → plausible for ~100s-sample bulk cohorts; PKN still intracellular → plasma/no-RNA caveats in [[cosmos_use_case]] apply. Paper demos only cell lines (NCI60, n = 58) + Cytosig signatures.

**Source:** Dugourd2024-ik p.3-5, 8, 18, 20-21
