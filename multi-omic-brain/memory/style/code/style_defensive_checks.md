---
name: style_defensive_checks
description: Defensive checks stay in the final script — named full-prose stopifnot (ERROR:-prefixed, *_CHECK staging, soft cat variant in sweep loops), dim before/after subsets, order-match sum(!=) must be 0, table() after recode, print what was dropped, spot-check a known value; never wrap checks in a pass/fail function
metadata:
  type: user-style
---

After any operation changing size, order or structure of an object, explicit check on the next line. Part of the code, not polish — they stay in the final script; document assumptions, catch silent errors before they propagate.

Named guards:
- Every `stopifnot()` keyed by a full-prose failure message describing exactly what misaligned — `stopifnot("ERROR: res row order does not match sce rownames!" = identical(rownames(res), proper_row_order))` — never a bare unnamed predicate.
- Complex condition → stage a negative-sense `*_CHECK` predicate, then assert its negation: `<invariant>_violated_CHECK <- any(<object> != 0)` → `stopifnot("...values > 0" = !<invariant>_violated_CHECK)`.
- Preferred message: `ERROR:`-prefixed, names offending variable(s)/column, points upstream. User templates: "ERROR: <var1> is not identical to <var2>. Check upstream processing", "ERROR: NAs exist in this column: <col1>."
- SOFT sibling for per-item sweep loops: same invariant staged as named boolean from chained `identical()`, then `else` branch NULLs the result object and `cat("ERROR: ...")` instead of halting — one bad contrast doesn't kill the loop or knit. Message ALL-CAPS, unpunctuated. Per-file mode for loop-internal checks only, NOT a replacement: pre-fit and pre-write invariants still use `stopifnot` (large majority of guards).

Printed checks (raw numbers land in the knit log, auditable):
- `dim()` before AND after subsetting/merging (`nrow()` when only rows matter): `dim(dat)` → `dat <- dat[sample$<sample_key>, ]` → `dim(dat)`.
- Order/index match → `sum(rownames(sample) != rownames(dat))  # must be 0`; repeat after any join or reorder, before proceeding.
- `table()` after recoding or filtering: `table(sel)` before `d[ , sel]`; `table(sce$<arm_col>, sce$<time_col>)` after merging metadata.
- Print WHAT was removed, not just how many: `d$samples[which(!sel), ]`, `print(outliers)` before removal.
- Spot-check a known value: `<feature_annot>$<annot_col>[<feature_annot>$<feature_id_col> == "<known_id>"]` before cleaning.
- NEVER absorb checks into a function returning pass/fail — `dim()`/`table()`/`sum()` must print. (Also [[style_no_helper_functions]].)

Comments on checks: at most one `# yep, ...` line → [[style_comment_voice]]. Alignment idiom checked → [[style_rowname_reindex_align]]; SCE subsetting → [[sce_container_convention]].
<!-- improve: your preferred message prefix / wording; which printed checks you want kept vs trimmed in final scripts -->
