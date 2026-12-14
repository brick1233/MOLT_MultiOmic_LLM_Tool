---
name: footprint_activity_inference
description: Footprint activity estimation — TF/kinase activity from target changes (VIPER + DoRothEA / OmniPath PTM; now decoupleR + CollecTRI); regulon sizes, min targets (paper inconsistent), NES, single-sample mode
metadata:
  type: stat-fact
---

Concept: "activity" = proxy of protein function estimated from footprint = abundance changes of its known direct/indirect targets. TF activity from target transcripts (NOT own transcript); kinase/phosphatase activity from substrate phosphosites. Why: transcript/phosphosite levels poorly reflect own protein activity but inform upstream regulators. Footprint methods outperform classic pathway-membership enrichment (Cantini 2018; Schubert 2018 [PROGENy]; Dugourd & Saez-Rodriguez 2019).
Paper settings (COSMOS, Dugourd2021-oo):
- TF regulons: DoRothEA confidence A,B,C,D (R pkg v1.1.0); 24,347 TF-target interactions, 365 TFs.
- Kinase–substrate: OmniPath PTM default resources (`http://omnipathdb.org/ptms?fields=sources,references&genesymbols=1`, 2020-02-05); 33,616 interactions.
- Algorithm: `viper` w/ limma moderated t as feature-level statistic; `eset.filter = FALSE`.
- Min targets: Results say TFs ≥ 10, kinases ≥ 5 detected substrates; Methods say TFs ≥ 25 measured transcripts and "at least 5" (kinases; text typo says TFs). Inconsistency in paper — check code. Result: 328 TFs, 174 kinases.
- Output NES (SDs vs null). Deregulation cutoff used by COSMOS → [[cosmos_implementation]].
- Single-sample activities: z-score features across samples, then viper → activities relative to other samples.
- Breast cancer application: regulons A,B,C, min 25 targets, VIPER w/ pleiotropy correction.
Current docs: decoupleR (e.g. ULM) + CollecTRI regulons replace standalone viper/DoRothEA in cosmosR tutorials.
- Footprint input need not be a differential statistic: COSMOS+ runs decoupleR ULM on MOFA factor weights (TFs from RNA weights, kinases from phospho weights, LR pairs from RNA/protein weights) → [[factor_weight_footprint_analysis]].
- Method benchmark (which scorer, edge weights, resource edge noise) → [[decoupler_framework]]; R calls incl. `run_viper` wrapper defaults → [[decoupler_implementation]].

**Source:** Dugourd2021-oo p.2–3, 7, 12, 14; cosmosR docs (current docs); Dugourd2024-ik p.5, 13, 23
