---
name: style_selection_as_id_vectors
description: Selections are explicit ID vectors — enumerated named character vectors applied with %in%, or one rownames(df[cond, ]) vector per criterion combined with intersect/union/setdiff; only the vector subscripts the frame; pattern matching only for renaming/rowname parsing
metadata:
  type: user-style
---

Rows/columns are chosen by membership in an explicit ID vector, never by a pattern or a compound logical subscript:
- Fixed sets: declare a named character vector above the consuming code, apply with `%in%`.
- Criterion-based sets: each criterion becomes its own named ID vector — `<contrast>_sig_mets <- rownames(res_<contrast>[res_<contrast>$<contrast>_adj.P.Val < 0.05, ])` — combined with `intersect`/`union`/`setdiff` into a named result vector, which is then the only thing that subscripts the frame. `case_when` absent from the user's corpus.
- Pattern matching reserved for cosmetic renaming and parsing structured rownames into components — never for deciding which rows an analysis includes. Prefix/suffix genuinely the criterion → `startsWith`/`endsWith`, not an anchored pattern.

**Why:** constructive half of the avoid-regex rule ([[user_coding_style]]), which says what not to do without saying what replaces it. An enumerated set is auditable (read exactly what is in the analysis), diffable, and cannot silently widen when a new feature name happens to match. Each intermediate set is inspectable and countable on its own (`length()` = reportable number); selection reads as set algebra with named parts rather than a long `&`/`|` chain whose failure mode is a silent empty result. Named vectors are reusable downstream and exportable as the definition of a feature group.
<!-- improve: add your own reasoning here -->
**How to apply:** selecting features/rows/columns → enumerate in a named vector + `%in%`, or one named ID vector per criterion + set ops, subscript once. Name each vector for what it CONTAINS (`*_mets`). Do not collapse to a compound logical or reach for `case_when`/`dplyr::filter`. Using a pattern to rename or parse a composite rowname → say so. Labels built from these vectors → [[style_sentinel_label_then_overwrite]].
<!-- improve: your shorthand or trigger condition -->
