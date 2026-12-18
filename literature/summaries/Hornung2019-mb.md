---
citekey: Hornung2019-mb
---
# Block Forests: random forests for blocks of clinical and omics covariate data

Hornung R, Wright MN. Block Forests: random forests for blocks of clinical and omics covariate data. *BMC Bioinformatics* 2019;20:358.
DOI: 10.1186/s12859-019-2942-y
Paperpile citekey: Hornung2019-mb

## Abstract
Background: In the last years more and more multi-omics data are becoming available, that is, data featuring measurements of several types of omics data for each patient. Using multi-omics data as covariate data in outcome prediction is both promising and challenging due to the complex structure of such data. Random forest is a prediction method known for its ability to render complex dependency patterns between the outcome and the covariates. Against this background we developed five candidate random forest variants tailored to multi-omics covariate data. These variants modify the split point selection of random forest to incorporate the block structure of multi-omics data and can be applied to any outcome type for which a random forest variant exists, such as categorical, continuous and survival outcomes. Using 20 publicly available multi-omics data sets with survival outcome we compared the prediction performances of the block forest variants with alternatives. We also considered the common special case of having clinical covariates and measurements of a single omics data type available.
Results: We identify one variant termed "block forest" that outperformed all other approaches in the comparison study. In particular, it performed significantly better than standard random survival forest (adjusted p-value: 0.027). The two best performing variants have in common that the block choice is randomized in the split point selection procedure. In the case of having clinical covariates and a single omics data type available, the improvements of the variants over random survival forest were larger than in the case of the multi-omics data. The degrees of improvements over random survival forest varied strongly across data sets. Moreover, considering all clinical covariates mandatorily improved the performance. This result should however be interpreted with caution, because the level of predictive information contained in clinical covariates depends on the specific application.
Conclusions: The new prediction method block forest for multi-omics data can significantly improve the prediction performance of random forest and outperformed alternatives in the comparison. Block forest is particularly effective for the special case of using clinical covariates in combination with measurements of a single omics data type.

## Relevance
Original BlockForest paper: defines the algorithm, its 4 sibling variants, OOB tuning, and R package defaults; corrects how memory describes block sampling.
Directly relevant for clinical + omics prediction (survival/classification) in bulk cohorts; supports prioritizing clinical covariates.

## Code / data
- R package blockForest: https://cran.r-project.org/package=blockForest ; GitHub https://github.com/bips-hb/blockForest (GPL-3; paper used v0.2.0).
- Analysis R code: Additional file 2 (Electronic Appendix). Data: TCGA (https://cancergenome.nih.gov/); pre-processed sets on request.

PDF: Paperpile reference id 5b87c2f2-ae32-4b4c-9a1c-b953d925d5ee (full text read via get_text_content); local `pdfs/Hornung and Wright 2019 - Block Forests - random forests for blocks of clinical and omics covariate data.pdf`
