---
name: style_output_conventions
description: Outputs — path locals chained by paste0 off one root (dir.create recursive in first-writing chunk, ../ hop to sibling res dirs), `<NN>_` prefix on every basename incl. loop writes, `.RDS` uppercase, R binary = source of truth with CSV/Power Query copy kept physically separate
metadata:
  type: user-style
---

Where outputs go (`results/res_<NN>/`) and the `<NN>_` filename prefix → `CLAUDE.local.md` (home). This atom adds the mechanics and the why.

Paths:
- Never inline literals at the save call. Each destination = named local built by `paste0(parent_dir, "child/")` off the script's one root path variable (`res_path`), nested a level per analysis topic, `dir.create(path = ..., recursive = TRUE)`d in the chunk that first writes into it. Sibling script outputs reached by appending `../<sibling_dir>/` to that same root — never a second root variable, never an absolute path in the body.
- A path variable may be RE-POINTED mid-script to redirect a whole section (e.g. into a variant subfolder, [[style_variant_branch_suffix_tagging]]) — resolve it against its last assignment before the line in question, not its first.

Filenames:
- Prefix applies to EVERY write — `ggsave`/`write.csv`/`write_rds`/`save`/`png`/`pdf`, CSV exports, and inside loops: `paste0(csv_path, subfolder, "/02_", coef, "_contrast_results.csv")`; e.g. `01_final_..._Merged.RDS`, `04_serine_volcanoPlot_logFC.png`. Even though the file already sits in `res_<NN>/`.
- R binaries: all-caps `.RDS` (`saveRDS(x, "name.RDS")`), never `.rds` — in code, plans and docs (user preference, 2026-11-05). One object → `.RDS`; several same-structure sets → `.RData` ([[style_assign_named_result_objects]]).

Delivery to external collaborators (mainly biologists): R binary (RDS/RData) ALWAYS source of truth; CSV + Power Query layer = shareable/navigable/trackable copy, kept PHYSICALLY SEPARATE from the binary so a shared CSV can't be mistaken for or overwrite the authoritative object. Caveat: CSV layer NOT write-only — a wide combined results CSV can become the inter-script interchange format (re-read with `read_csv`, immediately re-keyed from its ID column) when it retains columns the tidy binary drops. "Shareable copy" ≠ "safe to restructure".

**Why:** one root assignment = only thing to change when the tree moves; creating each dir where first used keeps a chunk runnable in isolation; `../` hop keeps cross-script reads in the same relative frame. Filenames get moved, pasted into slides, emailed out of their folder — prefix keeps a file traceable to its script after it leaves the tree. Binary/CSV split: always able to trace data back to source; collaborators play with spreadsheets while the original stays untouched; Power Query stores the path to the loaded data, reinforcing traceability.
<!-- improve: your own words for the binary-source-of-truth vs shared-CSV split -->
**How to apply:** adding an output → declare a `*_dir`/`*_pltDir` local off the parent, `dir.create(recursive = TRUE)` in that chunk, consume the local at the save call, `<NN>_`-prefixed basename, `.RDS` for binaries. Before renaming columns, moving or reshaping a CSV, check whether a downstream script reads it.
<!-- improve: where the CSV/Power Query tree lives relative to results/res_<NN>/ in this tool -->
