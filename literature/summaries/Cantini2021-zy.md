# Cantini2021-zy

Cantini L, Zakeri P, Hernandez C, Naldi A, Thieffry D, Remy E, Baudot A. Benchmarking joint multi-omics dimensionality reduction approaches for the study of cancer. *Nature Communications* 12, 124 (2021).
DOI: 10.1038/s41467-020-20430-7
Paperpile citekey: Cantini2021-zy

## Abstract (verbatim)
High-dimensional multi-omics data are now standard in biology. They can greatly enhance our understanding of biological systems when effectively integrated. To achieve proper integration, joint Dimensionality Reduction (jDR) methods are among the most efficient approaches. However, several jDR methods are available, urging the need for a comprehensive benchmark with practical guidelines. We perform a systematic evaluation of nine representative jDR methods using three complementary benchmarks. First, we evaluate their performances in retrieving ground-truth sample clustering from simulated multi-omics datasets. Second, we use TCGA cancer data to assess their strengths in predicting survival, clinical annotations and known pathways/biological processes. Finally, we assess their classification of multi-omics single-cell data. From these in-depth comparisons, we observe that intNMF performs best in clustering, while MCIA offers an effective behavior across many contexts. The code developed for this benchmark study is implemented in a Jupyter notebook—multi-omics mix (momix)—to foster reproducibility, and support users and future developers.

## Relevance
Main benchmark of unsupervised joint dimensionality reduction methods (iCluster, intNMF, JIVE, MCIA, MOFA, MSFA, RGCCA, scikit-fusion, tICA). It recommends a method per question: clustering → intNMF; clinical/survival factors → MCIA, JIVE, MOFA, RGCCA; pathways → tICA, MCIA; versatile → MCIA.
It also provides a reusable label-free factor evaluation protocol (consensus k-means + JI/ARI, Cox, Kruskal-Wallis/Wilcoxon, selectivity, fgsea).

## Code / data availability
- Code: https://github.com/ComputationalSystemsBiology/momix-notebook (Zenodo 10.5281/zenodo.4194102); conda env https://anaconda.org/lcantini/momix
- TCGA data: http://acgt.cs.tau.ac.il/multi_omic_benchmark/download.html
- Single-cell data: data/ folder of the momix repo
- Simulated data: R package InterSIM 2.2
- Package versions: iCluster 2.1, intNMF 1.2, r.jive 2.1, omicade4 1.3, MOFA 1, MSFA 1, RGCCA 2.1.2, InterSIM 2.2, fgsea 1.16; scikit-fusion 1 (Python)

PDF: Paperpile reference id 06abff4e-9ea2-4d01-a9a8-137bac534f2a (full text read via get_text_content); local `pdfs/Cantini et al. 2021 - Benchmarking joint multi-omics dimensionality reduction approaches for the study of cancer.pdf`
