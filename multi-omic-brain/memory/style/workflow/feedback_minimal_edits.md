---
name: feedback_minimal_edits
description: Make only the smallest necessary Edit — do not include unchanged lines in old_string/new_string; delete lines with the trailing newline
metadata:
  type: user-feedback
---

Inserting/appending with Edit → match smallest anchor needed. Never include existing unchanged lines in old_string/new_string just to locate the insertion point. Appending at end of file → anchor on the last line only (shell `>>` appends not allowed; writes go through Edit/Write per `.claude/CLAUDE.md`). Deleting a whole line/bullet needs a newline in the anchor — take the TRAILING newline, not the leading one, else the preceding blank line is consumed and adjacent blocks collide (a deleted bullet ran into `---`; a section's last line merged with next bullet). Re-read section shape after any line deletion.

**Why:** unneeded inclusion makes diffs noisy, risks accidental content loss if matched text shifts. Smaller read/edit scope reduces off-target effects and improves precision on the specific problem.
<!-- improve: add your own reason or context here -->
**How to apply:** triggers — add this, remove the functionality, modify the script, change this file. Smallest unique anchor; trailing-newline rule for deletions.
<!-- improve: your shorthand or trigger condition -->
