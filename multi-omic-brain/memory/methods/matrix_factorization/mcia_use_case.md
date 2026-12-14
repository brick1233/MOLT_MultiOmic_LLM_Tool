---
name: mcia_use_case
description: When to pick MCIA — unsupervised joint dim. reduction of ≥3 matched omics when several or open questions (clusters + clinical/survival association + pathways); most consistent method in Cantini 2021 jDR benchmark
metadata:
  type: stat-fact
---

- Question: which coordinated axes of variation link ≥3 omics measured on the same samples, and which features from each omic drive them, with no outcome used in fitting.
- Pick when no single downstream goal dominates. Most consistent and effective across clustering, survival, clinical annotation, pathway and single-cell tasks in Cantini 2021 ([[jdr_benchmark_verdict]]).
- Evidence:
  - Top-3 simulated clustering in 6/6 scenarios.
  - Survival factors in 7/10 TCGA cancers; best p in kidney 1e-4, sarcoma 1e-5, melanoma 1e-5.
  - Clinical annotations top-3 in 5/10.
  - Best GO and among best Hallmark enrichment.
  - Single-cell C-index 0.018.
- Prefer instead:
  - Hard cluster labels → intNMF ([[intnmf_framework]]).
  - Missing samples/values → MOFA ([[mofa_use_case]], [[missing_data_method_choice]]).
  - Sparse feature selection → sGCCA ([[sgcca_use_case]]).
  - Labelled outcome → DIABLO ([[diablo_use_case]]).
  - Explicit joint vs individual variance split → JIVE ([[jive_framework]]).
- Caveats: evidence is from cancer bulk transcriptome/methylation/miRNA, n 170–621. No proteomics/metabolomics/PRS tested. Same k imposed on all methods.
- Model → [[mcia_framework]]; R steps → [[mcia_implementation]].

**Source:** Cantini2021-zy p.5-8, p.10
