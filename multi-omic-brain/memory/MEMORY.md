# Memory Index

Tool memory root. Sweeps: 2026-12-13 pre-deployment (whole-memory audit: dedup across folders, shared atoms generalised, project facts only in `projects/`); 2026-12-16 rot generalisation; 2026-12-18 audit fixes (leaked study examples, tier moves, `metadata.kind`). `methods/` = multi-omic integration methods atoms from sources in `literature/summaries/` (list: literature/README.md), harvested 2026-12-10 (batch 1) + 2026-12-11 (batch 2, 17 papers; audit same day) + 2026-12-13 (batch 3, SomaModules); subfolders method_selection, preprocessing, multiblock_pls, matrix_factorization, kernel_ensemble, network_prior_knowledge, deep_learning, evaluation. Per method: `<method>_use_case` (when/why), `<method>_implementation` (package, steps, data needs), `<method>_framework` (stats model, assumptions, limits). Some families (MF, probabilistic, kernel, similarity network, survival) have one `<family>_family_use_case` instead of per-method use cases; cross-method atoms (benchmark verdicts, pipelines, pitfalls, protocol pointers) stand alone. `stats/` = general statistical conventions (non-literature); `domain/` = data-platform + input-bundle conventions; `style/` = user code/figure/prose style + working preferences. Per-project memory: `projects/<project>/MEMORY.md`, listed under `## projects`. Removed atoms → `../graveyard_memory/` (never loaded). Open audit items → `## review`.

## review

- [Memory discrepancies for review](memory_discrepancies_for_review.md) — open check_memory findings + deferred decisions; none open 2026-12-18; read at memory-refine pre-check

## methods

### method_selection
- [mixOmics method selection](methods/method_selection/mixomics_method_selection.md) — #omics × #studies × supervised → (s)PCA…MINT block sPLS-DA decision table; N- vs P-integration
- [Early/intermediate/late integration](methods/method_selection/early_intermediate_late_integration.md) — concatenation vs joint model vs late fusion; DyAM; concatenation block-bias evidence
- [Vertical/horizontal/diagonal/mosaic](methods/method_selection/vertical_horizontal_diagonal_mosaic_integration.md) — pick setting by sample overlap first; core tasks dim-red/batch/imputation
- [Method family strengths/limits](methods/method_selection/method_family_strengths_limitations.md) — classification axes + 6-family table (correlation, MF, probabilistic, MKL, network, deep)
- [Integration challenges](methods/method_selection/multiomics_integration_challenges.md) — p≫n, heterogeneity, missingness, interpretability, deep data scarcity
- [Linear latent integration limits](methods/method_selection/multiomics_integration_limitations.md) — MOFA/DIABLO: correlation≠causation, linear, no dynamics, enrichment annotation-bound
- [Deep vs classical trade-offs](methods/method_selection/deep_vs_classical_tradeoffs.md) — VAE data/compute caveats; when GNN patient-graph classifiers (not) justified + must-dos
- [Omics + clinical/imaging data](methods/method_selection/multimodal_beyond_omics_integration.md) — numeric covariates as block, categorical not; label leakage; multimodal examples
- [Clinical + omics block prioritization](methods/method_selection/clinical_omics_block_prioritization.md) — few dense clinical vars underused by naive learners; block-aware methods; favoring clinical = try, not default; clinical + 1 omic often enough
- [Missing data → method choice](methods/method_selection/missing_data_method_choice.md) — feature vs modality missingness; MOFA native vs DIABLO; <20%/>30% thresholds (home); NIPALS, NEMO, mosaic
- [MOFA + DIABLO combined workflow](methods/method_selection/unsupervised_then_supervised_workflow.md) — parallel unsupervised + supervised on same blocks, enrichment; protocol resources
- [Supervised method selection guideline](methods/method_selection/supervised_integration_method_selection_guideline.md) — per-block ANOVA → RF / SIDA / DIABLO / PIMKL-netDx
- [Survival multi-omics learner choice](methods/method_selection/survival_multiomics_family_use_case.md) — naive vs block-aware vs clinical-favoring; blockForest, CoxBoost-fav, IPF-/priority-Lasso by goal; always clinical Cox baseline
- [PKN causal vs statistical integration](methods/method_selection/prior_knowledge_network_integration_vs_statistical.md) — COSMOS/CARNIVAL vs MOFA/DIABLO vs footprint vs TieDIE decision cues
- [Anchor triangulation](methods/method_selection/anchor_feature_triangulation.md) — families not arms, 3 agreement tests, conditional permutation
- [Supervised benchmark verdict](methods/method_selection/supervised_benchmark_verdict.md) — Novoloaca median MCC across 8 methods, sims + TCGA/RV144/COVID19; earlier benchmark verdicts
- [jDR benchmark verdict (Cantini 2021)](methods/method_selection/jdr_benchmark_verdict.md) — 9 unsupervised jDR methods on InterSIM/TCGA/single-cell; intNMF for clustering, MCIA most consistent; transfer limits
- [Survival multi-omics benchmark verdict (Herrmann 2021)](methods/method_selection/survival_multiomics_benchmark_verdict.md) — 11 learners, 18 TCGA sets; clinical Cox hard to beat, only blockForest ≥ (n.s.); block-aware > naive; ibrier/C, failures

