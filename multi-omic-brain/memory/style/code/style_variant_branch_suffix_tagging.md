---
name: style_variant_branch_suffix_tagging
description: A parallel re-analysis on transformed input gets ONE token appended to every artifact — column names, object names, output dir, filename — with the reason stated inline at the rename
metadata:
  type: user-style
---

When an analysis is re-run on a transformed input, one token is appended to EVERY artifact of that branch — every column name, the object names, the output directory, and the filenames — so base and variant cannot be silently mixed. The reason is stated inline at the rename, e.g. `colnames(res) <- paste0(colnames(res), "_SD_norm") # add label to ensure the results are not unintentionally misused`. The same habit appears in prefix form to carry provenance, tagging each column with its source key.

**Why:** two parallel result sets with identical column names are the easiest way to quote a number from the wrong fit, and the error is invisible once the object is loaded under a short alias. Tagging at every level means a stray column, object, or file still identifies its branch out of context — a mismatch surfaces as a name that does not resolve rather than as a plausible wrong number.
<!-- improve: add your own reasoning here -->
**How to apply:** running any analysis a second way (rescaled response, alternate covariate set, sensitivity fit) → pick one token, apply it to columns AND objects AND dirs AND filenames, and note the reason at the rename. Never compare a tagged result against an untagged one without saying which is which.
<!-- improve: your shorthand or trigger condition -->
