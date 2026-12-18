# Source

Anagho-Mattanovich M, Anagho-Mattanovich HA, Gao Q, Moritz T. (2026). Protocol for integrating and interpreting multi-omics data combining unsupervised and supervised data integrating approaches. *STAR Protocols* 7(2), 104534. Published June 19, 2026.

- DOI: 10.1016/j.xpro.2026.104534
- Paperpile citekey: `Anagho-Mattanovich2026-ju`
- PDF: 12 pages; p.1 = University of Copenhagen repository cover page; pp.2–12 = publisher's version of record (CC BY-NC-ND). Journal page n = PDF page − 2 (PDF p.3 = journal p.1). Atom page refs use PDF page numbers.
- Parent study: Anagho-Mattanovich et al. 2025, iScience 28, 113382 (brown adipocyte thermogenic lipolysis, transcriptomics + proteomics + metabolomics, time points).

## Abstract

Multi-omics integration combines data from transcriptomics, proteomics, and metabolomics to provide insights into biological systems. Here, we present a protocol for integrating and interpreting multi-omics data using unsupervised multi-omics factor analysis (MOFA), supervised projection-based integration (data integration analysis for biomarker discovery using latent components, DIABLO), along with general single-omics analysis techniques and visualizations. We describe steps for data preparation, model construction, and biological interpretation of multi-omics datasets. These approaches identify coordinated molecular changes across biological layers and reveal regulatory mechanisms that drive biological processes.

## Relevance

Hands-on R recipe for running MOFA2 (unsupervised) then DIABLO (supervised) on the same matched bulk transcriptomics/proteomics/metabolomics data, with pathway enrichment of factors/components.
Most useful parts: troubleshooting (MOFA convergence, poor DIABLO accuracy, no enrichment, missingness → MOFA vs DIABLO choice) and limitations. Several defaults are thin heuristics; atoms flag where.

## Code/data availability

- Code: inline in PDF (steps 1–16, pp.4–8); no analysis code repo given.
- Example dataset: https://github.com/mmattano/Multi_example_data
- R ≥4.0 (tested R 4.2.2), Python ≥3.8 (tested 3.9.7). Package versions beyond R/Python not given.
- R: MOFA2, mixOmics (Bioconductor); edgeR, limma, ComplexHeatmap (Bioconductor); tidyverse, pheatmap, ggplot2 (CRAN); multiGSEA (enrichment, R).
- Python: gseapy, pandas, numpy, scipy, matplotlib, seaborn.
- Docs: biofam.github.io/MOFA2 ; mixomics.org (DIABLO tutorial https://mixomics.org/mixdiablo/).

PDF: Paperpile reference id 936efb79-0d02-011f-a6a7-95bbba3b1ea5 (full text read via get_text_content); local `pdfs/Anagho-Mattanovich et al. 2026 - Protocol for integrating and interpreti ... ata combining unsupervised and supervised data integrating approaches.pdf`
