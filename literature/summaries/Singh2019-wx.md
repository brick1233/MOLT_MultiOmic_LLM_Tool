# Singh2019-wx

Singh A, Shannon CP, Gautier B, Rohart F, Vacher M, Tebbutt SJ, Le Cao K-A. DIABLO: an integrative approach for identifying key molecular drivers from multi-omics assays. Bioinformatics. 2019;35(17):3055-3062. Advance Access 18 January 2019.
DOI: 10.1093/bioinformatics/bty1054
Paperpile citekey: Singh2019-wx
Supplement: 37-page PDF (Paperpile file_id d901bf80-eccc-4944-8269-d1a81e7127df)

## Abstract

Motivation: In the continuously expanding omics era, novel computational and statistical strategies are needed for data integration and identification of biomarkers and molecular signatures. We present Data Integration Analysis for Biomarker discovery using Latent cOmponents (DIABLO), a multi-omics integrative method that seeks for common information across different data types through the selection of a subset of molecular features, while discriminating between multiple phenotypic groups.

Results: Using simulations and benchmark multi-omics studies, we show that DIABLO identifies features with superior biological relevance compared with existing unsupervised integrative methods, while achieving predictive performance comparable to state-of-the-art supervised approaches. DIABLO is versatile, allowing for modular-based analyses and cross-over study designs. In two case studies, DIABLO identified both known and novel multi-omics biomarkers consisting of mRNAs, miRNAs, CpGs, proteins and metabolites.

Availability and implementation: DIABLO is implemented in the mixOmics R Bioconductor package with functions for parameters' choice and visualization to assist in the interpretation of the integrative analyses, along with tutorials on http://mixomics.org and in our Bioconductor vignette.

Contact: kimanh.lecao@unimelb.edu.au

Supplementary information: Supplementary data are available at Bioinformatics online.

## Relevance

Primary method paper for DIABLO (supervised multi-block sPLS-DA in mixOmics): objective, design matrix tradeoff, tuning, prediction voting, benchmarks.
Direct guide for the tool's DIABLO pipelines: design choice (null/full/0.1), keepX/ncomp tuning, multilevel option, evaluation via BER/AUC.

## Code/data availability

- Package: mixOmics (R, Bioconductor); paper used mixOmics v6.3.0 for tuning; glmnet v2.0-13 for enet comparators; r.jive for JIVE; MOFA defaults.
- Tutorials: http://mixomics.org and mixOmics Bioconductor vignette (as stated in paper).
- Supplement: parameter settings per method (ncomp, keepX, design, scheme, mode, init, tol, max.iter), no R code.
- Data: benchmark cancer sets from http://compbio.cs.toronto.edu/SNF/SNF/Software.html (Wang 2014); TCGA BRCA level 3 (2015_11_01) from firebrowse.org; asthma microarray GSE40240; metabolites by Metabolon.

PDF: Paperpile reference id 92e2f7c4-8a39-090b-bd7d-cd24bdccdd1e (full text read via get_text_content); local `pdfs/Singh et al. 2019 - DIABLO - an integrative approach for identifying key molecular drivers from multi-omics assays.pdf`
