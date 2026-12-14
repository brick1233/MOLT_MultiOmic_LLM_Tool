---
name: style_rowname_reindex_align
description: Align two objects by reindexing the subordinate on the reference's rownames — b <- b[rownames(a), ] — then read/bind positionally; key-column joins are the fallback
metadata:
  type: user-style
---

Default alignment idiom is reindexing on rownames: `b <- b[rownames(a), ]`, after which the two are read or `cbind`ed positionally. Used frame-vs-frame, matrix-vs-matrix, and scaled-vs-unscaled alike. A key-column `merge`/`left_join` is the fallback for genuinely differing key sets, not the first reach.

**Why:** rownames are the load-bearing feature/sample key throughout these objects, so reindexing states the alignment in one line and makes a positional `cbind` afterwards safe. It also fails visibly — a missing key yields an `NA` row rather than silently dropping or duplicating rows the way a join can.
<!-- improve: add your own reasoning here -->
**How to apply:** two objects need to line up → reindex the subordinate on the reference's `rownames()`, then assert with a named `stopifnot` ([[style_defensive_checks]]) before any bind. After a `merge`/`read_csv` that DROPS rownames, re-establish them from the ID column immediately. Keep `topTable(sort.by = "none")` so the fitted order survives to be reindexed ([[limma_toptable_reading]]).
<!-- improve: your shorthand or trigger condition -->
