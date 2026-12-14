literature/summaries/Candia2025-ki.md

# Candia2025-ki

Candia J, Fantoni G, Delgado-Peraza F, Shehadeh N, Tanaka T, Moaddel R, Walker KA, Ferrucci L. SomaModules: A pathway enrichment approach tailored to SomaScan data. J. Proteome Res. 2025;24(9):4391-4402. DOI: 10.1021/acs.jproteome.4c01114. Licence CC-BY-NC-ND 4.0.
Citekey: Candia2025-ki (Paperpile ref 054c6092-63bf-0e6c-a13f-1b215779d7e5)

## Abstract (verbatim)
Motivated by the lack of adequate tools to perform pathway enrichment analysis, this work presents an approach specifically tailored to SomaScan data. Starting from annotated gene sets, we developed a greedy, top-down procedure to iteratively identify strongly intracorrelated SOMAmer modules, termed "SomaModules", based on 11K SomaScan data. We generated two repositories based on the latest MSigDB and MitoCarta releases, containing more than 40,000 SOMAmer-based gene sets combined. These repositories can be utilized by any unstructured pathway enrichment analysis tool. We validated our results with two case examples: (i) Alzheimer's disease specific pathways in a 7K SomaScan case−control study, and (ii) mitochondrial pathways using 11K SomaScan data linked to physical performance outcomes. Using gene set enrichment analysis (GSEA), we found that, in both examples, SomaModules had significantly higher enrichment than the original gene set counterparts. These findings were robust and not significantly affected by the choice of enrichment metric or the Kolmogorov enrichment statistic used in the GSEA procedure. We provide users with access to all code, documentation and data needed to reproduce our current repositories, which also will enable them to leverage our framework to analyze SomaModules derived from other sources, including custom, user-generated gene sets.

## Relevance
SomaScan-specific, SeqId-keyed gene sets (MSigDB + MitoCarta, parent sets + intracorrelated child modules). These are the user-designated sets for SomaScan enrichment.
Feeds network_prior_knowledge enrichment atoms (somamodules_use_case / _implementation / _framework) and the domain rule somascan_somamodules_gene_sets.

## Code / data availability
- OSF: https://osf.io/wemcs (DOI 10.17605/OSF.IO/WEMCS): DATA/ (.gmt builds SomaModules_MSigDB.v2024.1.Hs.seqid_11K_v1, SomaModules_MSigDB.v2025.1.Hs.seqid_11K_v1, SomaModules_MitoCarta.3.0.seqid_11K_v1, pathways_* translations, BLSA_11K, SomaScan_11K, MitoCarta3.0), SCRIPTS/ (R build + analysis scripts), RESULTS/, EXAMPLES/, README.pdf. Listing checked via OSF API 2026-12-13; file contents not read.
- Supporting Information (Tables S1-S2, Figs S1-S4) and Supporting Data 1-3: not read.

PDF: local literature/pdfs/Candia et al. 2025 - SomaModules - A pathway enrichment approach tailored to SomaScan data.pdf; Paperpile reference id 054c6092-63bf-0e6c-a13f-1b215779d7e5 (pages read: 1-12 of 12 (Paperpile text for all pages, plus the p.4 page image to check Table 1; local PDF Read failed because pdftoppm is not installed). Supporting Information (Tables S1-S2, Figs S1-S4) and Supporting Data 1-3 not attached, not read. OSF repo osf.io/wemcs: only folder and file listings read through the OSF API with WebFetch on 2026-12-13. Script and README downloads were denied by the auto-mode classifier, so their contents were not read.)
