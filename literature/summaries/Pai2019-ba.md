---
citekey: Pai2019-ba
---
# netDx: interpretable patient classification using integrated patient similarity networks

Pai S, Hui S, Isserlin R, Shah MA, Kaka H, Bader GD (2019). netDx: interpretable patient classification using integrated patient similarity networks. *Molecular Systems Biology* 15: e8497.
DOI: 10.15252/msb.20188497
Paperpile citekey: Pai2019-ba

## Abstract
Patient classification has widespread biomedical and clinical applications, including diagnosis, prognosis, and treatment response prediction. A clinically useful prediction algorithm should be accurate, generalizable, be able to integrate diverse data types, and handle sparse data. A clinical predictor based on genomic data needs to be interpretable to drive hypothesis-driven research into new treatments. We describe netDx, a novel supervised patient classification framework based on patient similarity networks, which meets these criteria. In a cancer survival benchmark dataset integrating up to six data types in four cancer types, netDx significantly outperforms most other machine-learning approaches across most cancer types. Compared to traditional machine-learning-based patient classifiers, netDx results are more interpretable, visualizing the decision boundary in the context of patient similarity space. When patient similarity is defined by pathway-level gene expression, netDx identifies biological pathways important for outcome prediction, as demonstrated in breast cancer and asthma. netDx can serve as a patient classifier and as a tool for discovery of biological features characteristic of disease. We provide a free software implementation of netDx with automation workflows.

## Relevance
Primary method paper for netDx (supervised patient-similarity-network classifier, GeneMANIA feature selection, pathway-level PSNs); source for netdx_* atoms.
Gives sparsification/similarity tuning, resampling design and DIABLO comparison relevant to supervised multi-omic classification choice.

## Code / data
- R package: https://github.com/BaderLab/netDx ; http://netdx.org (Bioconductor netDx; removed from Bioconductor with release 3.22)
- Docker image reproducing paper: https://doi.org/10.5281/zenodo.2558452
- Data: TCGA PanCancer Survival benchmark (Synapse syn1710282); TCGA BRCA 2012; GEO GSE40732 (asthma)
- Pathways: http://download.baderlab.org/EM_Genesets/February_01_2018/Human/symbol/Human_AllPathways_February_01_2018_symbol.gmt

PDF: Paperpile reference id bc7f2a65-2935-4a4b-b848-3df6ec216b4b (full text read via get_text_content); local `pdfs/Pai et al. 2019 - netDx - interpretable patient classification using integrated patient similarity networks.pdf`