### preprocessing
- [Pre-integration data readiness](methods/preprocessing/pre_integration_data_readiness.md) — data arrives clean; preprocessing atoms = oversight checks; SVs/regression whole cohort → subset → scale; signatures case by case
- [Multi-omic input requirements](methods/preprocessing/multiomics_input_requirements.md) — matched samples, identical IDs, pseudo-bulk, per-layer formats, enrichment ID types
- [MOFA/DIABLO matrix orientation](methods/preprocessing/mofa_diablo_matrix_orientation.md) — MOFA2 features×samples vs mixOmics samples×features; protocol transpose; JIVE/NEMO/IntNMF orientation
- [Filter → log2 → z-score pipeline](methods/preprocessing/multiomics_filter_log_zscore_pipeline.md) — thresholds per layer; 50% missingness filter = guideline, keep informative missingness
- [Preprocessing by method family](methods/preprocessing/preprocessing_requirements_by_family.md) — non-negativity NMF, Gaussian iCluster, scale-sensitive SNF, count likelihoods VAE
- [Feature scaling + block size](methods/preprocessing/feature_scaling_and_block_size.md) — z-score equalizes features not blocks; package scaling defaults differ (pointers); impute-before-z-score caveat
- [Batch + confounder adjustment](methods/preprocessing/batch_and_confounder_adjustment.md) — per-omic PCA first, ComBat before DIABLO, regress confounders, MINT/adversarial
- [Cross-block duplicate features](methods/preprocessing/cross_block_duplicate_features.md) — same analyte twice → keep one; inflates cross-block r; copies not interchangeable
- [Supervised integration preprocessing](methods/preprocessing/supervised_integration_preprocessing.md) — complete-case, regress confounders, top-1000 variance, sample overlap, binary outcome
- [Single-omic imputation strategies](methods/preprocessing/single_omics_imputation_strategies.md) — bulk expression + LC-MS proteomics taxonomy (LOD/RTI, KNN/LLS/REM, PPCA/BPCA); missing rates; genotype contrast
- [Within-block omics imputation (R)](methods/preprocessing/omics_missing_value_imputation_implementation.md) — imputeLCMD MAR/MNAR split + impute.MAR.MNAR (pass whole selector; hard-coded K/sigma); pcaMethods; missMDA imputeMFA
- [Integrative multi-omic imputation](methods/preprocessing/integrative_multiomics_imputation.md) — cross-omic imputation families (TWAS GReX, transfer learning, MI-MFA/LF-IMVC/MOFA); sample-overlap rule (home)
- [limma framework](methods/preprocessing/limma_framework.md) — per-feature linear model, EB moderated variances (trend, robust), weights, consensus blocking, moderated t/F, TREAT, why no permutation
- [limma implementation](methods/preprocessing/limma_implementation.md) — plotMDS → voom/normalize → design → weights → duplicateCorrelation → lmFit → eBayes → topTable/treat; 3.66.0 defaults + pitfalls
- [limma use case](methods/preprocessing/limma_use_case.md) — When to pick limma — per-omic univariate feature-wise linear models + empirical Bayes for DE/association under any design at small n; baseline/companion to…

### multiblock_pls
- [DIABLO use case](methods/multiblock_pls/diablo_use_case.md) — supervised N-integration, categorical Y, correlated+discriminative panel; vs unsupervised, concat/ensemble, SIDA, MOGONET
- [DIABLO implementation](methods/multiblock_pls/diablo_implementation.md) — mixOmics steps: input, preprocessing, n per group, design, ncomp, tune.block.splsda keepX, final, perf; nested-CV warning
- [DIABLO framework](methods/multiblock_pls/diablo_framework.md) — supervised sGCCA, Y linked to all blocks, keepX for L1, defaults; linear/continuous/matched/batch limits
- [DIABLO design matrix](methods/multiblock_pls/diablo_design_matrix.md) — null/full/0.1/0.05/0.5–0.7; correlation vs discrimination tradeoff, PLS 0.8 threshold, biased-selection warning
- [DIABLO prediction](methods/multiblock_pls/diablo_prediction.md) — distances, majority/weighted/average vote, ties NA, missing blocks OK, output names, inflated noise-block weights
- [mixOmics prediction distances](methods/multiblock_pls/mixomics_prediction_distances.md) — max/centroids/mahalanobis.dist: what each uses, assumptions, when each wins; tune max.dist vs perf 'all'; prediction-area plot
- [DIABLO missing data](methods/multiblock_pls/diablo_missing_data_imputation.md) — filter features >50% then samples, KNN, mask-CV check, half-min MNAR; MOFA-vs-DIABLO thresholds pointer
- [DIABLO multilevel + modules](methods/multiblock_pls/diablo_multilevel_and_modules.md) — mDIABLO within-subject blocks; eigengene pathway blocks
- [DIABLO result interpretation](methods/multiblock_pls/diablo_result_interpretation.md) — plotDiablo, plotIndiv, plotLoadings, circosPlot 0.7, network 0.4, cimDiablo; enrichment of selected features
- [DIABLO interpretation implementation](methods/multiblock_pls/diablo_interpretation_implementation.md) — template setup/params, permutation + sister-run specifics, annotation/grading agent lessons, 2026-12-13 validation record
- [DIABLO poor-performance troubleshooting](methods/multiblock_pls/diablo_poor_performance_troubleshooting.md) — keepX 20–50, design, ncomp 3–4, replicates, batch, weak signal
- [DIABLO benchmark results](methods/multiblock_pls/diablo_benchmark_results.md) — Singh simulation, TCGA, PAM50 errors, asthma AUC; Novoloaca DIABLO-specific MCC drop; breast.TCGA reference run
- [sGCCA/rGCCA use case](methods/multiblock_pls/sgcca_use_case.md) — unsupervised >2 blocks, correlated networks, poor discrimination
- [sGCCA/rGCCA implementation](methods/multiblock_pls/sgcca_implementation.md) — RGCCA::rgcca, mixOmics::wrapper.sgcca, Singh defaults
- [sGCCA/rGCCA framework](methods/multiblock_pls/sgcca_rgcca_framework.md) — design-weighted covariance sum, L2/L1 or tau, deflation, common-variation assumption
- [SIDA use case](methods/multiblock_pls/sida_use_case.md) — large n, signal in largest blocks, confounders; fails small n/imbalance/small-block signal
- [SIDA implementation](methods/multiblock_pls/sida_implementation.md) — R SIDA 1.0, ncomp K-1, rho=1, expanded sparsity grid, nested CV
- [SIDA framework](methods/multiblock_pls/sida_framework.md) — rho-weighted LDA + CCA trace objective, group penalty, concatenated-latent prediction
- [CCA/rCCA use case](methods/multiblock_pls/cca_use_case.md) — 2 blocks unsupervised correlation; classical only p<n, else rCCA/sparse CCA
- [CCA/rCCA implementation](methods/multiblock_pls/cca_implementation.md) — mixOmics rcc ridge/shrinkage, tune.rcc, PMA::CCA + CCA.permute; rcc no scale arg
- [CCA framework](methods/multiblock_pls/cca_framework.md) — max correlation canonical vectors, p≫n failure, sparse vs regularised fixes
- [PLS use case](methods/multiblock_pls/pls_use_case.md) — 2 blocks, regression vs canonical mode, PLS1/PLS2
- [PLS implementation](methods/multiblock_pls/pls_implementation.md) — pls/spls signature, modes, tune.spls keepX/keepY, perf.assess MSEP
- [PLS framework](methods/multiblock_pls/pls_framework.md) — max covariance, stabler than CCA p≫n, sPLS lasso, multi-block PLS
- [PLS-DA use case](methods/multiblock_pls/plsda_use_case.md) — single-omics classification, signature; random-label overfit caveat
- [PLS-DA implementation](methods/multiblock_pls/plsda_implementation.md) — plsda/splsda, tune.splsda signature, perf.assess, auroc
- [PLS-DA framework](methods/multiblock_pls/plsda_framework.md) — PLS with dummy Y; sPLS-DA lasso
- [PCA use case](methods/multiblock_pls/pca_use_case.md) — single-omics exploration; first step per block before integration
- [PCA implementation](methods/multiblock_pls/pca_implementation.md) — pca (scale=FALSE default), spca (scale=TRUE, keepX), tune.pca/tune.spca
- [PCA framework](methods/multiblock_pls/pca_framework.md) — max variance via SVD/NIPALS; sPCA Shen & Huang
- [IPCA](methods/multiblock_pls/ipca_use_case.md) — PCA+ICA denoised independent components; ipca/sipca
- [MINT](methods/multiblock_pls/mint_use_case.md) — P-integration across studies, study arg required, variants, no multilevel
- [mixOmics input requirements](methods/multiblock_pls/mixomics_data_input_requirements.md) — samples×features, N vs P, Y types, scale defaults per function, install
- [mixOmics missing values / NIPALS](methods/multiblock_pls/mixomics_missing_values_nipals.md) — NIPALS NA tolerance, nipals(), impute.nipals()
- [mixOmics multilevel](methods/multiblock_pls/mixomics_multilevel.md) — Xw+Xb, multilevel arg / withinVariation(), not mint.*
- [mixOmics parameter tuning](methods/multiblock_pls/mixomics_parameter_tuning.md) — tune.* list, ncomp/dist/keepX, max.dist default, no outer hold-out
- [mixOmics performance assessment](methods/multiblock_pls/mixomics_performance_assessment.md) — perf.assess vs perf (folds 3 vs 10), BER, MSEP, AUC
- [Block-penalized Lasso framework](methods/multiblock_pls/block_penalized_lasso_framework.md) — penalized Cox for multi-omics: Lasso, two-step IPF-Lasso, priority-Lasso, sparse group Lasso, GRridge; objectives, limits
- [IPF-Lasso implementation](methods/multiblock_pls/ipf_lasso_implementation.md) — glmnet cv.glmnet cox + penalty.factor; ipflasso cvr / cvr.adaptive / cvr2.ipflasso; Herrmann two-step settings, failure modes
- [Priority-Lasso implementation](methods/multiblock_pls/priority_lasso_implementation.md) — prioritylasso() signature/defaults, block priority order, unpenalized clinical block, cvoffset, blockwise missing data
- [diablo interpretation decisions](methods/multiblock_pls/diablo_interpretation_decisions.md) — Post-fit DIABLO interpretation decisions — read-only on fitted block.splsda, descriptive biology (no ORA/GSEA), modules on raw r not circos similarity,…

