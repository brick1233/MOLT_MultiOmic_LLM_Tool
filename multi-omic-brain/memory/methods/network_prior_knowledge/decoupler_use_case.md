---
name: decoupler_use_case
description: When to use decoupleR — per-sample or per-contrast TF/kinase/pathway activities from omics + prior-knowledge network; which method to pick (ULM/MLM/consensus); inputs; fit for bulk clinical cohorts
metadata:
  type: stat-fact
---

Question answered: which regulators (TFs, kinases) or pathways are active, inferred from a footprint of target features + prior-knowledge network. Concept → [[footprint_activity_inference]].
Why use: collapses high-dimensional features to fewer interpretable activities → better statistical power and interpretability (p.1).
Inputs (p.1-2):
- Matrix of feature values: single-sample (normalized counts per sample) OR population contrast (log fold changes, or stats such as limma t).
- Prior-knowledge resource: gene sets or a weighted, signed network (source → target, mode of regulation `mor`, optional weight).
Omics covered by the paper's benchmark: transcriptomics → TFs (DoRothEA); phosphoproteomics → kinases (kinase–substrate network) (p.2). Built for bulk, single-cell and spatial data (p.1).
What sets it apart (p.1): any method runs with any resource under one syntax; methods can use the edge sign (mode of regulation) and weights, which other frameworks lack; OmniPath wrappers (>100 databases) for TF regulons, pathway footprints (PROGENy), cell-type markers.
Method pick (p.2):
- Default: ULM, MLM, or the consensus of top methods. These were the top 3 at recovering perturbed regulators.
- Weighted resource → use a weight-aware method and keep the weights.
- Methods agree only moderately (numbers → [[decoupler_framework]]), so method choice changes the result. Report which method was used, or use the consensus.
Cohort use (inference, not tested in paper): per-sample activity matrix (sources × samples) can be tested with limma or fed as a reduced, interpretable block into MOFA/DIABLO ([[mofa_use_case]], [[diablo_use_case]]). It also supplies footprint inputs for COSMOS ([[cosmos_implementation]]).
Not for: features with no prior-knowledge mapping (PRS, most metabolites; plasma total protein ≠ activity, see [[cosmos_implementation]]).
Python twin: decoupler-py (faster; pointer only).

**Source:** Badia-I-Mompel2022-mf p.1-2
