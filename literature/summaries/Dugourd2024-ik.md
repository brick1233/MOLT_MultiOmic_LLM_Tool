---
citekey: Dugourd2024-ik
---

# Modeling causal signal propagation in multi-omic factor space with COSMOS

Dugourd A, Lafrenz P, Mañanes D, Paton V, Fallegger R, Kroger A-C, Turei D, Shtylla B, Saez-Rodriguez J. *bioRxiv* preprint, posted 19 July 2024. CC-BY 4.0.
DOI: 10.1101/2024.07.15.603538
Paperpile citekey: Dugourd2024-ik

## Abstract (verbatim)
Understanding complex diseases requires approaches that jointly analyze omic data across multiple biological layers, including signaling, gene regulation, and metabolism. Existing data-driven multi-omic analysis methods, such as multi-omic factor analysis (MOFA), can identify associations between molecular features and phenotypes, but they are not designed to integrate existing mechanistic molecular knowledge, which can provide further actionable insights. We introduce an approach that connects data-driven analysis of multi-omic data with systematic integration of mechanistic prior knowledge using COSMOS+ (Causal Oriented Search of Multi-Omics Space). We show how factor analysis' output can be used to estimate activities of transcription factors and kinases as well as ligand-receptor interactions, which in turn are integrated with network-level prior-knowledge to generate mechanistic hypotheses about paths connecting deregulated molecular features. Our approach offers an interpretable framework to generate actionable insights from multi-omic data particularly suited for high dimensional datasets such as patient cohorts.

## Relevance
Gives an R route from MOFA factor weights to mechanistic hypotheses (decoupleR TF/LR footprints, then MOON network scoring on the COSMOS PKN) without a case/control contrast or an ILP solver. Relevant for interpreting factors in cohorts; the demos are cell lines only.

## Code / data
- cosmosR package + NCI60 MOFA-COSMOS tutorials: https://saezlab.github.io/cosmosR/ (github.com/saezlab/cosmosR)
- Analysis scripts + data: https://github.com/saezlab/Factor_COSMOS
- Cytosig benchmark: https://github.com/saezlab/MOON_benchmark
- Python MOON: https://github.com/saezlab/networkcommons
- Data: NCI60 CellMiner (RNA-seq, SWATH proteomics, DTP metabolomics); Cytosig via FDC platform https://curate.ccr.cancer.gov/

PDF: Paperpile reference id 26ce357d-1a3d-4f5c-98e9-1ec8d8ab1470 (full text read via get_text_content); local `pdfs/Dugourd et al. 2024 - Modeling causal signal propagation in multi-omic factor space with COSMOS.pdf`
