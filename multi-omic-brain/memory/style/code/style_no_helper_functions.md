---
name: style_no_helper_functions
description: Never factor repeated work into a function — flat line-by-line code, no wrapper functions; duplicate the block and swap the input; each copy re-declares its own locals so it runs standalone
metadata:
  type: user-style
---

Repeated work is DUPLICATED, not abstracted into a function. Zero user-defined functions across the user's numbered-script corpus. A second instance of an analysis = the whole block copy-pasted with the input column/object swapped; each copy re-declares its own locals so any chunk runs standalone from a clean environment.

Also no wrapper bundling steps into a black box (`run_qc()`, `normalize_data()`, `plot_results()`, `run_normalization <- function(dge, method = "TMM") {...}`). Code = flat sequential expressions, every intermediate object inspectable: `d <- calcNormFactors(xf, method = "TMM")` → `sel <- d$samples$lib.size > 5000000` → `table(sel)` → `df <- d[ , sel]`. Most common AI-assistant violation.

**Why:** each block stays readable and independently runnable in an interactive session — you can drop into any chunk without tracing a call stack or re-sourcing definitions. Cost (drift between copies) is accepted deliberately.
<!-- improve: add your own reasoning, or name the point where you'd want a function anyway -->
**How to apply:** asked to "clean up the repetition" or extend an analysis to another arm/contrast → duplicate the block and swap inputs; do NOT introduce a helper function, `lapply` wrapper, or `purrr::map` unless explicitly asked. When editing one copy, say which sibling copies carry the same code so they can be updated together.
<!-- improve: your shorthand or trigger condition -->
