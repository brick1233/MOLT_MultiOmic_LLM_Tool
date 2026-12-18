---
citekey: Argelaguet2018-to
---

# Argelaguet R, Velten B, Arnol D, Dietrich S, Zenz T, Marioni JC, Buettner F, Huber W, Stegle O (2018). Multi-Omics Factor Analysis—a framework for unsupervised integration of multi-omics data sets. Molecular Systems Biology 14: e8124.

- DOI: 10.15252/msb.20178124
- Paperpile citekey: Argelaguet2018-to
- Licence: CC BY 4.0

## Abstract (verbatim)
Multi-omics studies promise the improved characterization of biological processes across molecular layers. However, methods for the unsupervised integration of the resulting heterogeneous data sets are lacking. We present Multi-Omics Factor Analysis (MOFA), a computational method for discovering the principal sources of variation in multi-omics data sets. MOFA infers a set of (hidden) factors that capture biological and technical sources of variability. It disentangles axes of heterogeneity that are shared across multiple modalities and those specific to individual data modalities. The learnt factors enable a variety of downstream analyses, including identification of sample subgroups, data imputation and the detection of outlier samples. We applied MOFA to a cohort of 200 patient samples of chronic lymphocytic leukaemia, profiled for somatic mutations, RNA expression, DNA methylation and ex vivo drug responses. MOFA identified major dimensions of disease heterogeneity, including immunoglobulin heavy-chain variable region status, trisomy of chromosome 12 and previously underappreciated drivers, such as response to oxidative stress. In a second application, we used MOFA to analyse single-cell multi-omics data, identifying coordinated transcriptional and epigenetic changes along cell differentiation.

## Relevance
Primary MOFA method paper: model and priors, noise models, inference/restarts, factor selection, downstream analyses (enrichment, clustering, imputation, outlier detection, survival prediction).
Bulk clinical cohort (N = 200, partially missing views), close to the tool's target setting. The original v1 software (MOFAtools) is superseded by MOFA2.

## Code / data availability
- Software (MOFA v1, R + Python): https://github.com/bioFAM/MOFA (current successor: Bioconductor MOFA2)
- Analysis code: https://github.com/bioFAM/MOFA_analysis
- CLL data: EGA EGAS00001001746; R data tables http://pace.embl.de/
- scMT data: GEO GSE74535

PDF: Paperpile reference id 9f1aadb2-acb1-4d61-ac29-8a4ac0f8a644 (full text read via get_text_content); local `pdfs/Argelaguet et al. 2018 - Multi-Omics Factor Analysis-a framework for unsupervised integration of multi-omics data sets.pdf`
