---
citekey: Song2020-wr
---

# A review of integrative imputation for multi-omics datasets

**Citation:** Song M, Greenbaum J, Luttrell J IV, Zhou W, Wu C, Shen H, Gong P, Zhang C, Deng H-W (2020). A Review of Integrative Imputation for Multi-Omics Datasets. *Frontiers in Genetics* 11:570255.
**DOI:** 10.3389/fgene.2020.570255
**Paperpile citekey:** Song2020-wr

## Abstract (verbatim)
Multi-omics studies, which explore the interactions between multiple types of biological factors, have significant advantages over single-omics analysis for their ability to provide a more holistic view of biological processes, uncover the causal and functional mechanisms for complex diseases, and facilitate new discoveries in precision medicine. However, omics datasets often contain missing values, and in multi-omics study designs it is common for individuals to be represented for some omics layers but not all. Since most statistical analyses cannot be applied directly to the incomplete datasets, imputation is typically performed to infer the missing values. Integrative imputation techniques which make use of the correlations and shared information among multiomics datasets are expected to outperform approaches that rely on single-omics information alone, resulting in more accurate results for the subsequent downstream analyses. In this review, we provide an overview of the currently available imputation methods for handling missing values in bioinformatics data with an emphasis on multiomics imputation. In addition, we also provide a perspective on how deep learning methods might be developed for the integrative imputation of multi-omics datasets.

## Relevance
Covers missing-data preprocessing: single-omic imputation types (bulk expression, LC-MS proteomics LOD/local/global, genotype) and cross-omic imputation families (regression/TWAS, transfer learning, multi-view MF incl. MOFA, MI-MFA).
Gives a rule on sample overlap and the requirements for benchmarking imputation. It is a narrative review with no new benchmark of its own.

## Code / data availability
Review article. The paper gives no repository or data URLs and no R calls. R mappings in memory atoms come from package sources (imputeLCMD, pcaMethods, missMDA).

PDF: Paperpile reference id e266d458-11a1-4394-86a9-c5d46235c0ed (full text read via get_text_content); local `pdfs/Song et al. 2020 - A review of integrative imputation for multi-omics datasets.pdf`
