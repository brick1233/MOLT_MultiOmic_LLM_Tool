---
name: somamodules_framework
description: SomaModules construction and properties — HGNC-alias translation of gene sets to SeqIds, greedy top-down hclust (K=2..5 cuts) keeping n≥10, mean r≥0.5 nonoverlapping modules from 666 BLSA plasma first visits; WGCNA concordance; negative parent-child cross-correlation; thresholds, validation evidence and limits
metadata:
  type: stat-fact
---

Construction (11K v5.0, BLSA plasma, normalized log10 RFU) (p.2-3):
1. Translate gene sets to SeqIds: SomaScan Entrez symbols matched to MSigDB v2024.1.Hs, with HGNC aliases to maximise pairing.
2. Per parent set: Pearson correlation of all SOMAmer pairs. Data = 666 participants, first (earliest) visit only, "to prevent spuriously biasing the correlation estimates".
3. Hierarchical clustering dendrogram cut at K = 2, 3, 4, 5 → 14 candidate clusters. Linkage and distance not stated (unverified).
4. Keep clusters with size n ≥ 10 and mean pairwise r ≥ 0.5. Rank by size, then mean r. Top cluster = SomaModule.
5. Remove its SOMAmers, repeat → further nonoverlapping children. Few parents have >1 child (p.4).
- Example: Reactome Cellular Senescence, 197 genes → 138 SeqIds → children of 45 (STAT3, CDK, MAPK, RPS, UB) and 10 (histones) SOMAmers (p.3).
- Paper inconsistency: Methods say mean intracluster r ≥ 0.5 (p.3); Conclusions say median intramodule r (p.9). Check OSF code if it matters.
Thresholds (p.3-4):
- Min size 10 = common pathway minimum; guards against single-gene-driven false positives.
- r threshold trades false positives (lower r) against false negatives (higher r). 0.5 chosen as conservative/robust.
- Authors: thresholds should follow study context (alternatives Table S1, supp unread).
- Expansion: 14,363 children from 27,342 parents ≥10 SOMAmers (~+50%).
Properties (p.4):
- Children r > 0.5 by definition; within-parent r much weaker.
- Parent(rest)-child cross-correlation shifted negative → procedure favours modules that contrast with the rest of the parent set.
- WGCNA check on the same parent: β = 5 (scale-free fit), minModuleSize 10, signed/signed-hybrid, deepSplit and TOMType none/unsigned/signed explored. Best partition (max mean PC1 variance explained) = 88 (background) + 40 + 10. The 40 and 10 lie fully inside the two SomaModules (Fisher p = 1e-42).
- Top-down → no de novo sets. Bottom-up alternatives need cluster number/size criteria, stability assessment, annotation.
GSEA statistic used (p.5): step x_k = |r_k|^p / Σ_{g∈set}|r_g|^p for members, -1/(n - n_i) otherwise. Running sum E_m, ES = max deviation from 0, sign = top/bottom. NES adjusts for set size. p = 0 classic, p = 1, 1.5, 2 weighted.
Validation evidence (p.7-9):
- AD vs control, 7K plasma, n = 18 + 18: all 6 AD-named pathways had higher child enrichment (e.g. KEGG legacy AD: parent KL.9.0 NES 1.6, p ≥ 0.05; child KL.9.1 NES 4.4, p < 1e-3). Paired Wilcoxon/t on |ES| significant (p.7-8).
- CSF: few pathways significant; where significant, children > parents (p.8).
- BLSA 2,542 visits, 15 physical-performance outcomes, 20 MitoCarta parent/child pairs (p.9). 6 m walk time: all 20 children p < 1e-3, many parents weaker or non-significant (Fig 5). Across outcomes, children |ES| always > parents. Paired Wilcoxon significant except NES for narrow walk ratio and expanded battery score. Robust to the GSEA weighting p.
Limits:
- Mitochondrial example not independent: modules built from first visits of the same 666 BLSA participants whose 2,542 visits were then tested (p.9 states the sample reuse; the independence issue is inference).
- "Higher enrichment than parent" is not a false-positive calibration. No null/permutation benchmark of type I error is reported. Tightly co-varying members inflate ES/NES under gene-permutation GSEA whether or not the biology is more specific (inference; see camera note in [[limma_gene_set_testing]]).
- Child selection is data-driven from a reference cohort → modules reflect plasma co-regulation in aging adults; may not transfer to other tissues or disease states (inference from p.4-5).
- Biological bias and gene-set overlap not addressed (p.4-5).
Use case → [[somamodules_use_case]]; R steps → [[somamodules_implementation]].
**Source:** Candia2025-ki p.2-5, p.7-9
