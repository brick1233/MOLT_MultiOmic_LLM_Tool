---
name: multiomics_input_requirements
description: Input prerequisites for matched multi-omic integration — same samples + identical IDs, same resolution (pseudo-bulk scRNA), per-layer QC, per-layer source formats, ID types for enrichment
metadata:
  type: stat-fact
---

- Matched, pre-processed datasets from same biological samples; per-layer QC done before integration. Most classical methods require matched samples (vertical setting, [[vertical_horizontal_diagonal_mosaic_integration]]) → match/intersect samples first.
- All blocks use identical sample identifiers.
- All blocks same level (bulk/sample OR single-cell). scRNA-seq → pseudo-bulk (sum or average counts) to match bulk proteomics/metabolomics.
- Per-layer source formats (Anagho protocol): RNA-seq read counts (e.g. nf-core/rnaseq) → edgeR CPM; proteomics MaxQuant (or similar) LFQ intensities; metabolomics peak intensities, GC-MS + LC-MS merged if applicable. Initial matrices features × samples (orientation → [[mofa_diablo_matrix_orientation]]).
- Targeted and untargeted metabolomics both usable for integration; only identified metabolites with valid IDs usable for enrichment.
- ID types irrelevant for integration itself, must match enrichment database. Genes/proteins: SYMBOL, ENTREZID, UNIPROT, ENSEMBL, REFSEQ. Metabolites: HMDB, KEGG, CAS, DTXCID, DTXSID, SID, CID, ChEBI, DrugBank.
- Family-specific data demands (non-negativity, Gaussian, counts) → [[preprocessing_requirements_by_family]].

**Source:** Anagho-Mattanovich2026-ju p.4–5; Baiao2025-kl p.2-4
