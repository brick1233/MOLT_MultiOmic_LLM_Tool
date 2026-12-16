# MOFA Results Interpretation Protocol

Version 0.5 (2026-12-13; Step 9 reader document + `multi-omic-brain/protocols/mofa_summary_template.Rmd`; downstream exclusion of single-sample factors; Factor Status table, single-sample = hard flag, other flags need user approval, excluded factors absent from the reader document). Project-agnostic. Sister of `multi-omic-brain/protocols/diablo_interpretation_protocol.md`; its Steps 6–7 (annotation, link grading, agent briefs) are reused here as MOFA Step 7, not repeated. **Pipeline templates: `multi-omic-brain/protocols/mofa_interpretation_template.Rmd`** (reviewer record, Steps 0–4, 6–8; Step 5 read from the association script's tables) and **`multi-omic-brain/protocols/mofa_summary_template.Rmd`** (reader document, Step 9). Project-specific runs, numbers and file mappings live in project memory (`multi-omic-brain/memory/projects/<project>/`), never here.

## Status

| Step | Written | Template | Run end-to-end on real data |
|---|---|---|---|
| 0 Frame | yes | yes | yes |
| 1 Model summary | yes | yes (+ sample level-shift check) | yes |
| 2 Factor robustness (refits) | yes | yes (gated, cached per refit) | yes — refits via a plain-R runner in the user's terminal (sandbox can't reach basilisk `mofa_env`) |
| 3 Weights + feature reading | yes | yes | yes |
| 4 Enrichment reading | yes | yes (fit script runs `run_enrichment`) | yes |
| 5 Factor × external variables (+ replicate agreement) | yes | no (project association script) | yes |
| 6 Cross-omic modules per factor | yes | yes | yes (module stability not checked) |
| 7 Biological annotation + link grading | by reference (DIABLO Step 6–7) | yes (gated on `info/` files) | yes (per-view agents + connector; feature-level grade overrides group grade) |
| 8 Report + confidence | yes | yes (`INTERP_*` prose) | yes |
| 9 Reader document | yes | yes (`mofa_summary_template.Rmd`, gated sections; plots + prose only) | yes; work-reviewer pass |

## Runbook (new session)

1.  **Read context.** Project README, project memory (`multi-omic-brain/memory/projects/<project>/MEMORY.md`), the MOFA fit script, this protocol and the DIABLO protocol's Steps 6–7. Methods atoms: `mofa_framework`, `mofa_implementation`, `mofa_downstream_analysis`, `factor_component_pathway_enrichment`, `integration_robustness_sample_size`, `jdr_factor_evaluation_protocol`, `multiomics_integration_limitations`.
2.  **Fix the frame (Step 0).** **Ask the user if the external variables, replicate sets or the final model are unclear.**
3.  **Check inputs exist** (Required inputs). Missing factor scores / rowData → re-load from the hdf5; never refit with changed settings.
4.  **Copy the template** to `<version_dir>/analysis/<NN>_interp<fit_run>_<fit-script-name>.Rmd`, NN = next free script number (output `res_<NN>/`). Edit only YAML `title` / `subtitle` / `author` (EDIT placeholders; the user names the author) and `params` (incl. `interp_run` = NN), the `Project Config!` chunk, `Question and Decisions` prose, and later the `INTERP_*` placeholders.
5.  **Render** with a scratch script in `/private/tmp/` (same pattern as the DIABLO runbook step 5). The interpretation script and the Step 5 association script read each other (factor flags one way, association tables the other). Routine re-render: association script → interpretation. Only when the interpretation's factor flags change (first render, new refits, stability rules changed) → interpretation → association script → interpretation, so the association script picks up the new flags. A runner that refits then renders association → interpretation leaves the association script on the old flags → render once more.
6.  **Robustness refits (Step 2)**, gated + cached, rendered once in the background (`refit` argument). Each refit needs the Python backend; time the first refits and record the cost in project memory (Pitfalls "Refit cost").
7.  **Annotation + grading (Step 7)**: per-view research agents on the top features of the factors that pass Step 8's confidence floor, then the connector agent — exactly as DIABLO runbook steps 7–9, including the stopped-agent rule.
8.  **Re-render, write the prose** (`INTERP_*`), pin key values inline.
9.  **Reader document (Step 9).** Copy `multi-omic-brain/protocols/mofa_summary_template.Rmd` to `<version_dir>/analysis/<NN>_interp<interp_run>_<short name>_summary.Rmd` (NN = next free number). Edit only the YAML `title` / `subtitle` / `author` (EDIT placeholders; the user names the author) and params, the `Project Config!` chunk and the `SUMMARY_*` placeholders. Write the prose after Step 7 grading and the reviewer prose.
10. **Review** with the `work-reviewer` agent against this protocol (both documents).
11. **Record.** README `## Versions` line; report the Factor Status table to the user (excluded factors + pending flags, ask for a decision on each pending flag); memory atoms via `concise-memory` (show the text first), incl. excluded factors and the user's flag decisions.

