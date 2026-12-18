# Tanvir2024-oq

Tanvir, R.B.; Islam, M.M.; Sobhan, M.; Luo, D.; Mondal, A.M. MOGAT: A Multi-Omics Integration Framework Using Graph Attention Networks for Cancer Subtype Prediction. Int. J. Mol. Sci. 2024, 25(5), 2788.
DOI: 10.3390/ijms25052788
Paperpile citekey: Tanvir2024-oq
Published 28 Feb 2024; open access CC BY 4.0. 16 pages.

## Abstract

Accurate cancer subtype prediction is crucial for personalized medicine. Integrating multiomics data represents a viable approach to comprehending the intricate pathophysiology of complex diseases like cancer. Conventional machine learning techniques are not ideal for analyzing the complex interrelationships among different categories of omics data. Numerous models have been suggested using graph-based learning to uncover veiled representations and network formations unique to distinct types of omics data to heighten predictions regarding cancers and characterize patients' profiles, amongst other applications aimed at improving disease management in medical research. The existing graph-based state-of-the-art multi-omics integration approaches for cancer subtype prediction, MOGONET, and SUPREME, use a graph convolutional network (GCN), which fails to consider the level of importance of neighboring nodes on a particular node. To address this gap, we hypothesize that paying attention to each neighbor or providing appropriate weights to neighbors based on their importance might improve the cancer subtype prediction. The natural choice to determine the importance of each neighbor of a node in a graph is to explore the graph attention network (GAT). Here, we propose MOGAT, a novel multi-omics integration approach, leveraging GAT models that incorporate graph-based learning with an attention mechanism. MOGAT utilizes a multi-head attention mechanism to extract appropriate information for a specific sample by assigning unique attention coefficients to neighboring samples. Based on our knowledge, our group is the first to explore GAT in multi-omics integration for cancer subtype prediction. To evaluate the performance of MOGAT in predicting cancer subtypes, we explored two sets of breast cancer data from TCGA and METABRIC. Our proposed approach, MOGAT, outperforms MOGONET by 32% to 46% and SUPREME by 2% to 16% in cancer subtype prediction in different scenarios, supporting our hypothesis. Our results also showed that GAT embeddings provide a better prognosis in differentiating the high-risk group from the low-risk group than raw features.

## Relevance

Reference implementation of a GAT patient-similarity-graph classifier for supervised multi-omic subtyping. Gives graph construction, preprocessing and hyperparameters. Evidence limited to large cohorts (n=920/1372) and GNN-only comparators, so it does not say whether a GNN suits n~100s cohorts.

## Code/data availability

Code + training data: https://github.com/MezbahJUCSE39/MOGAT (PyTorch + torch-geometric 2.1.0.post1; scripts mogat1.py, mogat2.py, lib/module2.py; no license file seen). Supplementary: https://www.mdpi.com/article/10.3390/ijms25052788/s1 (not read). Raw data: TCGA-BRCA via GDC portal; METABRIC via cBioPortal.
Repo deviates from paper: heads=1, raw features appended to embeddings, test set apparently used as validation for early stopping (see atoms `mogat_implementation`).

PDF: Paperpile reference id b7230b57-5131-00fc-bf9e-31452deec155 (full text read via get_text_content); local `pdfs/Tanvir et al. 2024 - MOGAT - A multi-omics integration framework using graph attention networks for cancer subtype prediction.pdf`
