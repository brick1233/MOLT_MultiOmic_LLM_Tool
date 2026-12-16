# DIABLO Results Interpretation Protocol

Version 1.3 (2026-12-13; interpretation script gets its own number, no `_1` sub-number). Project-agnostic. **Pipeline: `multi-omic-brain/protocols/diablo_interpretation_template.Rmd`** (copy per project; Runbook step 4). Project-specific runs, numbers and file mappings live in project memory (`multi-omic-brain/memory/projects/<project>/`), never here.

## Status

| Step | Written | Run end-to-end on real data |
|---|---|---|
| 0 Frame | yes | yes |
| 1 Summary stats | yes | yes |
| 2 Sample clustering + permutation null | yes | yes (100 permutations cached) |
| 3 Feature robustness | yes | yes |
| 4 Sister runs | yes | yes |
| 5 Modules | yes, revised after run (raw r, not model similarity) | yes |
| 6a/6b Feature annotation + functional groups | yes | yes (sources spot-checked) |
| 6c Link grading | yes | yes (a first attempt was stopped by an API safeguard flag → stopped-agent rule); A/B sources spot-checked |
| 7 Agent briefs | yes | yes (per-block agents + connector) |
| 8 Report + interpretation prose | yes | tables/plots yes; prose placeholders `INTERP_*` not yet filled on a real run |

## Runbook (new session)

Follow in order. Each step names its output. Stop and ask the user where marked.

1.  **Read context.** The project README, the project memory (`multi-omic-brain/memory/projects/<project>/MEMORY.md`), the final DIABLO script, and this protocol. Methods atoms: `diablo_result_interpretation`, `diablo_implementation`, `multiomics_integration_limitations`.
2.  **Fix the frame (Step 0).** Name the final run and its sister runs, and why the final run is final. **Ask the user if unclear.** Record the outcome, design weight, covariate handling, label-derived features and error-reading rules.
3.  **Check the inputs exist** (table above) for the final run and each sister run. Missing perf → re-run with the final script's exact settings; never change them.
4.  **Copy the template** `multi-omic-brain/protocols/diablo_interpretation_template.Rmd` to `<version_dir>/analysis/<NN>_interp<final_run>_<final-script-name>.Rmd`, NN = next free script number in the version. The name must start with `<NN>_interp<final_run>`: the knit hook names the output dir `res_<NN>` after it, and a guard checks it. Edit only:
    -   the YAML `title` / `subtitle` / `author` (EDIT placeholders; the user names the author) and `params` (`version_dir`, `interp_run` = NN, `final_run`, `sister_runs`);
    -   the `Project Config` chunk: outcome label, CV settings, signatures, annotation rowData + ID columns, derived-feature pattern. Load the input bundle there if annotation is needed;
    -   the `Question and Decisions` prose;
    -   the `INTERP_*` placeholders (later, Step 10).

    Everything else is derived. K classes, chance BER, band scaling, sister-comp matching, missing baseline, and no sister runs are all handled. The template was tested 2026-12-13 on a real 2-class project run (identical numbers to the hand-built interpretation) and on mixOmics `breast.TCGA` (3 classes, 3 blocks, no annotation).

    Inputs per run, in `<version_dir>/results/res_<run>/`: `<run>_block_splsDA_final.RDS` (list(tune, model, design, ncomp)) and `<run>_block_splsDA_perf.RDS` are required. `<run>_block_plsDA_perf.RDS` and `<run>_selectVar_<block>.csv` (feature → feature_id) are optional. Needs ncomp ≥ 2.
5.  **Render** with a scratch script in `/private/tmp/` (no multi-line `-e`):

    ```r
    rmd_file <- "./analyses/<project>/<version>/analysis/<NN>_interp<final_run>_....Rmd"
    out_dir  <- "./analyses/<project>/<version>/results/res_<NN>"
    args     <- commandArgs(trailingOnly = TRUE)
    rmarkdown::render(input = rmd_file, output_dir = out_dir, params = list(run_permutation = length(args) > 0 && args[1] == "perm"), envir = new.env())
    ```

    Run `Rscript /private/tmp/<script>.R` and grep the log for `Error` / `Output created`. To read printed values, `knitr::purl` the Rmd to `/private/tmp/` and `source(..., echo = TRUE, print.eval = TRUE)` it.