### matrix_factorization
- [Matrix factorisation family use case](methods/matrix_factorization/matrix_factorization_family_use_case.md) — when MF (JIVE/jNMF/intNMF/LIGER/UINMF); member per goal; switch on missingness/uncertainty/nonlinearity
- [Probabilistic family use case](methods/matrix_factorization/probabilistic_family_use_case.md) — when latent-variable models; MOFA for factors vs iCluster family for labels; cost/assumption caveats
- [MOFA use case](methods/matrix_factorization/mofa_use_case.md) — unsupervised label-free latent factors shared/specific across layers; pick over DIABLO under high missingness
- [MOFA implementation](methods/matrix_factorization/mofa_implementation.md) — MOFA2 steps, model/training option defaults (spikeslab off, drop_factor_threshold -1), weight scaling, output reading, non-convergence fixes
- [MOFA framework](methods/matrix_factorization/mofa_framework.md) — Bayesian X=FW+E, ARD + spike-and-slab, ELBO VI, native missing data, linear/correlational limits
- [MOFA downstream analysis](methods/matrix_factorization/mofa_downstream_analysis.md) — post-fit order: variance, weights + enrichment, covariates, k-means, mislabel QC, imputation; MOFA2 calls; interpretation protocol pointer
- [MOFA multi-group](methods/matrix_factorization/mofa_multigroup.md) — groups = sample sets, group-wise ARD, per-group centring removes mean shifts; create_mofa(groups=), options, caveats
- [MCIA use case](methods/matrix_factorization/mcia_use_case.md) — unsupervised ≥3 matched omics for several/open questions; most consistent in Cantini 2021; when to prefer others
- [MCIA implementation](methods/matrix_factorization/mcia_implementation.md) — omicade4::mcia features × samples, no NA, non-negative shift, cia.nf, SynVar/loading extraction; nipalsMCIA alternative
- [MCIA framework](methods/matrix_factorization/mcia_framework.md) — per-omic NSC/PCA ordination + co-inertia with synthetic consensus axis; omics-specific factors, RV, no sparsity, complete non-negative input
- [JIVE framework](methods/matrix_factorization/jive_framework.md) — joint + individual low-rank + noise; r.jive perm ranks
- [jNMF framework](methods/matrix_factorization/jnmf_framework.md) — shared non-negative basis, omic-specific coefficients; NMF basics
- [intNMF framework](methods/matrix_factorization/intnmf_framework.md) — NMF clustering by max entry of F; IntNMF nmf.mnnals / nmf.opt.k
- [LIGER / iNMF / UINMF](methods/matrix_factorization/liger_framework.md) — shared + dataset-specific NMF w/ λ, single-cell; UINMF unshared features; rliger
- [iCluster family](methods/matrix_factorization/icluster_framework.md) — Gaussian latent model + EM + k-means; iClusterPlus/Bayes, LRAcluster, moCluster; K+1 clusters caveat
- [tICA / MSFA / scikit-fusion](methods/matrix_factorization/tica_msfa_scikitfusion_framework.md) — less common Cantini 2021 jDR methods: tensor ICA, multi-study FA, Python tri-factorization; model + caveats

