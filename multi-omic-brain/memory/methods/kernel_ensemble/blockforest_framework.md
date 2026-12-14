---
name: blockforest_framework
description: BlockForest model — RF variant changing only split selection: blocks drawn w/ prob 0.5 each, sqrt(p_m) vars per block, block-weighted split criterion (w_m tuned by OOB); 4 sibling variants; any RF outcome type
metadata:
  type: stat-fact
---

- Standard RF: trees grown by recursive binary splits, best Gini-impurity split among random feature subset.
- BlockForest split (original definition): (1) each of M blocks drawn independently w/ prob 0.5 (uniform, NOT data-estimated); redraw if none selected; (2) within each selected block sample sqrt(p_m) variables; (3) split criterion values weighted by block-specific weights w_m (max w_m = 1); best weighted split wins.
- Tuned per-block parameters = split-criterion weights w_1..w_M (not block-selection probabilities). Data-estimated block-selection probabilities b_m belong to sibling variant RandomBlock (one block drawn per split w/ prob b_m, sum b_m = 1). Novoloaca's description ('modalities sampled with weights b_d estimated from data') conflates the two.
- Interpreting tuned values (authors, for RandomBlock b_m): small value != unimportant block — block sharing predictive info w/ another important block can get small b_m; large values more interpretable. Learned weights can still fail to up-weight lone informative block (Novoloaca RV144; [[blockforest_use_case]]).
- Only split-point selection differs from standard RF → works for any outcome w/ RF variant: classification, regression, survival (RSF). Gini only for classification; survival uses log-rank criterion.
- 5 variants (all in package; only BlockForest recommended, rest 'academic'):
  - VarProb: per-block variable sampling prob v_m (sum p_m v_m = 1), mtry = sum sqrt(p_m) drawn w/o replacement.
  - SplitWeights: standard mtry draw + block weights w_m on split criterion (counters chance advantage of best var from big block; cf. Strobl split-bias).
  - BlockVarSel: sqrt(p_m) vars sampled from every block per split + w_m weights (guarantees small clinical block always present).
  - RandomBlock: one block per split w/ prob b_m; no cross-block split comparisons → avoids dimensionality differences and cross-block correlation issues; b_m usable as block importance / to screen out blocks.
  - BlockForest: BlockVarSel + random block subset (prob 0.5 each).
- Why randomizing block choice wins: more decorrelated trees (Breiman: diversity + strength), small strength loss because block info overlaps.
- Rationale for block-aware sampling: small blocks (clinical) underrepresented in plain mtry draw yet info-dense; plain RF can pick uninformative 10000-var block over informative 50-var block by chance split fits.
- Tuning: random search; for it = 1..Nsets draw random set of M block params, fit forest of num.trees.pre trees, record OOB error (survival: 1 - Harrell C); keep lowest-OOB set. Consistent (approaches optimum as Nsets grows) but inefficient. Defaults Nsets = 300, num.trees.pre = 1500; final forest 2000 trees.
- mtry per block fixed (sqrt(p_m)), not tuned — authors flag tuning it as possible improvement.
- Limit: M tuning params → overfitting risk of tuned values, esp. few events / small n (failure case: PRAD, 7 events / 425 samples, excluded by authors).
- Survival variant (random survival forest base): split = variable maximizing survival difference; per-leaf cumulative hazard by Nelson–Aalen, averaged over trees → ensemble CHF.
- Not proportional-hazards based (RF = only non-PH learner type in Herrmann survival benchmark) → candidate when PH assumption doubtful.

**Source:** Hornung2019-mb p.2, p.5, p.9-14; Novoloaca2024-mq p.3–4, p.7; Herrmann2021-pt p.3, p.13; pkg docs blockForest (CRAN source R/blockfor.R, verified 2026-12-11)
