---
citekey: Ritchie2015-qv
---

# limma powers differential expression analyses for RNA-sequencing and microarray studies

Ritchie ME, Phipson B, Wu D, Hu Y, Law CW, Shi W, Smyth GK. (2015). *Nucleic Acids Research* 43(7):e47.
DOI: 10.1093/nar/gkv007
Paperpile citekey: Ritchie2015-qv

## Abstract (verbatim)
limma is an R/Bioconductor software package that provides an integrated solution for analysing data from gene expression experiments. It contains rich features for handling complex experimental designs and for information borrowing to overcome the problem of small sample sizes. Over the past decade, limma has been a popular choice for gene discovery through differential expression analyses of microarray and high-throughput PCR data. The package contains particularly strong facilities for reading, normalizing and exploring such data. Recently, the capabilities of limma have been significantly expanded in two important directions. First, the package can now perform both differential expression and differential splicing analyses of RNA sequencing (RNAseq) data. All the downstream analysis tools previously restricted to microarray data are now available for RNA-seq as well. These capabilities allow users to analyse both RNA-seq and microarray data with very similar pipelines. Second, the package is now able to go past the traditional gene-wise expression analyses in a variety of ways, analysing expression profiles in terms of co-regulated sets of genes or in terms of higher-order expression signatures. This provides enhanced possibilities for biological interpretation of gene expression differences. This article reviews the philosophy and design of the limma package, summarizing both new and historical features, with an emphasis on recent enhancements and features that have not been previously described.

## Relevance
Reference for per-omic univariate DE/association (feature-wise linear models + empirical Bayes) as baseline, pre-filter and feature-level input to footprint/COSMOS in multi-omic pipelines.
Covers design/contrast setup, weights, blocking, voom for RNA-seq, gene set tests (camera/roast/romer); applied also to proteomics, NMR, methylation.

## Code / data availability
limma on Bioconductor (http://www.bioconductor.org); user guide via limmaUsersGuide(); support https://support.bioconductor.org. WEHI MSigDB R collections: http://bioinf.wehi.edu.au/software/MSigDB. Example data: GEO GSE2593, GSE52870; Pickrell et al. RNA-seq.

PDF: Paperpile reference id f6014494-11fc-43be-8718-bb6ea31597bd (full text read via get_text_content); local `pdfs/Ritchie et al. 2015 - limma powers differential expression analyses for RNA-sequencing and microarray studies.pdf`
