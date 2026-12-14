---
name: netdx_implementation
description: netDx setup — Novoloaca ran 1.4.3; steps use 1.12.0 API (last Bioc 3.17; removed Bioc 3.22, Java needed); PSNs per block or feature set, set `sims` per layer; benchmark used full-block PSNs + LASSO pre-filter
metadata:
  type: stat-fact
---

- Package: R `netDx` (Bioconductor; GitHub BaderLab/netDx). Not installed locally (re-checked 2026-12-11). **Removed from Bioconductor with 3.22** (deprecated in 3.21, v1.20.0); removed-packages page links last landing page Bioc 3.17 = v1.12.0. Install needs archived Bioc release or GitHub source → deployment risk; pin version. Needs Java (GeneMANIA engine runs as system Java calls; `JavaMemory` GB per fold). Imports glmnet, igraph, MultiAssayExperiment, ROCR, Rtsne.
- Benchmark settings (Novoloaca, netDx 1.4.3): PSNs on full blocks; LASSO pre-filtering to select most predictive features, as netDx authors suggest.
Model → [[netdx_framework]].
- PSN per data type or feature subset (e.g. pathway); 1.12.0: no default similarity (`sims=NULL`) — set per layer (Novoloaca describes Pearson as default, older API). `allowedSims()` = "pearsonCorr", "normDiff", "avgNormDiff", "sim.pearscale", "sim.eucscale" (latter two `K=20, alpha=0.5`), or custom function. Vignette: pearsonCorr for omics/pathways, normDiff per clinical variable.
Ordered steps (netDx 1.12.0 API; from Bioc 3.17 source/vignette, not run):
1. Data → `MultiAssayExperiment`; `colData` needs `ID` and `STATUS` (class label) columns; clinical vars named in `groupList[["clinical"]]` must be colData columns. Hold out validation set: `subsampleValidationData(dataMAE, pctValidation = 0.2)` (default 0.2; vignette 0.1).
2. `groupList`: named list per assay → list of features (unit groupings). Pathways: `readPathways(fname, MIN_SIZE = 10L, MAX_SIZE = 200L, EXCLUDE_KEGG = TRUE)` (defaults = paper's 10-200 genes); paper used Bader-lab `Human_AllPathways_*_symbol.gmt`. Clinical: `list(age="<col>", stage="<col>")`. **Modifiable:** per-layer vs per-pathway vs per-variable features.
3. `sims`: list, names == `names(groupList)` (no default; see similarity line above).
4. `buildPredictor(dataList, groupList, outDir=tempdir(), makeNetFunc=NULL, sims=NULL, featScoreMax=10L, trainProp=0.8, numSplits=10L, numCores, JavaMemory=4L, featSelCutoff=9L, keepAllData=FALSE, startAt=1L, preFilter=FALSE, impute=FALSE, preFilterGroups=NULL, imputeGroups=NULL, logging="default", debugMode=FALSE)`. `numCores` has no default. `outDir` absolute path. `featScoreMax` = inner resamplings; `featSelCutoff` = score to call selected per split; `numSplits` = outer train/test splits. `impute=TRUE` → median imputation within CV; `preFilter=TRUE` → lasso within CV (not for pathway features). **Modifiable:** all; vignette toy values (numSplits=2, featScoreMax=2, featSelCutoff=1) not for real use. Paper: 20 splits (survival), 100 splits for stable pathway scores.
5. `getResults(res, status, featureSelCutoff=1L, featureSelPct=0)` (status = `unique(colData(mae)$STATUS)`) → `$selectedFeatures` (features scoring ≥ cutoff in ≥ pct of splits). Defaults select almost everything → set explicitly; paper consistency: ≥7/10 in ≥70% splits, or 10/10 in all.
6. `predict(trainMAE, testMAE, groupList, selectedFeatures, makeNetFunc=NULL, sims=NULL, outDir, verbose=FALSE, numCores=1L, JavaMemory=4L, debugMode=FALSE)` on held-out set; `getPerformance(res, predClasses)`; `plotPerf_multi`, `getPSN`, `tSNEPlotter` for integrated-PSN view.
- Leakage: imputation/prefilter only inside CV on training samples (paper p.8). Failure modes: `outDir` existing → stop() ("outDir seems to already exist!") despite doc saying overwrite; ~1 GB/split if `keepAllData=TRUE`; resume via `startAt`.
- Sparsification (cutoff/topX/maxEdges) not exposed in `buildPredictor`/`sims`; lives in `makePSN_NamedMatrix(..., sparsify = FALSE, useSparsify2 = FALSE)` and helpers `sparsify2`/`sparsify3` (defaults `cutoff = 0.3, maxInt = 50`) → tuning paper values needs custom `makeNetFunc` calling these (exact wiring untested).

**Source:** Novoloaca2024-mq p.4, p.6; Pai2019-ba p.4-5, p.8-10; pkg docs netDx 1.12.0 (Bioc 3.17 DESCRIPTION, R/buildPredictor.R, R/predict.R, R/helper.R, R/similarities.R, R/readPathways.R, R/splitTestTrain_partition.R, R/makePSN_NamedMatrix.R, R/sparsify2.R, R/sparsify3.R, vignette ThreeWayClassifier) + bioconductor.org/about/removed-packages (verified 2026-12-11)
