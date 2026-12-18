# Baião et al. 2025 — technical review of multi-omics integration methods

Baião AR, Cai Z, Poulos RC, Robinson PJ, Reddel RR, Zhong Q, Vinga S, Gonçalves E. A technical review of multi-omics data integration methods: from classical statistical to deep generative approaches. *Brief. Bioinform.* 2025;26(4):bbaf355.

- DOI: 10.1093/bib/bbaf355
- Paperpile citekey: Baiao2025-kl
- 18 pages; Open Access (CC BY 4.0)

## Abstract
The rapid advancement of high-throughput sequencing and other assay technologies has resulted in the generation of large and complex multi-omics datasets, offering unprecedented opportunities for advancing precision medicine. However, multi-omics data integration remains challenging due to the high-dimensionality, heterogeneity, and frequency of missing values across data types. Computational methods leveraging statistical and machine learning approaches have been developed to address these issues and uncover complex biological patterns, improving our understanding of disease mechanisms. Here, we comprehensively review state-of-the-art multi-omics integration methods with a focus on deep generative models, particularly variational autoencoders (VAEs) that have been widely used for data imputation, augmentation, and batch effect correction. We explore the technical aspects of VAE loss functions and regularisation techniques, including adversarial training, disentanglement, and contrastive learning. Moreover, we highlight recent advancements in foundation models and multimodal data integration, outlining future directions in precision medicine research.

## Relevance
Broadest method-family map: CCA/PLS/DIABLO, JIVE/NMF/LIGER/UINMF, iCluster/MOFA, MKL, SNF/NEMO, FFNN/GNN/AE, VAE loss variants, foundation models; Table 1 strengths/limits per family.
Main value = statistical framework (objectives, VAE loss terms, MoE/PoE, MMD, adversarial, contrastive, disentanglement) + integration-type taxonomy (vertical/horizontal/diagonal/mosaic). No code/function-level detail.

## Code/data availability
Review; no new data or code ("No new data were generated or analyzed in this review"). No supplementary files listed. Only software pointers in text: MultiVI in scvi-tools; web-rMKL web server. Package/function pointers in atoms marked "pkg pointer not from source" come from general knowledge, not this paper.

PDF: Paperpile reference id 138575f3-40be-0857-a5d6-66a88ccdb9d4 (full text read via get_text_content); local `pdfs/Baião et al. 2025 - A technical review of multi-omics data integration methods - from classical statistical to deep generative approaches.pdf`