### kernel_ensemble
- [Kernel family use case](methods/kernel_ensemble/kernel_family_use_case.md) — when MKL; mixKernel/rMKL-LPP/pairwiseMKL/PIMKL per goal; avoid if feature-level biomarkers needed
- [Similarity network family use case](methods/kernel_ensemble/similarity_network_family_use_case.md) — when SNF/NEMO/netDx; partial samples → NEMO; patient graphs ≠ prior-knowledge networks
- [MKL framework](methods/kernel_ensemble/mkl_framework.md) — per-omic kernels combined in sample space, n-not-p scaling, kernel-choice sensitivity; rMKL-LPP, web-rMKL, pairwiseMKL, UMKL
- [PIMKL use case](methods/kernel_ensemble/pimkl_use_case.md) — supervised pathway-level MKL; needs dense correlated signal
- [PIMKL implementation](methods/kernel_ensemble/pimkl_implementation.md) — Python 0.1.1, network + pathway inputs, benchmark full-block settings
- [PIMKL framework](methods/kernel_ensemble/pimkl_framework.md) — Laplacian pathway kernels, EasyMKL weights, no feature selection
- [mixKernel use case](methods/kernel_ensemble/mixkernel_use_case.md) — unsupervised kernel integration + KPCA, heterogeneous/dissimilarity blocks; STATIS vs sparse vs full-UMKL by goal
- [mixKernel implementation](methods/kernel_ensemble/mixkernel_implementation.md) — compute.kernel → combine.kernels (full/STATIS/sparse-UMKL) → kernel.pca → permutation importance; install, pitfalls
- [UMKL framework](methods/kernel_ensemble/umkl_framework.md) — convex meta-kernel; STATIS vs sparse/full-UMKL weights; double-centred dissimilarities; KPCA + permutation importance
- [netDx use case](methods/kernel_ensemble/netdx_use_case.md) — PSN classifier; robust small n/imbalance, weak sparse signal
- [netDx implementation](methods/kernel_ensemble/netdx_implementation.md) — netDx 1.12.0 API (removed Bioc 3.22, needs Java); set sims per layer; buildPredictor → getResults → predict; sparsify via makeNetFunc
- [netDx framework](methods/kernel_ensemble/netdx_framework.md) — PSN selection, averaging fusion, label propagation
- [SNF framework](methods/kernel_ensemble/snf_framework.md) — patient similarity network fusion + spectral clustering; SNFtool workflow
- [NEMO framework](methods/kernel_ensemble/nemo_framework.md) — kNN relative affinity, partial samples w/o imputation
- [Stacked generalization use case](methods/kernel_ensemble/stacked_generalization_use_case.md) — late-integration super learner; average, needs large n
- [Stacked generalization implementation](methods/kernel_ensemble/stacked_generalization_implementation.md) — SuperLearner, RF base, convex combo, nested CV + OOB
- [Stacked generalization framework](methods/kernel_ensemble/stacked_generalization_framework.md) — oracle property, per-block extension caveat
- [CoxBoost implementation](methods/kernel_ensemble/coxboost_implementation.md) — cv.CoxBoost → CoxBoost, unpen.index favors clinical, penalty 9×events; glmboost CoxPH + cvrisk k-fold pitfall
- [Survival boosting framework](methods/kernel_ensemble/survival_boosting_framework.md) — mboost glmboost vs CoxBoost likelihood boosting; mstop; favoring clinical; PH, low-event instability
- [Elastic net framework](methods/kernel_ensemble/elastic_net_framework.md) — L1 + L2 objective, alpha/lambda roles; lasso drops correlated features; inspect feature communities; independence
- [Stacked elastic net implementation](methods/kernel_ensemble/stacked_elastic_net_implementation.md) — Ghaemi glmnet: per-block EN + EN meta-learner on out-of-fold preds; subject-grouped synced folds
- [BlockForest use case](methods/kernel_ensemble/blockforest_use_case.md) — block-aware RF; strong sims, misses lone informative block
- [BlockForest implementation](methods/kernel_ensemble/blockforest_implementation.md) — blockForest 0.2.7 blockfor() OOB random search; never report biased OOB; inspect paramvalues; predict on fit$forest
- [BlockForest framework](methods/kernel_ensemble/blockforest_framework.md) — blocks drawn w/ prob 0.5, sqrt(p_m) vars/block, OOB-tuned split weights w_m; RandomBlock (b_m) + 3 other variants
- [Random forest baselines](methods/kernel_ensemble/random_forest_use_case.md) — RF_Concat / RF_Max_Single_View baselines; always include; win when effect strong in all blocks
- [Random forest implementation](methods/kernel_ensemble/random_forest_implementation.md) — randomForest 4.7-1.2 defaults; tune mtry/nodesize per fold (OOB/inner CV); RSF grid; shared by BlockForest + stacking
- [Ensemble late fusion](methods/kernel_ensemble/ensemble_late_fusion.md) — per-modality learners fused at output; Sammut, Carrillo-Perez

