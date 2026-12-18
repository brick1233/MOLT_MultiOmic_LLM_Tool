# Source: Dugourd2021-oo

Dugourd A, Kuppe C, Sciacovelli M, Gjerga E, Gabor A, Emdal KB, Vieira V, Bekker-Jensen DB, Kranz J, Bindels EMJ, Costa ASH, Sousa A, Beltrao P, Rocha M, Olsen JV, Frezza C, Kramann R, Saez-Rodriguez J (2021). Causal integration of multi-omics data with prior knowledge to generate mechanistic hypotheses. *Molecular Systems Biology* 17: e9730.

- DOI: 10.15252/msb.20209730
- Paperpile citekey: Dugourd2021-oo
- Pages: 17. License: CC BY 4.0.
- Supplementary (Appendix, Datasets EV1–EV5, Expanded View figs): not attached in Paperpile; not read.

## Abstract

Multi-omics datasets can provide molecular insights beyond the sum of individual omics. Various tools have been recently developed to integrate such datasets, but there are limited strategies to systematically extract mechanistic hypotheses from them. Here, we present COSMOS (Causal Oriented Search of Multi-Omics Space), a method that integrates phosphoproteomics, transcriptomics, and metabolomics datasets. COSMOS combines extensive prior knowledge of signaling, metabolic, and gene regulatory networks with computational methods to estimate activities of transcription factors and kinases as well as network-level causal reasoning. COSMOS provides mechanistic hypotheses for experimental observations across multi-omics datasets. We applied COSMOS to a dataset comprising transcriptomics, phosphoproteomics, and metabolomics data from healthy and cancerous tissue from eleven clear cell renal cell carcinoma (ccRCC) patients. COSMOS was able to capture relevant crosstalks within and between multiple omics layers, such as known ccRCC drug targets. We expect that our freely available method will be broadly useful to extract mechanistic insights from multi-omics studies.

## Relevance

Reference method for knowledge-driven (causal, signed PKN + ILP) multi-omic integration, contrasting with statistical/latent-factor integration (MOFA, DIABLO, RGCCA).
For our data (plasma metabolomics + SomaScan proteomics, no transcriptomics/phospho): paper design is tissue bulk RNA + phospho + metabolomics; applicability to plasma is not addressed and would need adaptation.

## Code/data availability

- COSMOS R package: https://github.com/saezlab/COSMOS (paper); current repo https://github.com/saezlab/cosmosR, Bioconductor `cosmosR` (current docs: v1.22.0, Bioc 3.24; imports CARNIVAL, decoupleR).
- Analysis code: https://github.com/saezlab/COSMOS_MSB
- Processed data: https://github.com/saezlab/COSMOS_MSB/tree/main/data
- Phosphoproteomics raw: ProteomeXchange PXD018218
- Meta PKN: shipped in COSMOS R package (current docs: `data(meta_network)`; meta PKN license CC-BY-NC 4.0, code GPL-3).
- Solver in paper: IBM CPLEX 12.7.1.0; R 4.0.2.

PDF: Paperpile reference id c4699d24-281b-02a7-93dc-309266d21c30 (full text read via get_text_content); local `pdfs/Dugourd et al. 2021 - Causal integration of multi-omics data with prior knowledge to generate mechanistic hypotheses.pdf`