6.  **Permutation null (optional).** Render once with the `perm` argument, in the background. Cost scales with permutations × repeats × folds × n / workers (100 permutations is minutes to tens of minutes); record the timing in project memory. Cached as `<NN>_permutation_null.RDS`; later renders read it back.
7.  **Feature annotation (Step 6a/6b).** The render writes `<NN>_features_for_annotation.csv`. Launch the per-block research agents in parallel, in one message, using the Step 7 brief. Scope them by block (split proteins by comp if > 40). Each writes `/private/tmp/mo_scratch/annot_<block>.csv` with the 6d columns. Then:
    -   Merge them into `info/<NN>_feature_annotation_curated.csv`. Use `read.csv(..., check.names = FALSE)`: `function` is an R reserved word and is renamed to `function.` otherwise.
    -   Guard that the annotation covers exactly the selected features and that no functional group is NA.
    -   Spot-check ≥ 20 % of source URLs yourself.
8.  **Re-render.** Once the curated annotation exists, the render writes the grading inputs `<NN>_grading_input_group_pairs.csv` and `<NN>_grading_input_strong_pairs.csv`. The template runs in three stages, gated on files:
    -   **no annotation:** Steps 1–5 + confidence;
    -   **annotation present:** adds functional groups and the grading inputs;
    -   **connections present:** adds grading and the loose/unknown links.
9.  **Link grading (Step 6c).** Launch the connector agent with those two files plus the annotation. **If the agent is stopped (e.g. an API safeguard flag), do not do its grading yourself. Report it to the user and offer manual grading.** The result goes to `info/<NN>_module_connections_curated.csv`; the grading sections run only when it exists.
10. **Re-render, then write the prose.** Replace every `INTERP_*` placeholder with an interpretation written from the actual output. Pin key values inline (`# 0.234`). Follow the language rules.
11. **Review.** Run the `work-reviewer` agent on the Rmd and the HTML against this protocol.
12. **Record.** Add a README `## Versions` line for the `<NN>_interp<final_run>` script. Propose memory atoms via `concise-memory` (show the text first).

### Known pitfalls (from the reference run)

-   `circosPlot` similarity groups features by component, not biology. Modules use raw r (Step 5).
-   Inside an `if` block in a chunk, nothing auto-prints. Wrap values and ggplots in `print()`.
-   `ifelse()` evaluates both branches. An object missing in one branch breaks it; use `if`/`else`.
-   `auroc(model, roc.comp = ncomp)` returns every comp up to `ncomp`, and draws plots; wrap it in `pdf(file = NULL)` / `dev.off()`. Do not report its p-values; they are computed on training data.
-   `perf()$features$stable[[rep]][[block]][[comp]]` only lists features picked in that repeat; absent = 0.
-   The Europe PMC article pages (europepmc.org) return 403 to fetch tools; use the REST API (`www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:<pmid>%20AND%20SRC:MED&resultType=core&format=json`). hmdb.ca blocks fetches; reactome.org was unreachable 2026-12-12. Reactome IDs can come from UniProt cross-references.
-   Check the coding direction of genetic scores with the user before interpreting their sign (a score can be coded so that high score = low analyte).

## Purpose

This protocol reads a fitted DIABLO model (`mixOmics::block.splsda`) after the fact. It produces four things:

1. A confidence grade for the model, built from summary statistics and from how well the samples cluster in each modality.
2. A sensitivity read against the sister runs (earlier trials, other model forms, other preprocessing), if any exist.
3. A descriptive map of the selected features onto known biology, including up/downstream relations between pathways.
4. An explicit list of feature groupings that have loose or unknown biological connections.

It does not re-fit or re-tune the model. It does not run formal enrichment (ORA/GSEA). DIABLO gives no per-feature p-values, and keepX panels are too small for gene-set statistics. Biology is described, not tested.

## Language rules (apply throughout)

