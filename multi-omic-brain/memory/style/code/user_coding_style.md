---
name: user_coding_style
description: User's R formatting fingerprint — avoid self-authored regex (user regex exempt), descriptive names, `<-`/`=` split, named parameters not magic numbers, for-loops/preallocate, aligned assignment, snake-outside/camel-inside compound names, *_levels/*_cols/*_mets/*_dir suffixes, fit/efit/cfit limma stage naming, singular loop vars, base-R with one-off pkg:: only
metadata:
  type: user-style
---

User's R style — template for code written for them (mirror it; see [[feedback_base_on_example]]).

Standing rules:
- Avoid regex in code I author: use `strsplit`, `fixed = TRUE`, `startsWith`/`endsWith`, enumerated sets ([[style_selection_as_id_vectors]]). Why: LLM-invented regex hard to read, notorious for bad matches.
- EXEMPT: regex the user hands over → replicate verbatim, never rewrite to strsplit/startsWith/anchors. "If it worked before it will work with the same data." Rewriting working user regex adds risk + noise. Trigger: "use the regex I gave you", "that regex works", "don't rewrite my regex".
- Descriptive names (see compound-name pattern below).
- `<-` for top-level assignment; `=` only inside function argument lists.
- Parameters as named variables, never magic numbers buried in a call: `min.count.filter <- 10` then `filterByExpr(..., min.count = min.count.filter)`, not `min.count = 10` inline.

Observed formatting fingerprint:
- Explicit `for` loops over `lapply`/`sapply`/dplyr piping (loop lets intermediate objects be inspected); preallocate then fill by index (`for (i in seq_len(nrow(x)))` / `seq_along`), or iterate directly over level values (e.g. `for (subject_id in unique(sce$subject_id))`).
- Assignment operators column-aligned across consecutive lines — per-block (RHS of consecutive `$`-assignments aligned), not global.
- Comments (full prose, never compressed; `# -----` banners labeling pipeline stages; voice/register) → [[style_comment_voice]].
- Names are compound noun phrases: snake_case BETWEEN concepts, camelCase INSIDE each concept, so a multi-word concept stays one readable token (`res_baseCase_mets`, `res_glyCtrlCase_mets`, `metabolon_mets_ofInterest`, `serine_vs_washout_pltDir`).
- Name suffixes: `*_levels`, `*_cols`, `*_scaled`; plus `*_linear`/`*_bin` (dose/binarized recodes), `*_indx`/`*_idx` (subset index masks), `*_mets` (character vector of feature IDs, as opposed to `res_*`/`*_res` = a results data frame), `*_dir`/`*Dir`/`*_pltDir`/`*_path` (output directory string). Sequential working frames named `res`/`res1`/`res2`/`res3` as one value is progressively reshaped in a chunk.
- limma fit objects carry their correction stage in the name: `fit` = raw `lmFit` output, `efit` = after `eBayes()`, `cfit` = an `lmFit(block=, correlation=)` fit corrected for intra-subject correlation via `duplicateCorrelation`. `cfit` STAYS `cfit` through its own `eBayes()` step — the correlation correction is the more important marker and is not overwritten by the eBayes one. NOT limma's own vignette convention, where `cfit`/`fit2` denotes the `contrasts.fit()` output; `c` here means corrected, not contrasted.
- Loop variable named as the SINGULAR of the collection when iterating values (`for(coef in names(contrasts_shared))`, `for(potential_missing_met in potential_missing_mets)`); `i` / `*_index` only when iterating positions.
- Post-`model.matrix` colname cleanup: `sub()` with `fixed = TRUE` stripping the `sce$`-prefixed term, then `make.names()` — the stripped string is the full term (`sub("sce$Treatment_Timepoint", "", ...)`) where the design names one column, or just `sub("sce$", "", ...)` where several terms need it.
- Column-aligned assignment does NOT extend to the model-fit call. Long calls break one argument per line → [[style_vertical_spacing_and_arg_breaks]]. Never reformat user's own existing calls.
- `%>%` survives ONLY in display/table chains (kableExtra, `relocate`), never in data transformation; `case_when` absent entirely.
- Base-R / mirror existing idioms. No BLANKET namespacing, but DO qualify a one-off import whose package is not in that chunk's own library block — `limma::arrayWeights`, `ggpubr::stat_cor`, `scales::muted`; everything else unqualified.
- `get_last_plot()` is the spelling used for the graphics-state getter (both it and `last_plot()` are real ggplot2 exports).
- Guards via named `stopifnot` → [[style_defensive_checks]]; write new named SCE assays, never overwrite. Standard preamble → [[style_setup_chunk_boilerplate]].

Reference = user's own gold snippets / scripts they name as reference; later scripts read as corroboration, not a separate standard.
<!-- improve: promote/demote any script as the style reference as the pipeline grows -->
<!-- improve: any regex-flavor caveat; where the analyzr naming table (dots in names, single-letter temporaries) should or shouldn't apply -->
