---
citekey: Badia-I-Mompel2022-mf
---
# decoupleR: ensemble of computational methods to infer biological activities from omics data

Badia-i-Mompel P, Vélez Santiago J, Braunger J, Geiss C, Dimitrov D, Müller-Dott S, Taus P, Dugourd A, Holland CH, Ramirez Flores RO, Saez-Rodriguez J. Bioinformatics Advances 2022; 2(1): vbac016. Published 2022-03-08.
DOI: 10.1093/bioadv/vbac016 | PMID 36699385 | PMC9710656
Paperpile citekey: Badia-I-Mompel2022-mf

## Abstract
Summary: Many methods allow us to extract biological activities from omics data using information from prior knowledge resources, reducing the dimensionality for increased statistical power and better interpretability. Here, we present decoupleR, a Bioconductor and Python package containing computational methods to extract these activities within a unified framework. decoupleR allows us to flexibly run any method with a given resource, including methods that leverage mode of regulation and weights of interactions, which are not present in other frameworks. Moreover, it leverages OmniPath, a meta-resource comprising over 100 databases of prior knowledge. Using decoupleR, we evaluated the performance of methods on transcriptomic and phospho-proteomic perturbation experiments. Our findings suggest that simple linear models and the consensus score across top methods perform better than other methods at predicting perturbed regulators. Availability and implementation: decoupleR's open-source code is available in Bioconductor (https://www.bioconductor.org/packages/release/bioc/html/decoupleR.html) for R and in GitHub (https://github.com/saezlab/decoupler-py) for Python. The code to reproduce the results is in GitHub (https://github.com/saezlab/decoupleR_manuscript) and the data in Zenodo (https://zenodo.org/record/5645208). Supplementary information: Supplementary data are available at Bioinformatics Advances online.

## Relevance
R/Bioc framework for footprint activity inference (TF/kinase/pathway) from transcriptomics/phospho; ULM/MLM/consensus are the recommended methods.
Supplies interpretable reduced features per sample or contrast, and the inputs COSMOS needs.

## Code / data
- R: https://www.bioconductor.org/packages/release/bioc/html/decoupleR.html
- Python: https://github.com/saezlab/decoupler-py
- Paper code: https://github.com/saezlab/decoupleR_manuscript
- Data: https://zenodo.org/record/5645208

PDF: Paperpile reference id 327b1779-a68d-431d-ac23-e90ceda3ab4d (full text read via get_text_content); local `pdfs/Badia-I-Mompel et al. 2022 - decoupleR - ensemble of computational methods to infer biological activities from omics data.pdf`
