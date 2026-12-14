---
name: multiomics_filter_log_zscore_pipeline
description: Per-layer filter (abundance / >50% missing) → log2 → per-feature z-score pipeline feeding MOFA + DIABLO; 50% missingness threshold is a guideline — keep informative (group-concentrated, MNAR) missingness
metadata:
  type: stat-fact
---

Order (Anagho protocol steps 2 → 3 → 4), each layer separately:
1. Filter:
   - RNA: remove genes with <0.2 CPM in >50% of samples.
   - Proteins: remove >50% missing across samples.
   - Metabolites: remove >50% missing across samples.
2. log2: RNA log2(CPM + 1); proteins log2(LFQ); metabolites log2(peak intensity). (No pseudocount for LFQ/peaks — zeros must be NA beforehand.)
3. z-score each feature: (value − mean)/SD across all samples → mean 0, SD 1, every layer. Purpose: comparable scales across layers. Limits → [[feature_scaling_and_block_size]].
- Same z-scored matrices feed MOFA and DIABLO ([[unsupervised_then_supervised_workflow]]).
- No batch-correction step in main pipeline → [[batch_and_confounder_adjustment]].
- Optional extra top-variance filter if MOFA struggles → [[mofa_implementation]] (troubleshooting); Novoloaca size → [[supervised_integration_preprocessing]].
- Impute/z-score order caveat → [[feature_scaling_and_block_size]].

Missingness-filter caveat:
- 50% threshold = guideline, not rule. Check pattern: MAR vs not. Missingness concentrated in specific biological groups can be informative (feature absent/below detection in one condition) → don't remove such features. Especially important in small datasets, where a global % cut can delete group-specific signal.
- Practical (inference, not stated procedure): compute missingness per feature per group before filtering; threshold within-group, or keep features fully observed in ≥1 group if biologically plausible.
- Home of the >50% feature filter; DIABLO troubleshooting applies same cut, features before samples → [[diablo_missing_data_imputation]]. Per-layer <20%/>30% method-choice thresholds → [[missing_data_method_choice]].
- Per-omic limma DE: do NOT feed the log2(CPM + 1) matrix above to voom — voom takes raw counts / DGEList → [[limma_implementation]].

**Source:** Anagho-Mattanovich2026-ju p.6, p.8; Ritchie2015-qv p.5-6