-   The data are always **the experiment's results**. The experiment has the results; the results may be novel.
-   Never discard or downweight an association because it lacks a known mechanism. An unexplained grouping is a finding. Report it.
-   Correlation is not regulation. A cross-block link says the features co-vary in these samples. It does not say one drives the other.
-   Every biological claim carries a source (database entry URL or literature DOI/PMID). No source → grade U.
-   Error rates from `tune` + `perf` on the same data without an outer hold-out are optimistic. Say so wherever an error rate is quoted.
-   **Near-significant results get attention.** The 0.05 cutoff is a convention, not a boundary in the data. A result with nominal p < 0.05 AND 0.05 ≤ adjusted p < 0.10 (e.g. 0.051) = "near-significant": report the exact adjusted p, name it in the results and the summary as a possible signal, and give it the same robustness checks as a hit (rank rerun, leverage, direction agreement with other arms). Never call it significant and never count it among the hits; label it separately in tables and plots. Same for interaction or set-level tests. Memory: `stat_near_significance_attention`.
-   **Clear nulls inform too.** A test far from significance (large p, effect near 0, tight interval) does not prove no effect, but it points to an axis that is likely unrelated or not clearly affected. Say so as a hypothesis ("looks unrelated here; a small effect cannot be ruled out"), not as absence.

## Required inputs

| Input | Typical file | Used in |
|---|---|---|
| Final model bundle | `0X_block_splsDA_final.RDS` = list(tune, model, design, ncomp) | all steps |
| Final model perf | `0X_block_splsDA_perf.RDS` (`perf(..., nrepeat ≥ 10)`) | 1, 3 |
| Non-sparse baseline | `0X_block_plsDA.RDS`, `0X_block_plsDA_perf.RDS` | 1 |
| selectVar tables | `0X_selectVar_<block>.csv` with `feature_id`, `label`, `signature` | 3, 4, 6 |
| Feature annotation | the input bundle's rowData (IDs: UniProt / Entrez / HMDB / KEGG / platform pathway columns) | 6 |
| Sister runs | same files for each earlier run | 4 |
| Question statement | project README, project memory, the final script's header | 0 |

If the perf object was not saved, re-run `perf` with the same folds/nrepeat/dist/seed as the final script. Never change the settings.

## Step 0 — Frame the question

Record, in the script header, before any output:

-   **Outcome**: levels, counts, type (binary / multiclass / ordinal treated as nominal). Chance error = 1 − 1/K for balanced K classes. BER chance = 1 − 1/K regardless of balance.
-   **Aim**: read from the design matrix and the README.
    -   Off-diagonal design ≥ 0.5 → the aim includes cross-omic correlation. Interpretation weighs modules (Step 5) as heavily as discrimination.
    -   Design ≤ 0.1 → the aim is discrimination. Modules are secondary; cross-block links will be weaker by construction.
-   **Covariate handling**: retained as a block, regressed upstream, or ignored. Regressed covariates cannot appear among the features. Retained ones can, and confound the read if they dominate.
-   **Label-derived features**: signatures or scores built against the outcome. Flag them. They leak the label.
-   **Final run and sister runs**: take them from the project README and memory. The final run exists for a reason. Sister runs are sanity/sensitivity checks, not competitors. **If it is unclear which run is final, or why, ask the user before proceeding.**
-   **Reading rules for error**: which vote (Majority / Weighted) and which comp the project quotes. Default: WeightedVote, `centroids.dist` (or whatever `dist` the tune used), all comps reported, comp1 headlined. A project may override (e.g. comp1 only when comp2 is a known non-outcome axis).

## Step 1 — Summary statistics

Report as one table plus short prose:

-   n, class counts, blocks × features, keepX per block × comp, ncomp, design, scale.
-   Number of selected features per block (union over comps) and the share that are label-derived.
-   Error per comp: overall BER, MajorityVote and WeightedVote, mean ± SD over repeats. Per-block error per comp.
-   Sparse vs non-sparse baseline: if the sparse model is much worse than `block.plsda`, keepX is too small or the signal is diffuse. If it is much better, the signal sits in few features, but part of the gain is selection optimism: keepX was tuned on the same CV folds that `perf` re-uses.
-   AUROC per block per comp (`auroc`). These are training-data AUCs; read them as separation, not prediction.
-   `prop_expl_var` per block × comp. Low explained variance (< 5 %) with good separation means a narrow, outcome-specific axis inside a large block. That is normal for sparse models; say so.

Rating:

| Grade | WeightedVote BER at the headline comp |
|---|---|
| strong | < 0.15 × K/2 |
| moderate | 0.15–0.30 × K/2 |
| weak | 0.30–0.40 × K/2 |
| ≈ chance | > 0.40 × K/2 |

(K/2 scales the bands for multiclass outcomes; binary K = 2 → bands as written.) These bands are a protocol convention, not a published threshold. State that in the report.

## Step 2 — Sample clustering within each modality