### network_prior_knowledge
- [COSMOS use case](methods/network_prior_knowledge/cosmos_use_case.md) — causal signed-PKN mechanistic hypotheses from one contrast; plasma/no-RNA undocumented
- [COSMOS implementation](methods/network_prior_knowledge/cosmos_implementation.md) — inputs, VSN+limma, |NES|>1.7, PKN pruning, forward/backward ILP runs, ORA
- [COSMOS framework](methods/network_prior_knowledge/cosmos_framework.md) — CARNIVAL ILP objective, sign coherence, solution pools, assumptions/limits
- [cosmosR package (current)](methods/network_prior_knowledge/cosmosr_package_current.md) — Bioc cosmosR API, solvers, CARNIVAL options, ID formats, MOON
- [COSMOS meta PKN](methods/network_prior_knowledge/cosmos_meta_pkn_construction.md) — OmniPath + STITCH + Recon3D, 117,065 edges, production-only assumption
- [COSMOS benchmark results](methods/network_prior_knowledge/cosmos_benchmark_results.md) — co-regulation TPR, PKN shuffling, CPTAC replication, fluxomics
- [MOON use case](methods/network_prior_knowledge/moon_use_case.md) — greedy PKN scoring per factor/sample/contrast, no ILP solver; cohorts via MOFA weights; vs CARNIVAL ILP; PKN-bound
- [MOON implementation](methods/network_prior_knowledge/moon_implementation.md) — cosmosR MOON on MOFA weights: input thresholds, PKN pruning, moon() coherence loop, reduce, TF→ligand run, merge; failure modes
- [MOON framework](methods/network_prior_knowledge/moon_framework.md) — layer-wise ULM scoring up signed PKN; TF-target coherence loop; compression; PKN-error propagation; Cytosig validation
- [decoupleR use case](methods/network_prior_knowledge/decoupler_use_case.md) — per-sample/contrast TF/kinase/pathway activities; pick ULM/MLM/consensus; activity block for limma/MOFA/COSMOS
- [decoupleR implementation](methods/network_prior_knowledge/decoupler_implementation.md) — install; get_collectri/dorothea/progeny/ksn; run_ulm/run_mlm/run_viper/decouple defaults; output; failure modes
- [decoupleR framework](methods/network_prior_knowledge/decoupler_framework.md) — ULM/MLM/WSUM/consensus scoring; benchmark: consensus/MLM/ULM top, weights help, missing edges hurt most
- [Footprint activity inference](methods/network_prior_knowledge/footprint_activity_inference.md) — TF/kinase activity from targets via VIPER/decoupleR
- [Factor weight footprint analysis](methods/network_prior_knowledge/factor_weight_footprint_analysis.md) — decoupleR ULM TF/LR scoring of MOFA weights; clinical annotation of factors; RNA-protein check; per-sample Z×W
- [Factor/component pathway enrichment](methods/network_prior_knowledge/factor_component_pathway_enrichment.md) — MOFA/DIABLO features → KEGG/Reactome, BH FDR; MOFA2 run_enrichment; SomaScan cor-adjusted test; no-hit fixes
- [multiGSEA use case](methods/network_prior_knowledge/multigsea_use_case.md) — per-layer GSEA + cross-layer p combination on DE results; fgsea preferred unless metabolomics layer; SomaScan → SomaModules
- [multiGSEA implementation](methods/network_prior_knowledge/multigsea_implementation.md) — DE per layer → rankFeatures → getMultiOmicsFeatures → multiGSEA → combinePvalues → BH; only eps passed; ID traps
- [multiGSEA framework](methods/network_prior_knowledge/multigsea_framework.md) — per-layer fgsea prerank + p combination: Fisher, Stouffer (default), weighted Z, Edgington; independence caveat
- [limma gene set testing](methods/network_prior_knowledge/limma_gene_set_testing.md) — camera (inter.gene.cor; NA for correlated sets), roast/mroast/fry, romer, goana; geneSetTest P optimistic
- [SomaModules use case](methods/network_prior_knowledge/somamodules_use_case.md) — SomaScan SeqId gene sets (parents + intracorrelated children) for ORA/FCS of per-SOMAmer results; plasma-built; limits
- [SomaModules implementation](methods/network_prior_knowledge/somamodules_implementation.md) — OSF .gmt builds (v2024.1/v2025.1, MitoCarta; hyphen vs _u), SeqId conversion, sign×−log10 p rank, fgsea settings, pitfalls
- [SomaModules framework](methods/network_prior_knowledge/somamodules_framework.md) — gene sets → SeqIds; top-down hclust children (n ≥ 10, r ≥ 0.5; mean vs median open); WGCNA concordance; evidence, limits
- [Biological network priors](methods/network_prior_knowledge/biological_network_priors_in_integration.md) — PPI/regulatory graphs in GCN, GLUE, omicsGAN, DeePathNet; classical R option SIDANet; vs sample-similarity GNNs

### deep_learning
- [MOGAT use case](methods/deep_learning/mogat_use_case.md) — supervised GAT patient-graph subtype classifier; only n=920/1372, only GNN comparators; exploratory at small n
- [MOGAT implementation](methods/deep_learning/mogat_implementation.md) — paper grid vs repo; VERIFIED repo: heads=1, edge weights ignored, test set drives early stopping/embedding (leakage); fixed recipe
- [MOGAT framework](methods/deep_learning/mogat_framework.md) — 2-layer GAT per omic graph, shared all-omics node features, concat embeddings → MLP; transductive
- [MOGAT preprocessing](methods/deep_learning/mogat_preprocessing.md) — per-omic filters, DESeq2, Boruta, z-score, WGCNA; duplicates; complete-case; class balance; selection leakage
- [MOGAT benchmark results](methods/deep_learning/mogat_benchmark_results.md) — macro-F1 vs MOGONET/SUPREME, omic ablation, survival log-rank, PCA/tSNE; all optimistic
- [Patient similarity graph for GNNs](methods/deep_learning/gnn_patient_similarity_graph.md) — Pearson/Jaccard/Gower, kNN k=3, transductive, weights ignored in repo
- [GAT framework](methods/deep_learning/gat_framework.md) — attention math, LeakyReLU 0.2, GAT vs GCN, edge_dim needed for edge weights
- [MOGONET framework](methods/deep_learning/mogonet_framework.md) — per-omic GCN + VCDN fusion; no priors; PyTorch repo
- [SUPREME framework](methods/deep_learning/supreme_framework.md) — GCN per graph, 7 datatypes; MOGAT ≈ SUPREME + GAT
- [Related GNN multi-omic methods](methods/deep_learning/gnn_multiomics_related_methods.md) — MoGCN, M-GCN, AEMVC, MODIG, scMoGNN; patient-node vs gene-node
- [FFNN / MOLI](methods/deep_learning/ffnn_moli.md) — per-omic subnetworks, BCE + triplet loss, drug response
- [Autoencoder framework](methods/deep_learning/autoencoder_framework.md) — encoder/decoder joint embedding; translation, subtyping, batch correction
- [VAE framework](methods/deep_learning/vae_framework.md) — ELBO, reparameterisation, posterior collapse, MMD fix, supervised heads (OmiVAE, OmiEmbed, MMD-VAE)
- [Multimodal VAE framework](methods/deep_learning/multimodal_vae_framework.md) — concat/MoE/PoE/MoPoE joint posterior; scMVAE, scMM, Cobolt, Multigrate
- [MultiVI framework](methods/deep_learning/multivi_framework.md) — scvi-tools MULTIVI, weighted latent average + Jeffrey's divergence; mosaic single-cell
- [Deep CCA / cross-learning](methods/deep_learning/deep_cca_cross_learning.md) — SDGCCA, VIPCCA, VIMCCA, DCCA, JAMIE; separate coordinated latents
- [Adversarial alignment framework](methods/deep_learning/adversarial_alignment_framework.md) — GAN/omicsGAN limits; discriminator latent alignment SCIM, GLUE, scCross
- [Cycle-consistency training](methods/deep_learning/cycle_consistency_training.md) — scMVP, sciCAN, Portal consistency losses
- [MOSA / contrastive learning](methods/deep_learning/mosa_framework.md) — cosine margin contrastive loss, whole-omic dropout, 7+ omics cell lines
- [Disentanglement learning](methods/deep_learning/disentanglement_learning.md) — scDisInFact MMD terms, MIDAS information bottleneck
- [Missing-modality handling](methods/deep_learning/missing_modality_handling.md) — PoE drop, masks, zero padding, omic dropout; non-deep alternatives
- [Foundation models for omics](methods/deep_learning/foundation_models_multiomics.md) — scGPT, scFoundation, GET etc.; don't yet beat linear baselines
- [DL fusion benchmark (Leng 2022)](methods/deep_learning/dl_fusion_benchmark_leng2022.md) — 16 DL fusion methods, early vs late; GNN best classifiers, (mmd)VAE best clustering; no classical baselines

