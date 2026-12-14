---
name: cosmos_meta_pkn_construction
description: COSMOS meta PKN (117,065 signed directed edges) — OmniPath protein edges, STITCH allosteric (score ≥900), Recon3D enzyme–metabolite causal conversion, coenzyme/promiscuous-metabolite filtering, production-only assumption
metadata:
  type: stat-fact
---

Meta PKN = signed directed SIF (source;sign;target), 117,065 edges, shipped in COSMOS package. Sources:
1. Protein→protein: OmniPath (types post_translational, transcriptional; datasets omnipath, pathwayextra, dorothea; version 2020-07-17); only signed directed (is_stimulation or is_inhibition == 1).
2. Metabolite→protein allosteric: STITCH (2019-11-06), combined score ≥ 900, excluding interactions relying mainly on text mining.
3. Metabolite↔enzyme: Recon3D (VMH, 2019-02-19) → causal edges `reactant;1;enzyme`, `enzyme;1;product`. Gene rules: "AND" enzymes merged into one complex entity; "OR" → separate enzymes.
Recon3D cleanup (preserve coherence):
- Remove MeSH "Coenzymes" (via PubChem).
- Remove hyper-promiscuous metabolites: > 338 interactions (338 = glutamic acid, most connected central carbon metabolite; threshold keeps central carbon metabolism).
- Enzymes catalysing multiple reactions get unique ID per reaction (avoid cross-linking reactants/products of different reactions).
- Exchange (transport) reactions uniquely identified per metabolite (separate transport between compartments from transformation).
Key assumption: reactant "activates" enzyme, enzyme "activates" product → metabolite abundance driven only by production rate; consumption ignored (authors plan to refine).
Licence/current access → [[cosmosr_package_current]].
- COSMOS+ (2024): metabolic reaction part further curated; PKN build automated + refactored into OmnipathR; PKN now also spans ligand-receptor interactions. COSMOS+ NCI60 used PKN from COSMOS pkg v1.5.2. PKN annotation errors propagate into results → record the PKN/OmniPath version used (recording = inference). Example + error-checking workflow → [[moon_framework]].

**Source:** Dugourd2021-oo p.4–5, 9, 13; Dugourd2024-ik p.7, 10, 17, 23
