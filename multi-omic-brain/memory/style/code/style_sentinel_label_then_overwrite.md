---
name: style_sentinel_label_then_overwrite
description: Build a categorical column by assigning a sentinel default to the whole column, then overwriting in passes ordered broadest to most specific via ID-vector subscripts
metadata:
  type: user-style
---

Categorical/group columns are built by assigning a sentinel default to the entire column first (`NA`, `"Not Sig."`, `"Not selected"`), then overwriting in successive passes ordered broadest → most specific, each pass subscripting with a precomputed ID vector. The most specific label is assigned LAST so it wins — e.g. a "Both" category overwrites the two single-membership labels. A row-level `ifelse`/cascade is used only when the value depends on a condition rather than on membership in a precomputed set.

**Why:** every row is guaranteed a value (no silent `NA` holes from an incomplete condition set), the precedence is explicit in the statement order rather than hidden in nested conditions, and each pass reuses an ID vector that already exists and has been counted.
<!-- improve: add your own reasoning here -->
**How to apply:** building a significance/group/label column → sentinel default, then overwrite passes broadest-first with the overlap category last. Say in a comment that the last write wins, since the ordering is load-bearing and easy to break by reordering lines. Pairs with [[style_selection_as_id_vectors]] for the vectors.
<!-- improve: your shorthand or trigger condition -->