### evaluation
- [Nested CV for supervised integration](methods/evaluation/nested_cv_supervised_integration.md) — 5-fold x 40 reps, nested tuning, null scenario; built-in tune/perf leaks
- [Grouped CV for repeated measures](methods/evaluation/grouped_cv_repeated_measures.md) — leave-one-subject-out nested CV, grouped inner folds, synced stack folds; glmnet foldid; caret groupKFold pitfall
- [MCC vs F1](methods/evaluation/mcc_vs_f1_metric_choice.md) — prefer MCC under imbalance; formulas; confusion matrix; macro-F1 instability
- [Multi-view association RV metric](methods/evaluation/multiview_association_rv_metric.md) — mean pairwise RV of test projections beside error rate; separates joint methods from stacking; FactoMineR::coeffRV
- [Bootstrap feature reduction](methods/evaluation/bootstrap_feature_reduction.md) — 100 bootstrap EN fits, rank by mean coef, elbow via piecewise regression; Spearman MST network for interpretation
- [Late-integration block ablation](methods/evaluation/late_integration_block_ablation.md) — remove most/least important block, retrain stack, track performance + reweighting; redundancy + assay-cost trade-offs
- [Omic risk score added value](methods/evaluation/omic_risk_score_added_value.md) — train-split log-OR-weighted omic risk scores added to clinical logistic baseline; test AUC over resplits
- [Survival prediction evaluation](methods/evaluation/survival_prediction_evaluation.md) — ibrier primary, Uno C secondary; event-stratified repeated CV, inner tuning, >20% failure rule, clinical Cox + KM baselines
- [Latent factors as survival predictors](methods/evaluation/latent_factor_survival_prediction.md) — MOFA factors in Cox, CV Harrell's C vs PCA/ridge-Cox/clinical baselines; KM cut-point + leakage caveats
- [jDR factor evaluation protocol](methods/evaluation/jdr_factor_evaluation_protocol.md) — label-free factor scoring (Cantini 2021): consensus k-means + JI/ARI, per-factor Cox, clinical tests, selectivity, fgsea
- [momix jDR pipeline](methods/evaluation/momix_jdr_pipeline_implementation.md) — Cantini 2021 R harness for 9 jDR methods: shared filtering, per-method calls + factor extraction; legacy APIs need porting
- [Embedding/clustering evaluation metrics](methods/evaluation/embedding_clustering_evaluation_metrics.md) — Jaccard, clustering C-index, silhouette, Davies-Bouldin, per-dim Cox, selectivity, unified score; definitions + R calls
- [Rappoport 2018 clustering benchmark](methods/evaluation/rappoport2018_clustering_benchmark_results.md) — 9 methods × 10 TCGA cancers; no overall winner, single omic often as good; permutation logrank protocol; k-selection bug
- [MOFA-based multi-omic simulation](methods/evaluation/mofa_based_multiomic_simulation.md) — spike-and-slab generator, confounder factors, scenario grid
- [InterSIM multi-omic simulation](methods/evaluation/intersim_multiomic_simulation.md) — TCGA-ovarian methyl/mRNA/protein simulator with imposed clusters; distribution-free; InterSIM() args; easy-signal limits
- [Imputation benchmark design](methods/evaluation/imputation_benchmark_design.md) — observed values unchanged, recover masked values, robust to noise; vary mechanism, rate, n, overlap, noise
- [Integration robustness + sample size](methods/evaluation/integration_robustness_sample_size.md) — no universal min n; repeated CV, factor/feature stability; power/simulation
- [Benchmark sources + baselines](methods/evaluation/benchmark_sources_and_baselines.md) — cited benchmark studies; always compare vs linear/classical baselines
- [Univariate results support integration](methods/evaluation/univariate_results_support_integration.md) — keep univariate results next to integration inputs; cross-check multi-omic features; preferred format (full stats + metadata); circularity + scope caveats

