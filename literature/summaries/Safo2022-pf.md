---
citekey: Safo2022-pf
---

# Sparse linear discriminant analysis for multiview structured data

Safo SE, Min EJ, Haine L. Sparse linear discriminant analysis for multiview structured data. *Biometrics*. 2022;78(2):612–623.

- DOI: 10.1111/biom.13458
- Paperpile citekey: Safo2022-pf
- Paperpile reference id: e282d44a-7447-4617-af5a-f55c1214dff2

## Abstract (verbatim)

Classification methods that leverage the strengths of data from multiple sources (multiview data) simultaneously have enormous potential to yield more powerful findings than two-step methods: association followed by classification. We propose two methods, sparse integrative discriminant analysis (SIDA), and SIDA with incorporation of network information (SIDANet), for joint association and classification studies. The methods consider the overall association between multiview data, and the separation within each view in choosing discriminant vectors that are associated and optimally separate subjects into different classes. SIDANet is among the first methods to incorporate prior structural information in joint association and classification studies. It uses the normalized Laplacian of a graph to smooth coefficients of predictor variables, thus encouraging selection of predictors that are connected. We demonstrate the effectiveness of our methods on a set of synthetic datasets and explore their use in identifying potential nontraditional risk factors that discriminate healthy patients at low versus high risk for developing atherosclerosis cardiovascular disease in 10 years. Our findings underscore the benefit of joint association and classification methods if the goal is to correlate multiview data and to perform classification.

## Relevance

Original SIDA/SIDANet paper: a supervised sparse LDA+CCA hybrid with an unpenalized covariate view and a network-Laplacian prior. R package with CV tuning. Relevant to supervised multi-omic biomarker panels in clinical cohorts of ~100s of samples.
Adds objective limits (rho=1 → LDA, rho=0 → CCA), the Dantzig-type sparse formulation, a random-search tuning workflow, RV-based association scoring, and a test of omic risk-score added value.

## Code / data availability

- Matlab and R code: https://github.com/lasandrall/SIDA (R package SIDA 1.0, not on CRAN)
- Data: Emory Predictive Health Institute (PHI), on request (http://predictivehealth.emory.edu/research/resources.html)
- Supporting Information (multi-view extension, Algorithm 1, classification rule, random vs grid search) on the Biometrics/Wiley site; not read

PDF: Paperpile reference id e282d44a-7447-4617-af5a-f55c1214dff2 (full text read via get_text_content); local `pdfs/Safo et al. 2022 - Sparse linear discriminant analysis for multiview structured data.pdf`