The question here is whether each block separates the classes on its own, and whether the blocks agree.

1.  **Per-block score plots**: comp1 × comp2 scores per block, coloured by outcome, with class ellipses. Plus the consensus (mean of block scores).
2.  **Silhouette width** of the outcome classes on the comp1–comp2 scores of each block (Euclidean, `cluster::silhouette`). Mean per block and per class. Read: > 0.25 = classes form visible groups; 0–0.25 = overlapping; < 0 = no grouping. Supervised scores always flatter the classes; silhouette here measures how much, block by block.
3.  **Between-block component correlation** (what `plotDiablo` shows): Pearson r of the comp-k scores between every pair of blocks. High r (> 0.6) = the blocks share the axis. Low r = one block carries the separation alone.
4.  **Unsupervised check**: PCA on each full block (all measured features, scaled), PC1 × PC2 coloured by outcome, plus silhouette on PC1–PC2. If the outcome is visible without supervision, the signal is dominant in that block. If it is not, the DIABLO axis is a minor direction in the block. Both are valid; the second is the common case.
5.  **Permutation null (optional, gated, cached)**: permute Y, refit `block.splsda` with the final keepX and design, run `perf` with fewer repeats, record WeightedVote BER. Report the observed BER against the null distribution as an empirical tail fraction. Caveat: keepX is not re-tuned under the null, so the null is optimistic (too low), and the comparison is favourable to the observed model. Gate behind a parameter; cache the RDS.

## Step 3 — Feature robustness

-   **Selection stability**: `perf(...)$features$stable[[nrep]][[block]][[comp]]` holds the per-repeat selection frequency over folds. Average over repeats. Report the frequency of every selected feature. Read: ≥ 0.8 stable, 0.5–0.8 moderate, < 0.5 fragile. Fragile features are still part of the experiment's results. Mark them, do not drop them.
-   **Label-derived dominance**: share of the block's squared loadings (sum loading² over signature rows / sum over all rows, as the template computes) carried by signatures / label-derived scores per comp. If > 50 % on the headline comp, the block's contribution is mostly a restatement of the label. Recommend a rerun without them before any claim about that block's other features.
-   **Duplicates and derived features**: same analyte on two platforms, ratios built from selected features, multiple aptamers for one protein. These inflate cross-block correlation and split loadings. List them.
-   **Loading direction**: sign of loading + `contrib = "max"` group = which class the feature is higher in. Tabulate per comp.

## Step 4 — Sensitivity against sister runs

Skip with a one-line note if there are no sister runs.

For each sister run versus the final run:

-   Settings table: outcome, covariates, blocks, features per block, keepX, design, folds, nrepeat, error.
-   **Feature overlap**: Jaccard index of selected `feature_id` per block per comp. Read 0 = different features; > 0.3 = substantial overlap for sparse models.
-   **Sign concordance**: for shared features, fraction with the same loading sign on the matched comp.
-   **Score concordance**: the runs share samples, so correlate the consensus scores comp by comp. |r| > 0.8 = same axis. Component signs are arbitrary; use |r|.
-   **Matching comps**: when the outcome differs (e.g. 4-level vs binary), components do not map by index. Match each final-run comp to the sister comp with the highest |r| of consensus scores.
-   Interpretation: agreement across runs that differ in preprocessing or model form supports the final run's axis. Disagreement is reported with the reason the final run was preferred (from Step 0). The final run is not re-chosen here.

## Step 5 — Data-driven feature modules

-   Two measures, both on the model's scaled block data (`model$X`):
    -   **Model similarity**: the quantity `circosPlot` / `network` draw (González 2012). Per block, correlate the selected features with that block's components. The similarity of two features is the product of their correlation profiles. `circosPlot` returns this matrix invisibly; check a hand-built copy against it.
    -   **Raw Pearson r**: the data's own correlation, outside the model.
-   The similarity is built through the components. In practice it groups features by the component they were selected on (seen: similarity communities = exactly comp1 vs comp2). Use it for the circos view only. **Build modules on raw r.**
-   Report the number of cross-block pairs above 0.7 (circos cutoff, Singh 2019) and above 0.4 (network cutoff, Singh 2019), for both measures. Also report how far the two agree (r of sim vs raw r over cross-block pairs).
-   Build a graph: nodes = selected features, edges = raw |r| ≥ 0.4, within and across blocks. Communities by edge betweenness (`igraph::cluster_edge_betweenness`, as in `mixOmics::network`). Features with no edge are "unlinked", each its own module. Blocks with no edges to other blocks (common for genetic scores) form their own modules; their link to the rest exists only through the shared component. Report their strongest sub-cutoff cross-block r.
-   Per module: members, blocks spanned, comp of selection, mean |r|, strongest cross-block edge. Modules spanning ≥ 2 blocks are the cross-omic findings.
-   These modules are the experiment's grouping. They are annotated in Step 6, never pruned by it.