## stats
- [Reading limma topTable](stats/limma_toptable_reading.md) — logFC = per-predictor-unit coef; SE = logFC/t; sort.by="none" + guard; decideTests summary
- [limma: fit full panel, never sig subset](stats/limma_fit_full_panel_never_sig_subset.md) — filter on detectability only; sig subset distorts priors/weights/clusters
- [sva + limma workflow](stats/sva_limma_workflow.md) — pooled case-control batch via SVs; derived features out of basis; num.sv; SV count sensitivity
- [Scale assay before modeling](stats/scale_assay_before_modeling.md) — scaled fit for display/comparison; inference + weights/sva unscaled
- [Weighted trend on scaled effects](stats/weighted_trend_on_scaled_effects.md) — weight = SD²/SE²_unscaled = 1/SE²_scaled; weights + coefs from same (scaled) fit, never hybrid
- [SD-norm cross-study denominators](stats/stat_sdnorm_cross_study_denominators.md) — SD-normalised coefs OK within study; cross-study magnitudes unscaled
- [Cross-platform feature as scaled predictor](stats/cross_platform_feature_as_scaled_predictor.md) — scale() feature from platform A into platform-B colData; coef per SD
- [Combined group factor](stats/stat_combined_group_factor.md) — collapse outcome × covariate into ~0 + group, contrasts; ≤4 cells
- [Interaction vs main-effect overlap](stats/stat_interaction_vs_main_effect_overlap.md) — correlate interaction coefs with main effects before calling synergy
- [Pooled estimate is a mixture](stats/stat_pooled_estimate_is_mixture.md) — disagreeing strata → report stratified/interaction, not pooled
- [Baseline not change as covariate](stats/stat_baseline_not_change_covariate.md) — baseline level as covariate; on-treatment change = mediator bias
- [Rho across correlated features needs permutation](stats/rho_across_correlated_features_needs_permutation.md) — cor/sign test across collinear features invalid; permute labels + refit, or permute anchor (conditional on factor choice)
- [TRADEtools bivariate reference](stats/reference_tradetools_bivariate.md) — noise-corrected cross-study effect correlation; signal fraction, permutation p, quirks
- [Cross-platform scores not interchangeable](stats/stat_cross_platform_scores_not_interchangeable.md) — same-construct scores on 2 platforms r ≈ 0.3; report concordance
- [Log back-transform and mean](stats/stat_log_backtransform_and_mean.md) — back-transform before Δ; geometric mean default; "Change in" not Δ
- [Near-significance attention](stats/stat_near_significance_attention.md) — nominal p<0.05 + adj p 0.05–0.10 = possible signal, never a hit; clear nulls = likely unrelated
- [Subclass trend on scaled features](stats/subclass_trend_on_scaled_features.md) — trend vs ordered sub-class on SD-scaled fit; abundance-gradient bias; 1/SE² same fit; BH within class

## domain

### platforms
- [Nightingale LP definitions](domain/platforms/nightingale_lp_definitions.md) — 14 particles, constituent codes, FA derived, two class bases, XXL_VLDL caveat; rowname parse by token position (`_pct` first)
- [UKB Nightingale panel differences](domain/platforms/ukb_nightingale_panel_diff.md) — no glycerol in UKB; `Corrected_Ala` = drift-corrected alanine; nmr_info derived flag
- [SomaModules gene sets (rule)](domain/platforms/somascan_somamodules_gene_sets.md) — SomaScan enrichment: Candia's published SomaModules preferred, don't rebuild; generic KEGG/Reactome via multiGSEA/fgsea = exploratory only
- [Cross-platform matched processing stage](domain/platforms/cross_platform_matched_processing_stage.md) — compare platforms at the same processing stage; units/scale differ; scale-invariant agreement

### data_conventions
- [Baseline covariate into colData](domain/data_conventions/convention_coldata_baseline_covariate.md) — per-subject baseline logcounts level filled by ID loop, stopifnot no NA
- [Zero-scale longitudinal assay](domain/data_conventions/convention_zero_scale_longitudinal.md) — per-subject baseline subtraction into a separate change assay
- [SCE container convention](domain/data_conventions/sce_container_convention.md) — SCE for any omics, features × samples, extract-modify-reassign, dim() around subsets
- [Multi-omic input bundle practices](domain/data_conventions/multiomic_input_bundle_practices.md) — retained vs regressed versions, one object per block + annotation, load order, variance screens
- [Derived-feature rowData provenance](domain/data_conventions/derived_feature_rowdata_provenance.md) — derived rows fill every rowData field; platform in rowname; ask for non-obvious values

## style

### code
- [User coding style](style/code/user_coding_style.md) — avoid own regex (user regex exempt), `<-`/`=`, named params, for-loops, aligned assigns, compound names + suffixes, fit/efit/cfit
- [Base on example](style/code/feedback_base_on_example.md) — porting from example script → copy its idioms verbatim, no namespacing/restyling
- [Setup chunk boilerplate](style/code/style_setup_chunk_boilerplate.md) — exact bookdown YAML + setup chunk; grouped libs; set.seed(404) threaded through stochastic calls
- [Rmd bare chunks](style/code/style_rmd_bare_chunks.md) — ```{r} no options/labels except setup + cache; figure size on export call; bullets not prose
- [Rmd report structure](style/code/style_rmd_report_structure.md) — section skeleton, short scope bullets, inline `r` values, References + Session info; kableExtra tables, never DT
- [Clean-reload roundtrip](style/code/style_clean_reload_roundtrip.md) — save → rm(setdiff(ls(),"res_path")) → reload; #clean! opens sections
- [Assign named result objects](style/code/style_assign_named_result_objects.md) — assign() res_<name> + save(list=); get() downstream; RDS one obj vs RData many
- [Inline result pinning](style/code/style_inline_result_pinning.md) — pin observed scalar/count/verdict as trailing # comment; flag stale pins
- [Comment voice](style/code/style_comment_voice.md) — informal first-person worklog, ONE line what-not-why, signed-dated notes; output comments rare (no `# →`)
- [Commented code in place](style/code/style_commented_code_in_place.md) — keep diagnostic peeks + # # toggle blocks; never strip, never eval=FALSE
- [Defensive checks](style/code/style_defensive_checks.md) — named ERROR: stopifnot, *_CHECK staging, dim before/after, sum(!=)==0, table(), print dropped; no pass/fail fn
- [No helper functions](style/code/style_no_helper_functions.md) — duplicate block + swap input; no wrappers/lapply/map; flat inspectable steps
- [Named args always](style/code/style_named_args_always.md) — pattern =, x =, file =, filename = even when positional works
- [Vertical spacing + arg breaks](style/code/style_vertical_spacing_and_arg_breaks.md) — blank lines between steps, ~100 chars, one arg per line, 2-space continuation, `[ , j]`
- [Rowname reindex align](style/code/style_rowname_reindex_align.md) — b <- b[rownames(a), ] then positional bind; joins = fallback
- [Selection as ID vectors](style/code/style_selection_as_id_vectors.md) — enumerated vector + %in% or per-criterion ID vectors + set ops; no pattern selection
- [Factor levels order + whitelist](style/code/style_factor_levels_order_and_whitelist.md) — hand-authored levels → factor → order(); !is.na() = membership filter
- [Sentinel label then overwrite](style/code/style_sentinel_label_then_overwrite.md) — default label, overwrite broadest → specific, last write wins
- [Named vector config map](style/code/style_named_vector_config_map.md) — item → destination in one named vector; skip item by commenting its line
- [Variant branch suffix tagging](style/code/style_variant_branch_suffix_tagging.md) — one token on every column/object/dir/file of a re-analysis branch
- [Output conventions](style/code/style_output_conventions.md) — paste0 path locals off res_path, dir.create recursive, `<NN>_` every write, `.RDS`, binary = truth, CSV separate
- [NA neutralized, never silently imputed](style/code/style_na_neutralized_never_imputed.md) — complete.obs/na.rm/which()/na_col; imputation only with stated reason
- [style coldata leftjoin rownames restore](style/code/style_coldata_leftjoin_rownames_restore.md) — Merge per-subject metadata into colData(sce) by subject key column via left_join with explicit rownames save/restore; build key table as data.frame not cbind

