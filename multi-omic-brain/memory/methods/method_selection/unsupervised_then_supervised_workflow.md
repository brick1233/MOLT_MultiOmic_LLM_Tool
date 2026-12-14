---
name: unsupervised_then_supervised_workflow
description: Combined pipeline — MOFA (label-free variance discovery) + DIABLO (condition discrimination) in parallel on same matched preprocessed blocks, both followed by pathway enrichment; protocol resources
metadata:
  type: stat-fact
---

Rationale: most studies run unsupervised OR supervised integration alone; protocol runs both on same data for complementary views.
- MOFA = hypothesis-free: "what are main axes of variation, which layers share them?" → [[mofa_use_case]].
- DIABLO = supervised: "which multi-omic features separate known groups, how do they correlate across layers?" → [[diablo_use_case]].
- Both outputs (factor weights / component-selected features) → pathway enrichment to link statistics to mechanism ([[factor_component_pathway_enrichment]]).

Ordered pipeline (same preprocessed blocks feed both):
1. Per-layer QC beforehand; matched samples, shared sample IDs ([[multiomics_input_requirements]]).
2. Filter → log2 → per-feature z-score ([[multiomics_filter_log_zscore_pipeline]]). Transpose for MOFA ([[mofa_diablo_matrix_orientation]]).
3. MOFA: create → configure (5 factors) → train → variance explained → weights → enrichment per factor ([[mofa_implementation]]).
4. DIABLO: define Y → design matrix → `tune.block.splsda` → `block.splsda` → plots → enrichment per component ([[diablo_implementation]]).
- No formal step links MOFA output into DIABLO (no factor-guided feature preselection); parallel runs, joint interpretation. Correlational only ([[multiomics_integration_limitations]]).
- Which method when missingness differs → [[missing_data_method_choice]].

Protocol resources (Anagho-Mattanovich2026-ju):
- R ≥4.0 (tested 4.2.2); Python ≥3.8 (tested 3.9.7). Package versions not specified. MOFA2/mixOmics install → method implementation atoms.
- Helpers: `install.packages(c("tidyverse","pheatmap","ggplot2"))`; `BiocManager::install(c("edgeR","limma","ComplexHeatmap"))`; multiGSEA (R) for enrichment; Python `pip install gseapy pandas numpy scipy matplotlib seaborn`.
- Docs: biofam.github.io/MOFA2 ; mixomics.org ; DIABLO tutorial https://mixomics.org/mixdiablo/
- Example data: https://github.com/mmattano/Multi_example_data (no analysis-code repo; code inline in protocol).
- Parent application: brown adipocyte thermogenic lipolysis, iScience 2025, DOI 10.1016/j.isci.2025.113382.

**Source:** Anagho-Mattanovich2026-ju p.3–8, p.12
