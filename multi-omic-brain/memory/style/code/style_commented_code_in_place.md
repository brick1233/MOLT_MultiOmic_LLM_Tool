---
name: style_commented_code_in_place
description: Leaves commented code in source deliberately — diagnostic peeks (View/table/head) beside the object, and # #-commented "toggle blocks" of the alternate analysis above the active one
metadata:
  type: user-style
---

Commented code is kept in place as re-runnable state, not deleted:
- Diagnostic peeks — `# View(as.data.frame(...))`, `# table(...)`, `# head(...)`, `# unique(...)` left beside the object they inspect as eyeball checkpoints.
- Toggle blocks — the alternate analysis is `# #`-commented directly above the active version (e.g. `# vars for logFC` active over `# # vars for pct change`), so switching = un/re-commenting rather than editing.
- The toggle generalises into a plot-variable CONFIG HEADER: the metric's column names and axis text are set as plain string locals at the top of the chunk and consumed via `.data[[x_var]]` tidy-eval, with the alternate metric's block `# #`-commented directly beneath — so switching metric edits no plot code at all.
- Live-but-unused locals are also left in place: a superseded diagnostic assignment stays EXECUTING rather than being deleted (e.g. a hand-computed `cor_val` kept beside a `stat_cor` that computes its own r). Do not "clean" these either.
- Disabling a chunk = commenting its code, never `eval=FALSE`.

**How to apply:** Editing this user's scripts → don't strip commented peeks/toggle blocks; offer an alternate as a commented sibling rather than replacing. If a user has short bits of code commented, do not remove it — they have it commented for a reason. Flag large blocks of commented code to user before removing.
<!-- improve: which of these you actually want kept vs cleaned -->