### figures
- [Plot titles and axes](style/figures/rule_plot_titles_and_axes.md) — explicit concise title (effect + timepoint + platform), axis labels, units; knitted doc → fit doc width, overflow → subtitle/caption; saved file/slide → size export to fit; "A./B." prefixes for versions + facet panels
- [theme_classic default](style/figures/style_theme_classic_default.md) — theme_classic final + per-plot override block; theme_bw EDA only; `colorXxx` palettes once near top
- [Figure export](style/figures/style_figure_export_conventions.md) — `# ggsave` banner, `get_last_plot()`, explicit width/height/dpi (600 hand-tuned, 300 sweeps)
- [Volcano](style/figures/style_volcano.md) — 3-tier adj.P × logFC sign coloring, labelled threshold linetype, % thresholds only
- [ComplexHeatmap](style/figures/style_complexheatmap.md) — extracted copy, row-scale, ward.D2, real min/0/max ramp, draw-twice export, cluster-collapsed covariates
- [ggplot tile heatmap](style/figures/style_ggplot_tile_heatmap.md) — small un-clustered contrast×feature grid, factor-locked order, muted red/blue, optional % labels
- [Correlation scatterplot](style/figures/style_correlation_scatterplot.md) — effect-vs-effect, 4 sig groups, lm + stat_cor on both-sig set only, n>=3 floor
- [Base-R QC plots](style/figures/feedback_simple_baseR_qc_plots.md) — weight/QC diagnostics as base-R barplot + legend per factor; ggplot for results

### prose
- [Short declarative](style/prose/style_prose_short_declarative.md) — one clause per sentence, one idea per paragraph, no intensifiers
- [Inline gloss](style/prose/style_prose_inline_gloss.md) — keep term, gloss once inline via dash/parenthetical
- [Plain restatement](style/prose/style_prose_plain_restatement.md) — formal mechanism then physical paraphrase; value via counterfactual + magnitude
- [Narrative order](style/prose/style_prose_narrative_order.md) — question origin first, mechanism mid-piece, practical close
- [Quotes carry subjectivity](style/prose/style_prose_quotes_carry_subjectivity.md) — own voice = checkable fact; judgment quoted + attributed
- [Concrete specifics](style/prose/style_prose_concrete_specifics.md) — names, counts, units over category words
- [Interpretation two docs](style/prose/feedback_interpretation_two_docs.md) — reviewer doc (thorough) + reader doc (intro → results → brief discussion; captioned figures w/ how-to-read, plain tables, platform names); proteins "name (code)"

### workflow
- [User identity](style/workflow/user_style_identity.md) — biostatistician, RStudio `.R`/`.Rmd`, clinical multi-omics (Nightingale, Metabolon, proteomics)
- [Ask provenance source](style/workflow/rule_provenance_ask_source.md) — provenance gap → ask user, record source by role, trust-but-verify
- [Trust user columns](style/workflow/feedback_trust_user_columns.md) — named columns / supplied result sets used as-given, no lookup
- [LLM change review gate](style/workflow/rule_llm_change_review_gate.md) — stern verbatim gate before adopting LLM-authored change; genuine yes or owned skip
- [Minimal edits](style/workflow/feedback_minimal_edits.md) — smallest Edit anchor; delete with trailing newline
- [Hand-off scratchpad](style/workflow/pitfall_handoff_state_scratchpad_numbers.md) — scratch dies with session; hand-off numbers recomputed from disk
- [Shell/env gotchas](style/workflow/pitfall_shell_and_python_env_gotchas.md) — zshrc not sourced, Rmd knit env, cloud-share rename scramble, masked dplyr verbs, checksum paths, false completion
- [SLURM chunked array](style/workflow/strategy_slurm_chunked_array.md) — self-contained bundle, per-iteration seeds, chunked resumable arrays, single-thread BLAS, login-node merge
- [Protocols project-agnostic](style/workflow/rule_protocols_project_agnostic.md) — no project names/IDs/numbers/host paths/default author in multi-omic-brain/protocols/; units = samples; project facts → projects/
- [Settled rulings](style/workflow/feedback_settled_rulings_not_reraised.md) — kept sample = never relitigated; reader docs state it + reason kept
- [pitfall key on row index not resolved id](style/workflow/pitfall_key_on_row_index_not_resolved_id.md) — Never key merges on an identifier resolved through different routes; key on the original 1-based row index

## projects
None yet — `touch` adds one line per new project (`projects/<project>/MEMORY.md`).
