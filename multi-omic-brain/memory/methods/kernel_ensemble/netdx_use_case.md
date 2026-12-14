---
name: netdx_use_case
description: When netDx — supervised patient-similarity-network classifier, pathway-level interpretable; robust to small n and imbalance; weak when signal sparse
metadata:
  type: stat-fact
---

Supervised outcome classification via patient similarity networks (PSNs) + network fusion; graph-based; uses prior knowledge (feature sets, e.g. pathways) for interpretable results.
- Pick when: goal = biological interpretation at pathway level; signal spread over many features.
- Robust: n/5 (one of two methods w/o sharp drop, w/ RF_Max_Single_View); only method not systematically predicting majority class at 1:7 imbalance (MCC still fell ~0.1). Good on COVID19.
- Weak: lowest reference MCC (tied PIMKL); worst on TCGA; degraded when signal features few + confounders overlap (less than PIMKL thanks to LASSO pre-filter).
Cross-method MCC numbers → [[supervised_benchmark_verdict]].
- Authors' own limits: needs large bank of labelled patients; smaller cohorts need alternative methods. Classifying new patient requires similarity to training patients → private training data must travel with classifier; research tool, not production clinical.
- Pathway-level PSNs beat single whole-transcriptome PSN: BRCA LumA AUROC 0.97 vs 0.96; asthma PBMC (97/97) 0.70 vs 0.56 → pick pathway features when expression signal diffuse.
- vs DIABLO (BRCA mRNA+miRNA, n=346, one 80:20 split, DIABLO restricted to pathway genes): AUROC netDx 0.96 vs DIABLO 0.86, accuracy 91.4% vs 90%. Complementary: netDx pathway-level, DIABLO gene-level (e.g. mir-30a); run in tandem. Single split → weak evidence.
- TCGA survival benchmark (binarized survival, n=77-252): mean AUROC ≥ 8 ML methods (one-sided WMW p=0.02-0.07), after per-dataset tuning of similarity/sparsification/imputation.
- **Conflict, small cohorts:** Novoloaca2024-mq p.6-8 → netDx robust at n/5 (no sharp MCC drop) vs Pai2019-ba p.9 → needs large labelled patient bank, small cohorts need alternatives. Unresolved between sources; some use cases work at small n. User ruling 2026-12-11: assess suitability per use case at implementation (n per class, signal sparsity, pathway feature sets) — not excluded upfront.
- Output also yields pathway enrichment maps (Cytoscape EnrichmentMap/AutoAnnotate) + per-pathway PC1-3 vs outcome correlation to link cohort pathways to individuals.

**Source:** Novoloaca2024-mq p.4, p.6–8; Pai2019-ba p.4-5, p.7-9