## Step 6 — Biological annotation (descriptive)

### 6a. Feature annotation

For each selected feature, record: official name; primary ID (UniProt for proteins; HMDB / KEGG compound / PubChem for metabolites; score definition for PRS/clinical); function (one line, from UniProt "Function" or HMDB description); pathways (KEGG map IDs, Reactome R-HSA IDs, platform pathway columns such as Metabolon `SUB_PATHWAY` or Nightingale `Group`); tissue/disease context relevant to the outcome; source URLs.

Sources, in order of preference: UniProt, KEGG, Reactome, HMDB, Gene Ontology, platform annotation columns, PGS Catalog / GWAS Catalog for genetic scores, then peer-reviewed literature (PubMed / Europe PMC). Never cite a source not opened.

### 6b. Functional groups

Large modules make pair-by-pair grading impractical (a 60-feature module has ~1800 pairs). Add one layer:

-   Each feature gets one `functional_group` tag from a shared vocabulary (e.g. "glycolysis/gluconeogenesis", "fatty acid synthesis", "lipoprotein/cholesterol transport", "complement cascade", "unknown/poorly characterised"). The research agents assign it with the annotation.
-   Within each module, tabulate the groups per block.
-   Grade every pair of **functional groups** that co-occur in a module across blocks (the connector agent's task). Every cross-block edge inherits the grade of its group pair. Edges between two features of the same group are grade A by construction only if the group is a pathway; otherwise grade them as pairs.
-   Specific feature pairs that the data puts at |r| ≥ 0.7 across blocks are graded individually as well.

### 6c. Link grading

One grade per group pair or feature pair, the strongest supported:

| Grade | Meaning | Example |
|---|---|---|
| **A Direct** | Shared canonical pathway, or a direct molecular relation: enzyme–substrate/product, ligand–receptor, carrier–cargo, precursor–product | RBP4 – retinol (carrier–cargo) |
| **B Adjacent** | Upstream/downstream in a connected chain, ≤ 2 steps, through named intermediates | glucose → (hexokinase, glycolysis) → pyruvate → (pyruvate dehydrogenase) → acetyl-CoA |
| **C Shared context** | Same physiological process, tissue, or disease association, from literature; no molecular chain | two proteins both reported in the same cell type of the affected tissue |
| **D Loose** | Only broad class co-membership | "both lipids" |
| **U Unknown** | No documented connection found | — |

Rules:
-   Up/downstream relations count. A pathway that feeds another (e.g. glycolysis → acetyl-CoA → fatty acid synthesis) links its members at grade B even though no single pathway map contains both.
-   Grade C needs a citation that names both features (or their genes) in the same context.
-   A grade is about documented biology, not about the strength of the correlation. A |r| 0.9 pair can be U.
-   Summarise per module: counts and fraction of pairs per grade; dominant shared pathways/functions; a one-sentence description of what the module does in known biology, or "no shared function documented".
-   No p-values, no enrichment statistics. Counts are descriptive.

### 6d. Reproducibility of annotation

Annotation is researched once, written to curated CSVs in the project's `info/`, and read by the Rmd. Knitting needs no network. Columns:

-   `<prefix>_feature_annotation_curated.csv`: `feature, feature_id, block, official_name, primary_id, function, pathways, functional_group, context, source_urls, verified`.
-   `<prefix>_module_connections_curated.csv`: `level` (group / feature), `item_a, item_b, grade, relation, mechanism, source_urls, verified`. Group-level rows name two functional groups; feature-level rows name two features.

Every row with grade A/B/C has at least one URL. Record the date researched in the file header row or a sidecar note.

## Step 7 — Subagent research brief (template)

Use parallel agents, one message, scoped narrowly. Each gets: the list of features (IDs + labels + block), the study outcome in one sentence, the grading table above, the output column spec, and these instructions:

> Research each feature in official sources (UniProt, KEGG, Reactome, HMDB, GO, PGS/GWAS Catalog, PubMed). Open every source you cite; do not cite from memory. Return rows in the exact column spec. When no connection is documented, return grade U with `relation = "none documented"`. Do not omit features. Do not soften an unknown link into a loose one. Mark any claim you could not verify with `[unverified]`.

Suggested split: one agent per omic block (proteins, split by comp if > 40; metabolites + lipoproteins; genetic scores), run in parallel. Then one **connector** agent that receives the modules, the per-feature annotation and the cross-block group pairs, and searches specifically for up/downstream chains between them. Study-built signatures are not web-researched; they are annotated from the study's own definition.

Anchor mode (one anchor feature, no modules; `multi-omic-brain/protocols/anchor_synthesis_protocol.md`): the connector grades the anchor × each functional group, one row per group, with `module` = `item_a` = anchor and `item_b` = group; same columns, A–U scale and spot-check.

The orchestrator then: spot-checks ≥ 20 % of URLs (and every A grade), resolves conflicts between agents (stronger documented grade wins, with both sources kept), and writes the curated CSVs.

## Step 8 — Report

Sections in the knitted Rmd, each ending with an **Interpretation** paragraph written from the actual output:

1.  Question and decisions (Step 0).
2.  Summary statistics and rating (Step 1).
3.  Sample clustering per modality (Step 2).
4.  Feature robustness (Step 3).
5.  Sister-run sensitivity (Step 4).
6.  Modules (Step 5).
7.  Biological annotation and graded links (Step 6). Plots: module × pathway/function tile map; module network coloured by block, edges by grade.
8.  **Loose or unknown connections — the experiment's findings.** Every D and U link, and every module with no A/B/C link, listed explicitly with its correlation and stability. These are reported to the user directly, not buried.
9.  **Confidence summary**: table of criterion → evidence → rating (error vs chance, per-block silhouette, block agreement, stability, label-derived dominance, sister-run concordance, biological coherence). Overall statement in two or three sentences.

## Appendix A — Question-type branches

| Situation | Change to the protocol |
|---|---|
| Multiclass outcome (K > 2) | Silhouette per class; error bands scaled by K/2; per-class error from `error.rate.per.class`; components may each separate a different class pair, so read loadings with `contrib = "max"` per comp |
| Design ≤ 0.1 (discrimination aim) | Step 5 weighted down; cross-block |r| expected lower; do not read weak modules as absent biology |
| Design ≥ 0.5 (correlation aim) | Step 5 is a headline section; between-block component r is a primary confidence criterion |
| Covariates retained as a block | Report their share of loadings; if dominant, the outcome axis may be a covariate axis |
| Covariates regressed upstream | Note the regression was fit outside CV; covariate effects are absent by construction |
| Label-derived features present | Step 3 dominance check is mandatory; mark them in every table and plot |
| Only one run (no sisters) | Step 4 skipped with a note; confidence rests on Steps 1–3 |
| Test set available | Add `predict()` on the test set, and test samples on the training score plots (Step 2) |
| Non-human or poorly annotated features | Expect more U grades; say that U reflects annotation gaps as much as biology |

## Appendix B — Step → Rmd section map (reference implementation)

| Step | Rmd section |
|---|---|
| 0 | `# Question and Decisions` |
| 1 | `# Summary Statistics` |
| 2 | `# Sample Clustering Within Modalities` |
| 3 | `# Feature Robustness` |
| 4 | `# Sensitivity: Sister Runs` |
| 5 | `# Cross-omic Modules` |
| 6 | `# Biological Annotation` |
| 8 | `# Loose or Unknown Connections` and `# Confidence Summary` |

## References

-   Singh A, et al. DIABLO: an integrative approach for identifying key molecular drivers from multi-omics assays. *Bioinformatics*. 2019;35(17):3055-3062. doi:10.1093/bioinformatics/bty1054
-   Rohart F, et al. mixOmics: An R package for 'omics feature selection and multiple data integration. *PLoS Comput Biol*. 2017;13(11):e1005752. doi:10.1371/journal.pcbi.1005752
-   González I, et al. Visualising associations between paired 'omics' data sets. *BioData Min*. 2012;5:19. doi:10.1186/1756-0381-5-19
-   Rousseeuw PJ. Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. *J Comput Appl Math*. 1987;20:53-65. doi:10.1016/0377-0427(87)90125-7
