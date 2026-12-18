# Leng2022-ql

Leng D, Zheng L, Wen Y, Zhang Y, Wu L, Wang J, Wang M, Zhang Z, He S, Bo X. A benchmark study of deep learning-based multi-omics data fusion methods for cancer. Genome Biology. 2022;23:171.
DOI: 10.1186/s13059-022-02739-2
Paperpile citekey: Leng2022-ql

## Abstract (verbatim)
Background: A fused method using a combination of multi-omics data enables a comprehensive study of complex biological processes and highlights the interrelationship of relevant biomolecules and their functions. Driven by high-throughput sequencing technologies, several promising deep learning methods have been proposed for fusing multi-omics data generated from a large number of samples. Results: In this study, 16 representative deep learning methods are comprehensively evaluated on simulated, single-cell, and cancer multi-omics datasets. For each of the datasets, two tasks are designed: classification and clustering. The classification performance is evaluated by using three benchmarking metrics including accuracy, F1 macro, and F1 weighted. Meanwhile, the clustering performance is evaluated by using four benchmarking metrics including the Jaccard index (JI), C-index, silhouette score, and Davies Bouldin score. For the cancer multi-omics datasets, the methods' strength in capturing the association of multi-omics dimensionality reduction results with survival and clinical annotations is further evaluated. The benchmarking results indicate that moGAT achieves the best classification performance. Meanwhile, efmmdVAE, efVAE, and lfmmdVAE show the most promising performance across all complementary contexts in clustering tasks. Conclusions: Our benchmarking results not only provide a reference for biomedical researchers to choose appropriate deep learning-based multi-omics data fusion methods, but also suggest the future directions for the development of more effective multi-omics data fusion methods. The deep learning frameworks are available at https://github.com/zhenglinyi/DL-mo.

## Relevance
Gives deep-learning-only verdicts: GNN (moGAT/MOGONET) for classification, MMD-VAE/VAE for embedding clustering. Also shows small-n collapse (n=59) and GNN instability under subsampling.
Also a reusable protocol for evaluating embeddings (JI, C-index, silhouette, DB, per-dim Cox, selectivity, unified rank score) and the InterSIM R simulator. Has no classical baseline.

## Code / data availability
- Code + single-cell data: https://github.com/zhenglinyi/DL-mo (Zenodo DOI 10.5281/zenodo.6876344). Python 3.7, TensorFlow 1.15.0, scikit-learn 0.20.0, Jupyter 1.0.0, R 3.5.1.
- Simulated data: R package InterSIM.
- Cancer clustering benchmark: http://acgt.cs.tau.ac.il/multi_omic_benchmark/download.html (Rappoport & Shamir 2018).

PDF: Paperpile reference id 52b37b6b-3238-4119-b48a-c48d89643c90 (full text read via get_text_content); local `pdfs/Leng et al. 2022 - A benchmark study of deep learning-based multi-omics data fusion methods for cancer.pdf`
