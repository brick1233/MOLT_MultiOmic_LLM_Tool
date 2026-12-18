---
citekey: Ghaemi2019-nb
---

# Ghaemi2019-nb

Ghaemi MS, DiGiulio DB, Contrepois K, Callahan B, Ngo TTM, Lee-McMullen B, Lehallier B, Robaczewska A, Mcilwain D, Rosenberg-Hasson Y, Wong RJ, Quaintance C, Culos A, Stanley N, Tanada A, Tsai A, Gaudilliere D, Ganio E, Han X, Ando K, McNeil L, Tingle M, Wise P, Maric I, Sirota M, Wyss-Coray T, Winn VD, Druzin ML, Gibbs R, Darmstadt GL, Lewis DB, Partovi Nia V, Agard B, Tibshirani R, Nolan G, Snyder MP, Relman DA, Quake SR, Shaw GM, Stevenson DK, Angst MS, Gaudilliere B, Aghaeepour N. Multiomics modeling of the immunome, transcriptome, microbiome, proteome and metabolome adaptations during human pregnancy. Bioinformatics. 2019;35(1):95-103.

- DOI: 10.1093/bioinformatics/bty537
- Paperpile citekey: Ghaemi2019-nb

## Abstract (verbatim)

Motivation: Multiple biological clocks govern a healthy pregnancy. These biological mechanisms produce immunologic, metabolomic, proteomic, genomic and microbiomic adaptations during the course of pregnancy. Modeling the chronology of these adaptations during full-term pregnancy provides the frameworks for future studies examining deviations implicated in pregnancy-related pathologies including preterm birth and preeclampsia.
Results: We performed a multiomics analysis of 51 samples from 17 pregnant women, delivering at term. The datasets included measurements from the immunome, transcriptome, microbiome, proteome and metabolome of samples obtained simultaneously from the same patients. Multivariate predictive modeling using the Elastic Net (EN) algorithm was used to measure the ability of each dataset to predict gestational age. Using stacked generalization, these datasets were combined into a single model. This model not only significantly increased predictive power by combining all datasets, but also revealed novel interactions between different biological modalities. Future work includes expansion of the cohort to preterm-enriched populations and in vivo analysis of immune-modulating interventions based on the mechanisms identified.
Availability and implementation: Datasets and scripts for reproduction of results are available through: https://nalab.stanford.edu/multiomics-pregnancy/.

## Relevance

Applied reference for per-block elastic net + EN stacked generalization (late integration) with leave-one-subject-out two-layer CV on repeated-measures, small-n multi-omic cohort; continuous outcome.
Transferable: grouped/synchronized nested CV, block ablation, bootstrap feature reduction, missForest imputation, concatenation-bias rationale.

## Code / data

Datasets and scripts: https://nalab.stanford.edu/multiomics-pregnancy/ (language not stated in paper). Supplementary data at Bioinformatics online (not attached).

PDF: Paperpile reference id e34c51e6-d61e-4e8a-bf2b-63b288f7cbe8 (full text read via get_text_content); local `pdfs/Ghaemi et al. 2019 - Multiomics modeling of the immunome, transcriptome, microbiome, proteome and metabolome adaptations during human pregnancy.pdf`
