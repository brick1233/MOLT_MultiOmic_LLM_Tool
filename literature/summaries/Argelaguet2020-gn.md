---
citekey: Argelaguet2020-gn
---

# Argelaguet2020-gn

Argelaguet R, Arnol D, Bredikhin D, Deloro Y, Velten B, Marioni JC, Stegle O. MOFA+: a statistical framework for comprehensive integration of multi-modal single-cell data. Genome Biology. 2020;21:111.

- DOI: 10.1186/s13059-020-02015-1
- Paperpile citekey: Argelaguet2020-gn

## Abstract (verbatim)

Technological advances have enabled the profiling of multiple molecular layers at single-cell resolution, assaying cells from multiple samples or conditions. Consequently, there is a growing need for computational strategies to analyze data from complex experimental designs that include multiple data modalities and multiple groups of samples. We present Multi-Omics Factor Analysis v2 (MOFA+), a statistical framework for the comprehensive and scalable integration of single-cell multi-modal data. MOFA+ reconstructs a low-dimensional representation of the data using computationally efficient variational inference and supports flexible sparsity constraints, allowing to jointly model variation across multiple sample groups and data modalities.

## Relevance

Primary MOFA+/MOFA2 method paper. Covers the multi-group model (group-wise ARD on factors), stochastic VI and its hyperparameters, the variance-decomposition formula, and guidelines on choosing the number of factors, preprocessing, feature imbalance, groups and views, plus weight-based gene set enrichment.
Transferable to bulk cohorts through the groups (sites/batches/conditions) and preprocessing guidance. SVI and GPU features are irrelevant at n ~100s.

## Code / data availability

- MOFA+ R and Python packages (LGPL-3.0): https://github.com/bioFAM/MOFA2 ; release archived at https://doi.org/10.5281/zenodo.3735162
- Data: GEO GSE87038, GSE97179, GSE121708
- Supplementary files (Supp Figs S1-S21, Supp Methods, Table S1 comparing factor models) were not read

PDF: Paperpile reference id 4aa28672-9a2c-4569-8878-99e8e8460cca (full text read via get_text_content); local `pdfs/Argelaguet et al. 2020 - MOFA+ - a statistical framework for comprehensive integration of multi-modal single-cell data.pdf`
