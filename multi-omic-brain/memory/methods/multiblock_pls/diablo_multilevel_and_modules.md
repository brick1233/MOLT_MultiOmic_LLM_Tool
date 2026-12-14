---
name: diablo_multilevel_and_modules
description: DIABLO input transformations — multilevel within-subject blocks (mDIABLO) for repeated measures / cross-over, and pathway/eigengene module blocks injecting prior knowledge
metadata:
  type: stat-fact
---

Multilevel (mDIABLO), repeated measures / cross-over:
- Decompose each block into within- + between-subject parts, feed within-subject part Xw to DIABLO (decomposition + mixOmics functions → [[mixomics_multilevel]]). 2 timepoints (pre/post): Xw ~ per-subject net difference.
- Why: removes between-subject variation that swamps paired treatment effect. Asthma case: only mDIABLO found features shared across omics types (AUC comparison → [[diablo_benchmark_results]]).

Module-based blocks:
- Eigengene summarization (Langfelder & Horvath 2008, WGCNA): each module/pathway (n × p) → one component = summarized pathway activity per sample; blocks become pathway × sample.
- Asthma example: 15,683 genes → 229 KEGG pathways; 292 metabolites → 60 metabolic pathways (Metabolon annotations); plus 9 cell-type block.
- Benefit: injects prior knowledge; pathway of small-effect genes can be selected (asthma KEGG pathway selected though only HLA-DPB1 and CD40 nominally significant, p<0.05 paired t-test).

**Source:** Singh2019-wx p.6-7; supp p.11, p.31
