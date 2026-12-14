---
name: convention_coldata_leftjoin_subject_id
description: Merge per-subject metadata into colData(sce) by subject ID key (e.g. subject_id) via left_join with explicit rownames save/restore; build key as data.frame not cbind
metadata:
  type: user-feedback
---

Merge per-subject metadata into `colData(sce)` keyed on the subject ID column (e.g. `subject_id`):

    sce_rownames <- rownames(colData(sce))
    colData(sce) <- DataFrame(left_join(as.data.frame(colData(sce)), key_df, by = "subject_id"))
    rownames(colData(sce)) <- sce_rownames

Build the key table with `data.frame()`, not `cbind()` — `cbind` coerces numeric columns to character via the character ID column.

**Why:** User preference — explicit rownames save/restore is readable and ensures patient/sample order stays correct through the join. `left_join` preserves the left table's row order but drops rownames; restoring them re-anchors sample identity to the SCE columns.
Same rownames-restore discipline applies after any rownames-dropping op — see [[style_rowname_reindex_align]]. Extract-modify-reassign pattern → [[sce_container_convention]].
<!-- improve: add your own language or context here -->
**How to apply:** Any merge into colData by subject ID → save rownames, left_join on `as.data.frame(colData(sce))`, wrap back to `DataFrame`, restore rownames. Keep the ordering-safety code even when it looks redundant. Any other operation that drops rownames → restore them from the ID column on the very next line, before anything positional happens.
<!-- improve: your shorthand or trigger condition -->
