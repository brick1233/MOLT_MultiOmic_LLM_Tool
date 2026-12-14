---
name: moon_framework
description: MOON algorithm — iterative layer-wise decoupleR ULM scoring up a signed PKN, upstream sign check, TF-target coherence loop, same-children compression, solution-network reduction, feedback-loop behaviour, PKN-error propagation, Cytosig validation
metadata:
  type: stat-fact
---

Scoring (p.7-8, 23-24):
- Layer 1: decoupleR ULM (or wmean / norm_wmean) with downstream inputs (measurements, e.g. metabolite weights, or activities, e.g. TF scores) as data and PKN as regulon (edge sign = mode of regulation). Each node directly upstream gets t-value = how consistently its direct targets are up/down (sign-aware) vs rest of downstream layer.
- Scored nodes become next downstream layer + removed from candidate sources (no double scoring). Repeat while iteration < n_layers and upstream sources remain.
- Output: score + level (steps from downstream input) per node.
- Score defined from most direct TF targets (early effects); TFs further downstream not used (p.10).
- Optional upstream layer (e.g. receptors, kinase activities): nodes whose MOON score sign disagrees with upstream input removed with all edges.
- Scores relative to background distribution → paper's MOON run did NOT drop non-regulated TFs/genes/metabolites from network/inputs (unlike thresholded CARNIVAL inputs) (p.30).

Pruning / pre-processing (p.7, 26-27, 48):
- Expressed-gene filter (if RNA available); keep controllable (downstream of upstream inputs) + observable (upstream of downstream inputs) nodes within n steps.
- Compression: parents with identical signed child sets (non-input) merged into virtual node; why: redundant parallel paths get identical scores and count double in next iteration's background → bias. Decompress after scoring via hash table.
- TF-target coherence: remove TF→target edge if sign(TF score × target RNA × mor) incoherent; with proteomics, transcript + protein direction both must agree. Rerun MOON on pruned network until no edge removed.
- Solution network: keep nodes |score| > cutoff; drop edges inconsistent with node score signs (e.g. opposite-score nodes joined by activation); keep nodes controllable from upstream inputs within n_steps → CARNIVAL-like SIF/ATT (p.8, 29-30).

Vs other methods (p.18):
- CARNIVAL/COSMOS ILP: global optimisation; MOON = greedy iterative search.
- causalR: considers all nodes reachable within increasing step limits, aggregates, ORA-type; MOON uses only direct downstream interactions per step + linear model.

Feedback (p.21): positive loops recovered (pruning only on explicit sign incoherence); negative feedback loops not recoverable without time points (need node switching sign between timepoints) — applies to this class of methods.

Limitations (p.19-20):
- Fully constrained to PKN → misses unannotated interactions; misannotated edges → false hypotheses.
- Recursive scoring propagates PKN errors upward into many upstream scores. Mitigation: inspect node's scoring subnetwork, cross-check source of critical edges, remove/report wrong edge, rerun.
- Example: IL6ST annotated as STAT3/STAT1 inhibitor → OSM mean score −3.25; after OmniPath 2024.03.19 fix 4.4; IL6 → 2.0 (p.10-11). Larger scoring networks (TGFB1, EGF) dilute single errors; SMAD7 negative-feedback mis-sign (p.49).
- Large PK can negate interpretability → pathway control matrix (ORA of nodes downstream of top-scoring nodes) as summary (p.19, 33).

Validation, Cytosig 1359 ligand signatures (p.8-10): ligand scorable in 549 signatures / 63 ligands (31 ligands unreachable upstream of TFs within step limit); 47/63 (75%) positive mean score (16 significant, t-test p ≤ 0.05), 4 significantly negative; 44/63 higher score quantile where applied vs not. Score vs time after perturbation Kendall τ = −0.12 (p = 0.002); vs network distance τ = 0.03 (p = 0.33). Scoring networks: median ≤ 30 edges, 11 nodes, 3 TFs; mean ~7 TFs; max 263 nodes / 1766 edges.

**Source:** Dugourd2024-ik p.7-11, 18-21, 23-30, 33, 48-49
