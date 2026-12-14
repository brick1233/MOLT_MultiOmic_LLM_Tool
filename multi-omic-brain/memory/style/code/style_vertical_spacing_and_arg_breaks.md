---
name: style_vertical_spacing_and_arg_breaks
description: Code layout - blank lines between steps, lines under ~100 chars, long calls one argument per line at the commas (2-space continuation), `[ , j]` empty index
metadata:
  type: user-style
---

Code must breathe; dense text-on-text unreadable to user (2026-11-13). Observed in user's case-control modeling and baseline-averaging scripts:
- Blank line between steps inside a chunk; 2-3 blank lines between groups of steps. Blank line after a `for (...) {` opening brace.
- Lines under ~100 characters. Call with several args / long line -> break at the commas, one argument per line, closing `)` on own line (`lmFit(` / `assay(sce, "logcounts"),` / `design = design,` / `weights = sce$weights,` / `robust = TRUE` / `)`). Same for `cat()`, `data.frame()`, `optim()`, function signatures. Continuation lines (incl. `ggplot2` `+` chains) indented 2 spaces.
- One space each side of `<-`, `=` (in args) and binary operators; one space after every comma.
- Empty index written with space before comma: `sce[ , idx]`, `x[ , j]`, never `x[, j]` (overrides analyzr "no space inside `[`").

**Why:** user scans code; whitespace marks step boundaries, one arg per line shows each argument at a glance.
**How to apply:** every R chunk written for user. Short calls (1-2 args, fits easily) stay one line. Supersedes old "model-fit call stays dense one-liner" note in [[user_coding_style]].
<!-- improve: your hard line-length limit, if any -->
