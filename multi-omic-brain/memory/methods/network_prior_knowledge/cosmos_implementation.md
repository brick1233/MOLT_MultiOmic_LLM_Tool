---
name: cosmos_implementation
description: COSMOS paper pipeline — inputs per omic, VSN+limma differential stats, footprint activities, |NES|>1.7 / P<0.05 node selection, PKN filtering/reduction/correction, CARNIVAL pre-run, forward/backward ILP runs w/ time limits, merge, ORA
metadata:
  type: stat-fact
---

Paper setup: R 4.0.2, CARNIVAL, IBM CPLEX 12.7.1.0. Current package API → [[cosmosr_package_current]].

Inputs (all as differential statistics of one contrast):
- Transcriptomics → TF activities by footprint; also (a) defines expressed genes for PKN filtering, (b) removes TF→target edges incoherent w/ target transcript change.
- Phosphoproteomics → kinase/phosphatase activities by footprint.
- Metabolomics → metabolite nodes directly (paper: 107 LC-MS metabolites, tissue). Fluxes also usable.
- Combos shown: RNA+phospho+metab; RNA+phospho (CPTAC); RNA+flux.
- Not in paper: total-protein abundance input; plasma/serum/biofluid samples; any run without transcriptomics. Paper PKN intracellular (signaling, transcription, Recon3D metabolism w/ compartments), tissue.
- Current docs: "You can also use COSMOS if you don't have metabolomic data". COSMOS+ (Dugourd2024-ik p.5): works with "either only transcriptomics or at least two of the three following types of data: transcriptomics, phospho-proteomics and metabolomics and can be adapted to other scenarios."
- Total proteomics: COSMOS+ NCI60 used it only as a co-filter on RNA weights, not as an activity input (p.23; threshold reading → [[moon_implementation]] step 2). MOON mapping article: "Total proteomics measures protein abundance, not protein activity" → use as presence evidence / gate / annotation. Metabolomics enters directly after explicit ID + compartment mapping (`prepare_metab_inputs()`); "Mapping the same measured metabolite to multiple compartments is an analysis choice, not a neutral default." Secreted/plasma proteins not covered.

Pipeline:
1. Per-omic normalization + differential analysis: VSN → limma (`lmFit`, `contrasts.fit`, `eBayes`), BH FDR. Use moderated t for ALL tested features, not only FDR-significant ones. Paper layer details:
   - Phospho (TMT, 4 sets, common internal reference): 19,285 p-sites; 2 batches on raw PCA → VSN per batch; keep p-sites detected in ≥ 4 samples → 14,243; normalized PCA showed 4 batches → `limma::removeBatchEffect` (linear effect of 4 batches).
   - RNA: Rsubread counts (GRCh37); average technical replicates; drop genes w/ average count < 50 → 15,919; zeros → 0.5 for log (as in voom); VSN; limma.
   - Metabolomics (LC-MS, ZIC-pHILIC): 107 metabolites, 16 samples; VSN; limma.
   - CPTAC: p-sites detected in ≥ 10% of 185 samples (20,284); genes RPKM < 170 removed (inflexion point) → 14,921.
   - Fluxomics: log2FC of 44 reaction fluxes; RNA batch regressed, limma t.
   - Signal strength differs by layer: FDR < 0.05 → 6,699 transcripts, 21 metabolites, 11 phosphosites (447 at FDR < 0.2) → input thresholds set on footprint NES / uncorrected P, not FDR.
2. Footprint activities (viper on limma moderated t; TFs DoRothEA A–D; kinases OmniPath PTM) → NES per TF/kinase → [[footprint_activity_inference]].
3. Select deregulated nodes: TF/kinase/phosphatase |NES| > 1.7 (paper: "1.7 standard deviation"; two-sided |z| > 1.7 ≈ p = 0.09, inference); metabolites uncorrected P < 0.05. Paper: 98 TFs, 25 kinases/phosphatases, 41 metabolites. Rationale in Appendix Note 1 (not read).
4. Load meta PKN (117,065 edges; shipped in package) → [[cosmos_meta_pkn_construction]].
5. Prune PKN (full PKN too large for ILP):
   a. Filter to expressed genes (paper: 15,919 genes, average count ≥ 50 across 22 samples): 117,065 → 66,749 edges.
   b. Reduce: drop nodes not connectable to any input; cap path length 8 steps downstream of signaling inputs (forward), 7 downstream of metabolic inputs (backward) — > 90% of PKN captured within those steps; longer paths judged implausible.
   c. Correct: remove edges where TF activity sign incoherent w/ target transcript change (DoRothEA-based TF activities).
   Steps 5a, 5c need transcriptomics; 5b–5c skipped in fluxomics application.
6. CARNIVAL pre-run TF/kinase → metabolites; use its TF activity estimates (covers TFs not estimable by footprint) to drop more incoherent transcriptional edges.
7. Forward run: start = deregulated TFs/kinases/phosphatases, end = deregulated metabolites. Time limit 7,200 s → 162 edges. Time limits are user-set, not measured runtimes; solver returns best solution found at the limit; ILP = main compute cost (inference) → [[cosmos_framework]].
8. Backward run: start = deregulated metabolites, end = TFs/kinases/phosphatases (allosteric). Time limit 21,800 s → 302 edges.
9. Union edges + node attributes → 449 unique edges. Check sign conflicts on shared nodes (paper: 1, ARNT2, kept as-is).
10. Interpret: ORA of solution nodes (MSigDB hallmarks) → focus on top pathway (IFNγ response) subnetwork.
- CPTAC rerun: 57 kinases + 97 TFs (|NES| > 1.7), depth 8, forward 7,200 s, backward 21,800 s → 480 edges. Fluxomics: skip correction + reduction, 7,200 s each direction.
Code: github.com/saezlab/COSMOS_MSB (paper analysis); package github.com/saezlab/COSMOS (now cosmosR).

**Source:** Dugourd2021-oo p.2–5, 7, 9–10, 12–14; cosmosR README + saezlab.github.io/cosmosR MOON mapping article (current docs); Dugourd2024-ik p.5, p.23
