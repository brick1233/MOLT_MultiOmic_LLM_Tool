# Novoloaca2024-mq

Novoloaca A, Broc C, Beloeil L, Yu W-H, Becker J. (2024). Comparative analysis of integrative classification methods for multi-omics data. *Briefings in Bioinformatics*, 25(4), bbae331.

- DOI: 10.1093/bib/bbae331
- Paperpile citekey: Novoloaca2024-mq
- Type: Review / benchmark (10 pages), open access CC BY 4.0

## Abstract

Recent advances in sequencing, mass spectrometry, and cytometry technologies have enabled researchers to collect multiple ’omics data types from a single sample. These large datasets have led to a growing consensus that a holistic approach is needed to identify new candidate biomarkers and unveil mechanisms underlying disease etiology, a key to precision medicine. While many reviews and benchmarks have been conducted on unsupervised approaches, their supervised counterparts have received less attention in the literature and no gold standard has emerged yet. In this work, we present a thorough comparison of a selection of six methods, representative of the main families of intermediate integrative approaches (matrix factorization, multiple kernel methods, ensemble learning, and graph-based methods). As non-integrative control, random forest was performed on concatenated and separated data types. Methods were evaluated for classification performance on both simulated and real-world datasets, the latter being carefully selected to cover different medical applications (infectious diseases, oncology, and vaccines) and data modalities. A total of 15 simulation scenarios were designed from the real-world datasets to explore a large and realistic parameter space (e.g. sample size, dimensionality, class imbalance, effect size). On real data, the method comparison showed that integrative approaches performed better or equally well than their non-integrative counterpart. By contrast, DIABLO and the four random forest alternatives outperform the others across the majority of simulation scenarios. The strengths and limitations of these methods are discussed in detail as well as guidelines for future applications.

## Relevance

Benchmark of supervised multi-omic classifiers (DIABLO, SIDA, PIMKL, netDx, stacked generalization, BlockForest) vs random-forest baselines; gives method-choice guideline by where/how strong the signal is.
Useful for picking a supervised integration method for binary outcome with small-n, few blocks, and for honest CV design (nested CV, MCC).

## Code/data availability

- Benchmark code (simulations + results): https://github.com/bioaster/benchmark-integrativemethods
- Packages as stated (Table 1, versions in brackets): R mixOmics (6.16.3) for DIABLO; R SIDA (1.0); PIMKL Python script (0.1.1); R netDx (1.4.3); R SuperLearner (2.0-28) for stacked generalization; R BlockForest (0.2.6); R randomForest (4.7-1) for RF_Concat / RF_Max_Single_View; R caret for balanced folds; simulations derived from `make_example_data` in R MOFA2.
- Real datasets: retrieval instructions in original studies — RV144 HIV vaccine (Fourati 2019, Nat Commun), COVID-19 severity (Overmyer 2021, Cell Syst), TCGA breast cancer (Koboldt 2012, Nature).
- Supplementary data at Briefings in Bioinformatics online (not attached in Paperpile; not read).

PDF: Paperpile reference id 83c92fbe-3649-0f2f-806d-3ea36270af65 (full text read via get_text_content); local `pdfs/Novoloaca et al. 2024 - Comparative analysis of integrative classification methods for multi-omics data.pdf`
