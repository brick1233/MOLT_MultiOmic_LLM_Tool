---
name: cosmos_framework
description: COSMOS/CARNIVAL ILP — mismatch + parsimony objective under signed PKN constraints, global sign coherence, forward/backward acyclic runs, hidden nodes, time-limited solver, solution-pool edge weights; assumptions and limitations
metadata:
  type: stat-fact
---

Optimization (CARNIVAL ILP; IBM CPLEX in paper): minimize (i) mismatch between simulated node states (TFs, kinases, metabolites) under candidate causal network and values estimated from measurements + (ii) solution network size (parsimony penalty).
- Constraints encode signed directed PKN: node state (+1/0/−1) must be explained by sign of incoming active edges (activation propagates sign, inhibition flips) (CARNIVAL/Liu 2019, not detailed in paper).
- Result: smallest sign-coherent subnetwork connecting as many deregulated inputs/measurements as possible. Coherence global — each pairwise mechanism plausible w.r.t. all other included molecules (e.g. MYC activation by NFKB1/MAPK1 also supported by MAPK1→STAT3).
- Needs start nodes (inputs) and end nodes (measurements). Forward: TF/kinase/phosphatase → metabolites (signaling/transcription drives metabolism via enzyme expression). Backward: metabolites → TF/kinase/phosphatase (allosteric). Union = final network.
- Each run acyclic (direct paths); loops/feedback only in merged network where runs overlap.
- Unmeasured PKN nodes kept; states inferred as "hidden values".
- Solver stops at user time limit → best solution so far (may be suboptimal). Typically pool of equally optimal networks → edge weight = % frequency of edge across pool. Backward run single solution observed only in PKN-shuffle robustness test (p.7).
- Output: node attributes = inferred activity sign; edges = candidate causal mechanisms consistent w/ data + PKN. Hypotheses, not validated causal effects.

Assumptions/limitations:
1. Incomplete input data: MS detects limited fraction of phosphosites/metabolites → large unmeasured PKN parts (hidden values).
2. Incomplete regulatory knowledge: activity estimable only for TFs/kinases w/ curated targets + enough detected substrates → many excluded.
3. PKN bias: finds explanations within existing prior knowledge that may not be true mechanism. Bias to well-studied genes = inference, not among paper's 3 limits (p.8).
- Production-only metabolism assumption of PKN → [[cosmos_meta_pkn_construction]].
- Signed directed PKN only; unsigned interactions dropped.
- Path-length caps (8/7; chosen for this dataset, ">90% of PKN captured", p.13 — not fixed limit) + parsimony → favors short explanations.
- One-contrast differential snapshot, bulk; no dynamics/time. (Steady-state framing = inference; paper does not use term.)
- More omic layers → more, denser hypotheses, "not necessarily of higher quality".
- Proposed improvement: weight PKN edges by data correlations (transcripts–phosphosites–metabolites).

**Source:** Dugourd2021-oo p.2, 5, 7–9, 13–14
