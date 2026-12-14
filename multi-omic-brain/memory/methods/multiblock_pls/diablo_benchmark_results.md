---
name: diablo_benchmark_results
description: DIABLO evaluation protocol and results — Singh simulation (null vs full design), TCGA survival benchmark vs sGCCA/MOFA/JIVE/concatenation/ensemble, breast cancer PAM50 error rates, asthma mDIABLO AUC; Novoloaca DIABLO-specific MCC drop; breast.TCGA reference run
metadata:
  type: stat-fact
---

Evaluation protocol (Singh2019-wx):
- Error rate + BER (BER definition → [[mixomics_performance_assessment]]); ties (NA) count as errors. CV: 10-fold (simulations ×20); 5×5-fold for tuning (breast cancer); LOO for n=14 asthma; independent test set for final reporting. AUC/ROC for binary pre/post.
- Panel biology: hypergeometric gene-set enrichment on mRNA/CpG (and protein) gene symbols vs MSigDB C1-C7, H, BTM, tissue sets; BH FDR per collection; count sets FDR<5%.
- Panel structure: correlation counts across cutoffs, network density, communities, triads, modules (edge betweenness, |r|>0.4). Cluster consistency: silhouette s(i)=(b(i)-a(i))/max(a(i),b(i)) on components vs phenotype groups.
- Fair-comparison trick: fix panel size across methods (top |loading| 30 or 60 per block per method, 180 total) instead of tuning → enrichment counts comparable.
- Caveat: stability of selected features across CV folds NOT reported.

Simulation (Singh): 3 blocks, n=200 (100/group), p=260 each: 30 corDis, 30 unCorDis, 100 corNonDis, 100 unCorNonDis; loadings Unif[-0.3,-0.2]U[0.2,0.3] (supp p.3 prints [-0.3, 0.2]; presumed typo); FC Delta {0,1,2}, noise {0.2,0.5,1} (supp p.4 calls it variance, main p.4 SD — inconsistent in source), covariance 1; second setting noise 0.5, FC {0.5,1,2,4}, covariance {0,5,10,15}. Comparators: DIABLO_null, DIABLO_full (1 comp, keepX 60/block, 180 total); Concatenation sPLS-DA (1 comp, 90 vars); Ensemble sPLS-DA (1 comp, 30 vars/block, majority vote).
- FC=0: all ~50% error. FC=1, noise<1: DIABLO_full higher error than all others; noise=1: all similar. FC=2: all similar, select all predictive variables; DIABLO_full error drops further.
- Lower FC: DIABLO_full preferentially selects correlated variables (corDis, corNonDis).
- Between-block covariance sweep + 2 component sets (30 vars/comp/block): results + tradeoff mechanism → [[diablo_design_matrix]].

TCGA survival benchmark (SNF data, mRNA/miRNA/CpG; high vs low survival): colon n=92 (33/59), kidney 122 (61/61), gbm 213 (105/108), lung 106 (53/53). Panels 180 features over 2 comps, ranked by |loading|, no tuning.
- Supervised panels overlap each other, except DIABLO_full, which resembles unsupervised (sGCCA, MOFA, JIVE): many correlated edges at any cutoff, high density, few communities, many triads, few dense modules.
- Supervised separate groups, unsupervised do not; DIABLO_full less than DIABLO_null. DIABLO_null best silhouette.
- Enrichment (sets FDR<5%): DIABLO_full most significant sets overall; best in colon (7 of 10 collections), gbm (5), lung (5); JIVE best in kidney (6). Table S1 totals as extracted (order JIVE, MOFA, sGCCA, Concat, Ensemble, DIABLO_null, DIABLO_full): lung 123/179/227/54/61/150/386; kidney 1755/1296/1596/1346/1333/1380/2261; colon DIABLO_full 639. Other totals garbled in text extraction — UNVERIFIED.

Breast cancer TCGA PAM50 (train/test: Basal 76/102, Her2 38/40, LumA 188/346, LumB 77/122; mRNA 16,851, miRNA 349, CpG 9,482, proteins 115 train only). 3 comps, 5×5 CV tuning. Train CV error (sd) / test error:
- DIABLO_null (60 mRNA, 42 miRNA, 22 CpG): 0.21 (0.0091) / 0.19
- DIABLO_full (55/17/17): 0.22 (0.0057) / 0.21
- Concatenation_sPLSDA (60/0/0): 0.15 (0.013) / 0.18
- Concatenation_enet (alpha=1, glmnet, lambda grid 0.01-0.1; 38/2/118): 0.14 (0.0072) / 0.20
- Ensemble_sPLSDA (60/55/40, average vote): 0.25 (0.014) / 0.28
- Ensemble_enet (96/45/127): 0.11 (0.0016) / 0.23
→ DIABLO competitive (not best) accuracy, smallest train–test gap, balanced block use; Concatenation_sPLSDA biased to most predictive block (mRNA only).
- Final DIABLO_full with proteins: tuned keepX comp1 mRNA 20/miRNA 20/CpG 15/protein 15, comp2 5/5/5/20, comp3 20/20/5/20; reported panel 45 mRNA, 45 miRNA, 25 CpG, 55 proteins, 3 comps; CV BER 17.9 +/- 1.9%; test BER 22.9% (proteins absent in test). Per-class test error: Basal 4.9%, Her2 20%, LumA 13.3%, LumB 53.3%. Largest network cluster 72 vars (20 mRNA, 21 miRNA, 15 CpG, 16 proteins) enriched FOXM1, p53, E2F, G2M checkpoint, cell cycle.

Asthma (n=14 subjects, pre & 2h post allergen challenge; blocks 9 cell types, 229 KEGG gene modules, 60 metabolite modules), 2 component sets, LOO CV: mDIABLO AUC = 98.5% vs standard DIABLO AUC = 62.2% ([[diablo_multilevel_and_modules]]).

Novoloaca2024-mq simulation (MCC): DIABLO-specific — Main_MO_1Largest_Omic (main effect absent from largest block): median MCC drops 0.12 vs reference. Reference MCC, scenario wins, RF gap, imbalance → [[supervised_benchmark_verdict]], [[mcc_vs_f1_metric_choice]].

Reference run on the tool's test data (mixOmics `breast.TCGA`, Rohart2017-eg; illustrative reduced data, mixOmics v6):
- 150 samples (75 LumA, 30 Her2, 45 Basal); mRNA 200, miRNA 184, protein 142 features; ncomp = 2 (3 classes). Tuned keepX: mRNA 16, 7; miRNA 18, 5; protein 5, 5 (39-feature comp-1 signature). mRNA and protein separated subtypes better than miRNA. Block components strongly correlated (plotDiablo). Circos r > 0.7: many miRNA–mRNA links, few protein links. Compute → [[mixomics_parameter_tuning]].
- Use: sanity check for pipelines on breast.TCGA. Exact keepX depends on CV seed/version → expect similar magnitude, not identical values.

**Source:** Singh2019-wx p.4-6 (Table 1), p.6-7; supp p.3-5, p.7, p.9-11, p.13-14, p.22, p.24, p.33-35; Novoloaca2024-mq p.2-3, p.6, p.8; Rohart2017-eg p.9, p.11-13