### Known pitfalls (from memory; extend after the first run)

-   `drop_factor_threshold` default −1 = no dropping; ARD only shrinks. Check `get_dimensions()` for the factors actually left.
-   `get_weights()` default is raw weights; cutoffs like 0.9 mean something only with `scale = TRUE` (max |w| per view with default list output; one global max across views with `as.data.frame = TRUE`). Never compare weights across views.
-   Factor sign is arbitrary. Read weights and scores together; flipping a factor flips both.
-   Seed restarts are NOT identical in mofapy2 0.7.3 (ELBOs differ slightly; weaker factors redraw across seeds, |r| ~0.5), although the MOFA+ paper says factors are initialised from PCs of the concatenated data. Report; never swap models. Robustness comes mainly from subsampling + view drop, not seeds.
-   `run_enrichment(statistical.test = "parametric")` treats features as independent; plasma proteins / lipoproteins are strongly correlated → anti-conservative p. Use `"cor.adj.parametric"` (VIF from the mean within-set correlation) as the sensitivity read. MOFA2's `"permutation"` shuffles feature rows of the weights (verified 1.20.2 source), so it is still an independent-features null and does NOT correct for correlation. A sample-label null (`rho_across_correlated_features_needs_permutation`) would need refits.
-   GO with all ancestor terms → many nested, redundant significant sets. Report them grouped by shared members, not as independent findings.
-   Inside an `if` block in a chunk, nothing auto-prints; wrap in `print()`. `ifelse()` evaluates both branches, and with a length-1 test returns only the first element of the chosen branch (every result got the first element's name) → use `if`/`else` for scalar tests.
-   Check the coding direction of genetic scores and phenotypes with the user before reading signs (a score can be coded so that high score = low analyte).
-   `training_stats$elbo` is NaN except every `freqELBO` (5) iterations → drop NaNs before reading convergence; it is not a failed fit.
-   `run_enrichment`'s test is scale-free: factor × view pairs with ~0 % R² still return "significant" sets. Read only active pairs (template `read_status`).
-   `cor.adj.parametric` can remove most or all parametric sets when features are strongly inter-correlated (plasma proteins, lipoproteins). Expect parametric enrichment to be largely correlation-driven; read the survivors.
-   A factor with weights ≈ 1 on hundreds of features of one view, feature R² ~98 % and one |score| > 5 = one sample's global shift. The level-shift check (factor vs sample mean of the view) shows it.
-   Edge betweenness on a dense top-feature graph splits well-connected features off as singletons (seen: "singletons" with dozens of edges, |r| up to 0.98). Check a singleton's edges in `module_edges` before calling it isolated.
-   Refit cost: at small n and a few thousand features (`slow` convergence), seconds per refit in plain R; total = number of refits × that. Time the first refits and record the cost in project memory. A first fit inside RStudio can take far longer (environment setup) and is not representative.
-   Refit inside knitr failed (`object of type 'S4' is not subsettable` from `run_mofa` with basilisk; cause not traced). Run refits in a plain-R runner script, cache, then render. A plain terminal also lacks RStudio's pandoc → set `RSTUDIO_PANDOC`.
-   Feature-count imbalance across views: a view 10× or more larger than another can take over total R², lose the smaller view's axes and blend shared ones. Z-scoring also gives low-variance features full weight. Keep views within one order of magnitude (`mofa_implementation`). Compare against a variance-filtered fit before choosing the whole assay.
-   Z-scored inputs (sd = 1 per feature) make any variance ranking meaningless. Rank on a raw-scale measure computed upstream (e.g. CV rank) and confirm its direction with the user. Check `sd()` per view before any variance filter.
-   Cached outputs are reused without warning: refits are skipped if their file exists, the interpretation script loads curated annotation CSVs, and the association script reads the interpretation's flags. After any new fit, archive all downstream results and curated files first.
-   Render order is interpretation → association → interpretation. The association script reads the Factor Status exclusions; the interpretation reads the association tables.
-   Duplicate filters that match by name miss the same analyte measured on two platforms under different names (e.g. a ketone body on both a mass-spec and an NMR platform). The pair then forms a strong false cross-view link. Match by identifier, or check cross-view edges with r > 0.9 before trusting a factor.
-   Factor exclusion (user ruling, 2026-12-13). **Single-sample = hard flag**: a factor rated single-sample in Step 2 (vanishes without its |score| > 3 sample) is not trustworthy and is excluded automatically. **Every other flag** (|score| > 3 but the factor survives without the sample, fragile, covariate-tracking) → reported, factor stays in until the user approves its exclusion (template `exclude_factors_user`; ruling recorded in project memory). Excluded factors: (1) **reviewer record**: listed in the Factor Status table (factor, status, reason, sample, max |score|, R² per view, leave-one-out |r|), referenced wherever they appear, every grade they cannot earn rated "excluded" (biology, external association); one line each in the overall statement, no biological reading; (2) **no claims**: out of Step 5 tests (BH family, agreement null) and the Step 7 feature list; (3) **reader document: not mentioned** (no plot row, no label, no count); (4) **reported to the user** at the end of the run (Factor Status table, incl. pending flags) and **written to project memory** (`projects/<project>/`, via `concise-memory`): factor, sample, version, status. User may lift an exclusion per factor; record that ruling in project memory. Dropping a factor after the fit changes no other factor; during the fit it absorbs the shift, which keeps it out of the others. Source of truth = the interpretation's `factor_status` table (`<prefix>factor_status.csv`, `results_tables.RDS$factor_status`); the association script and the reader template read it (fallback: stability label matching `exclude_factor_flags`).
-   The stability median cannot see a single-sample factor: dropping any other sample changes nothing (median ≈ 1.00, best match < 0.5 without the flagged sample). Template overrides to "single-sample" when the flagged sample's drop falls below the fragile cutoff.

## Purpose

Read a fitted MOFA2 model after the fact. Produce:

1.  A per-factor confidence grade: variance explained, robustness to resampling and view drop, weight coherence, residual covariate signal.
2.  A biological reading of each factor: top weighted features per view, enriched sets (positive and negative separately), cross-omic modules among the top features, graded links (DIABLO Step 6c scale).
3.  The factors' association with the external variables of interest (phenotypes, scores, clinical variables), per replicate set when the design has them, and the agreement between replicate sets.
4.  An explicit list of factors, modules and associations with loose or unknown biology.

It does not change the fitted model. Refits in Step 2 are checks, never model selection.

## Language rules

All DIABLO language rules apply (the experiment's results; unexplained = finding; correlation ≠ regulation; every claim sourced or grade U; near-significant results get attention; clear nulls inform too). Plus:

-   A factor is an axis of omic co-variation in these samples, not a pathway, a cell type or an outcome. Name it by its top features and views, and call any biological label an interpretation.
-   Enrichment of plasma / serum features = the set members' circulating levels move together. It is not tissue pathway activity.
-   Background for any enrichment = the measured (and model-retained) features, never the genome. Panel bias (e.g. SomaScan target selection) shapes which sets can be found.
-   Factor × variable association is not prediction and not causation. The nominal p = 0.05 boundary is |rho| = t / √(df + t²), t = the 0.975 t-quantile at df = n − 2 − (regressed design columns); it widens fast at small n (and with every regressed column), so in small cohorts most real effects sit near it.

## Required inputs

| Input | Typical file | Used in |
|---|---|---|
| Fitted model | `<NN>_mofa_*.hdf5` (`load_model()`) | all |
| Factor scores | `<NN>_factor_scores.RDS` (samples × factors) | 1, 5 |
| Feature rowData (labels, IDs, flags e.g. `force_retained`, signatures) | `<NN>_mofa_feature_rowData.RData` | 3, 4, 6, 7 |
| Enrichment results | `<NN>_mofa_enrichment.RData` (`res_<view>_<sign>`) | 4 |
| Covariates | input bundle `covariates` | 1 |
| External variables per replicate set | e.g. curated phenotype matrices + annotation (type, minor-class n, unstable flag) | 5 |
| Fit script settings | header + Parameters chunk of the fit script | 0, 2 |

## Step 0 — Frame the question

Record in the script header:

-   **Views**: features per view, how they were selected (HVF n, force-retained features and their provenance, dropped duplicates / derived features / signatures), scaling.
-   **Covariate handling**: regressed upstream (where: whole cohort or subset), included as a view, or ignored. A regression fit on exactly the modelled samples leaves zero covariate correlation; one fit on a larger cohort and then subset leaves residual association that CAN drive factors (seen: max |r| ~0.7 within the subset). Step 1's covariate check is therefore mandatory.
-   **Model settings**: `num_factors`, `drop_factor_threshold`, `spikeslab_weights`, likelihoods, convergence mode, groups.
-   **External variables**: what they are, their type (continuous, ordinal-as-numeric, binary, residualised), coding direction (confirmed by the user), rare-class flags.
-   **Replicate sets**: e.g. paired tissues, repeated measurements or two raters of the same samples, against the same omics. State whether they are pooled (never by default), analysed separately, and what agreement means (robustness to measurement/grading, not independent replication when the omics are shared).
-   **What is not in the model**: variables tested against factors must not be views of the same model (otherwise the association is partly built in).

## Step 1 — Model summary

-   Active factors after dropping; convergence (ELBO trace from the training stats, iterations used vs `maxiter`).
-   R² per factor × view and total per view (`calculate_variance_explained`). Classify each factor:
    -   **shared**: ≥ 1 % in ≥ 2 views;
    -   **view-specific**: ≥ 1 % in one view only;
    -   **minor**: < 1 % everywhere (should not survive a 0.01 drop threshold).
    (1 % follows the dropping threshold used in the MOFA papers; the classification itself is a protocol convention.)
-   Per-view R² is not proportional to feature count; highly inter-correlated views (metabolites, lipoproteins) explain more with fewer features. Say so if one small view dominates.
-   Factor–factor correlation of scores. |r| > 0.5 = one axis possibly split in two; read those factors together.
-   **Factor × covariate residual check**: r (or Spearman) of each factor with each covariate. |r| > 0.5 = factor partly tracks a covariate despite the regression; flag it in every downstream table.
-   **Single-sample check**: max |score| per factor (scores are ~standard normal) and the leave-one-out influence from Step 2. A sample with |score| > 3 flags the factor; the factor is single-sample when it also vanishes without that sample (Step 2, hard flag). Leave-one-out cannot confirm a factor carried by two samples; it stays a flag. Handling → Pitfalls "Factor exclusion" (single-sample excluded automatically; other flags need user approval).

## Step 2 — Factor robustness (gated, cached)

The fit is one solution on n samples. Robustness = do the same factors come back when the data change a little.

1.  **Leave-one-out refits** (n ≤ 50) or **bootstrap / 80 % subsamples** (n > 50; ≥ 50 refits). Same settings as the final fit. For each refit, match each final factor to the refit factor with the highest |r| of weights (concatenated over views; scores are not comparable when samples differ).
2.  **View-drop refits**: one refit per left-out view. A shared factor that disappears when a view is dropped depends on that view; a factor that survives every drop is a genuinely multi-view axis.
3.  **Seed restarts** (3–5): not identical in mofapy2 0.7.3 despite PC initialisation per the MOFA+ paper (Pitfalls); record what happens per run. Report differences; keep the best ELBO model only if it is the final one (never swap models here).
4.  Per factor: median and 10th percentile of best-match |r| across resamples.
    -   **stable**: median ≥ 0.8 and 10th pct ≥ 0.6
    -   **moderate**: median 0.5–0.8
    -   **fragile**: median < 0.5
    (protocol convention). Fragile factors stay in the report, marked.
5.  Cache all refits (RDS of factor/weight matrices only, not models). `compare_factors()` heatmaps for the visual.

## Step 3 — Weights and feature reading

Per factor, per view with R² ≥ 1 %:

-   **Top features** by scaled |w|, both signs, with labels. Positive weight = feature higher in samples with positive factor scores.
-   **Coherence**: weight distribution per view. Clear positive and/or negative tail = coherent set (enrichment meaningful); flat spread = diffuse (enrichment less meaningful); a handful of extreme features = sparse axis (read features, not sets).
-   **Feature-level variance explained** (`plot_variance_explained_per_feature`) for the top features: a large weight on a feature the factor barely explains is weak evidence.
-   **Special features**: share of the view's top-|w| features that are force-retained, signatures / label-derived scores, duplicates or derived ratios. Signatures dominating a factor (> 50 % of the top-25 |w| in that view) → the factor restates the signature; say so.
-   **Weight-level overlap with external knowledge** is Step 7, not here.

## Step 4 — Enrichment reading

From the fit script's `run_enrichment` results (positive and negative weights separately).

-   Coverage first: share of view features that map to ≥ 1 set (IDs matched, sets in the size window). Low coverage → few hits reflect annotation, not biology.
-   Per factor × sign: significant sets at the fit script's FDR, set statistic, number of measured members, leading members (top-|w| members of the set).
-   **Redundancy**: collapse nested / overlapping sets (Jaccard of measured members > 0.5) into one theme; report themes, list sets under them.
-   **Sensitivity**: rerun the significant view × sign with `statistical.test = "cor.adj.parametric"` (not `"permutation"`: it permutes features, see pitfalls). Sets that survive = robust to within-set feature correlation; sets that do not = flagged "correlation-sensitive".
-   Only enrich factors with coherent weights (Step 3). Enrichment on fragile factors (Step 2) is reported but marked.
-   Non-biological sets (e.g. Metabolon "Chemical", "Food Component/Plant", "Drug") are reported as exposure/diet axes, not dropped.

## Step 5 — Factor × external variables

The question the factors are for. Run per replicate set, never pooled.

1.  **Association**: Spearman rho, factor × each external variable. Data residualised on covariates → Spearman on residuals ≈ partial Spearman; when p is computed parametrically, use df = n − 2 − (number of regressed design columns, dummies counted; plus any SVs regressed from that variable) to count the regression's degrees of freedom. Permutation p (≥ 10 000 permutations of the variable) as the check.
    -   **Residualised rare binaries**: a binary with 1–2 cases has n − 1 or n − 2 tied values; after regression their order is set only by the covariate fit, which is identical for every replicate set. Their Spearman association (and between-set agreement) can reflect the covariate pattern, not the phenotype. Report the unresidualised (retained) rho beside it and mark such rows.
2.  **Multiple testing**: BH over all factor × variable tests within one replicate set. Never pooled across sets.
3.  **Flags carried into every table**: rare-class / possibly unstable variables (with original minor-class n), flagged factors not excluded (|score| > 3 sample, fragile, covariate-tracking; Steps 1–2). Excluded factors (Factor Status) have no rows; the reviewer record names them once with the reason.
4.  **Genetic scores** (germline, not regressed): read as upstream of the factor; association with residualised factors is semi-partial. Spearman is symmetric, so "both directions" is one test.
5.  **Replicate-set agreement** (when present), over the variables measured in both sets:
    -   sign agreement of rho, and the correlation of the two rho vectors per factor;
    -   pairs passing FDR in both sets, and pairs passing nominal p in both;
    -   **null**: permute samples as a unit for the variable pair (factors fixed, no refit), recompute agreement, ≥ 10 000 permutations. Replicate sets that already correlate (e.g. paired tissues or repeated measurements of the same samples) inflate raw agreement; only agreement beyond this null counts.
    -   Agreement guards against measurement / grading noise, not against sampling chance in the shared samples. Call it robustness, not replication.
    -   Variables with low between-set correlation cannot agree; list them as "agreement not expected".
6.  Plots: factor × variable rho heatmap per set (non-significant greyed, flags marked); set-vs-set rho scatter per factor; scatter of the strongest pairs with the flagged samples highlighted.
7.  **Output tables read by the reader document** (names set in the summary template's `Project Config!`): factor × variable table (cols `test_block` = "factor x phenotype" for the factor rows, `factor`, `replicate_set`, `rho`, `p_param`, `fdr`); agreement table (cols `factor`, `rho_cor`, `null_rhoCor_median`).

## Step 6 — Cross-omic modules per factor

For each **shared** factor that is at least moderate in Step 2:

-   Take the top features per contributing view (default top 25 by scaled |w| per view; record the number).
-   Raw Pearson |r| ≥ 0.4 graph on the model's input data (within and across views), communities by edge betweenness, unlinked features as their own modules — same as DIABLO Step 5 (raw r only; there is no circos similarity in MOFA).
-   Per module: members, views spanned, factor, mean |r|, strongest cross-view edge. Modules spanning ≥ 2 views are the cross-omic findings of that factor.
-   Report pairs |r| ≥ 0.7 across views separately.

## Step 7 — Biological annotation and link grading

Exactly DIABLO protocol Steps 6a–6d and 7 (feature annotation, functional groups, A/B/C/D/U grading, curated CSVs in `info/`, agent briefs, ≥ 20 % URL spot-check, stopped-agent rule). Differences:

-   Feature list = the top features of the factors that pass the confidence floor (not excluded in Factor Status, not minor; pending flags stay in until the user decides), plus the leading members of significant enrichment themes.
-   Enrichment themes (Step 4) are given to the agents as context, not as evidence for a grade; a grade still needs a source naming both items.
-   The connector agent also receives the factor × variable associations (Step 5), so it can look for documented links between a factor's biology and the associated variable (grade the factor-theme ↔ variable pair the same A–U way).

## Step 8 — Report

Sections, each ending with an **Interpretation** paragraph written from the actual output:

1.  Question and decisions (Step 0).
2.  Model summary: active factors, R² map, factor classes, residual covariate check, single-sample check (Step 1).
3.  Factor robustness (Step 2).
4.  Factor-by-factor reading: weights, coherence, enrichment themes, modules (Steps 3, 4, 6).
5.  Factor × external variables per replicate set, and replicate agreement vs null (Step 5).
6.  Biological annotation and graded links (Step 7).
7.  **Loose or unknown connections — the experiment's findings**: every D/U link, every factor with no coherent biology, every association whose factor has no documented link to the variable.
8.  **Confidence summary per factor**: criterion → evidence → rating.

| Criterion | Evidence | strong / moderate / weak |
|---|---|---|
| Variance | R² per view, shared vs specific | ≥ 5 % in ≥ 2 views / ≥ 1 % in ≥ 1 view / below |
| Robustness | Step 2 median best-match |r| | stable / moderate / fragile |
| Not an artefact | covariate |r|, single-sample check | both clean / one flagged / both flagged |
| Coherence | weight tails, enrichment surviving correlation-adjusted test | coherent + surviving / coherent / diffuse |
| Biology | share of A/B links among the factor's modules | ≥ 30 % / some A–C / mostly D–U (excluded factor → "excluded") |
| External association | FDR hits per set; agreement beyond null | both sets + beyond null / one set / none (excluded factor → "excluded"; kept factor with no rows → "not tested") |

(All bands are protocol conventions, not published thresholds; state that in the report.) Overall statement in two or three sentences per factor, then one for the model.

## Step 9 — Reader document

Second document, per `feedback_interpretation_two_docs`: for readers of mixed background. Reads saved results only (fit, interpretation tables, association tables, optional version comparison and univariate hit list); never refits. Plots + prose only (user 2026-12-13): no code, no tables, no console output (`echo = FALSE`, `results = "hide"`); the numbers behind the prose go to `res_<summary_run>/<summary_run>_*.csv` and session info to a txt file. Short paragraphs; figures carry the story; proteins "readable name (code)".

Sections (template `multi-omic-brain/protocols/mofa_summary_template.Rmd`):
1.  Introduction: disease, data, MOFA in plain words (hidden axes found without the outcome, then compared with it).
2.  Which axes did MOFA find: variance map (factor × data type; axes not followed further marked in the row label); stability, one-sample and kept status in prose (from `_axes_side_by_side.csv`). Excluded factors (Factor Status) are not shown or mentioned anywhere in the reader document, not even as a count.
3.  What moves together: top weighted features per axis by theme (annotation functional groups once Step 7 exists), univariate flags; the strongest cross-platform pair per axis as a scatter coloured by axis score.
4.  Do the axes track the external variables: rho per factor × variable per replicate set with the nominal boundary, counts against chance, replicate agreement against the shuffled null.
5.  Biology ranked by evidence: confidence per axis in prose; when graded links exist, tiers as DIABLO's reader doc (known A/B vs new × univariate flags) as a stacked bar per axis, named links in prose.
6.  Robustness of the feature choice (only with a comparison file).
7.  Most interesting findings + next step.

Gating: no annotation → themes = data types, no tiers; no association tables → no external-variable section; no `compare_file` → no robustness section.


## Appendix A — Situation branches

| Situation | Change |
|---|---|
| No external variables | Step 5 skipped; confidence rests on Steps 1–4, 6–7 |
| One replicate set | Step 5.5 skipped |
| Replicate sets share the omics (e.g. two phenotype gradings, one omics sample) | One fit; agreement = robustness to the variable's measurement only |
| Multi-group MOFA | R² and associations per group; groups must be disjoint sample sets |
| Covariates as a view / not regressed | Step 1 covariate check becomes a headline; a covariate-dominated factor is reported as such |
| Force-retained features | Step 3 share; if they came from the same samples' association with the Step 5 variables, Step 5 is partly circular → flag; record their provenance in Step 0 |
| Signatures / label-derived features in a view | Step 3 dominance check mandatory |
| Missing data in views | MOFA handles it natively; report per-view sample coverage in Step 1 |
| Poorly annotated view (e.g. NMR lipoproteins) | No enrichment; Step 7 grades by platform group; expect more U |

## Appendix B — Script layout

Step 5 may live in its own numbered association script; the interpretation script then covers Steps 0–4 and 6–8 and reads the association tables for Steps 7–8. Map each project's inputs to files in project memory.

## References

-   Argelaguet R, et al. Multi-Omics Factor Analysis—a framework for unsupervised integration of multi-omics data sets. *Mol Syst Biol*. 2018;14:e8124. doi:10.15252/msb.20178124
-   Argelaguet R, et al. MOFA+: a statistical framework for comprehensive integration of multi-modal single-cell data. *Genome Biol*. 2020;21:111. doi:10.1186/s13059-020-02015-1
-   Cantini L, et al. Benchmarking joint multi-omics dimensionality reduction approaches for the study of cancer. *Nat Commun*. 2021;12:124. doi:10.1038/s41467-020-20430-7
-   Frost HR, et al. Principal component gene set enrichment (PCGSE). *BioData Min*. 2015;8:25. doi:10.1186/s13040-015-0059-z
