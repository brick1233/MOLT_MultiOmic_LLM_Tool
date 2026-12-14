---
name: feedback_base_on_example
description: When porting code from an example script, mirror its exact idioms — don't reinvent or namespace
metadata:
  type: user-feedback
---

When adapting/porting code from an example script, replicate its exact idioms: same functions, library-at-top loading (`library(reshape2)`, `library(scales)`), same plotting style (`scale_fill_gradient2(high=muted("red"),low=muted("blue"))`, bare `melt(...)`). Don't reinvent with base-R equivalents (e.g. `rbind` reshape) or namespace (`reshape2::melt`, `scales::muted`).

**Why:** User values fidelity to established example patterns over cleverness/"improvements"; keeps scripts consistent with existing conventions.
**How to apply:** Task references an example script → copy its functions/libraries/style verbatim unless asked otherwise. No namespacing, no base-R substitution, no restyling. Packages the example loads at top → bare calls; one-off package NOT in the chunk's library block → `pkg::` per [[user_coding_style]]. See [[feedback_minimal_edits]].
<!-- improve: your trigger phrase for "base it on this example" -->
