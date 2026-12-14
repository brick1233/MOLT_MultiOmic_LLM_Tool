---
name: pitfall_handoff_state_scratchpad_numbers
description: Scratchpad (/tmp) is per-session; hand-off prompts must say what is gone and carry numbers recomputed from disk
metadata:
  type: rule
---

Session scratchpad (raw caches, helper scripts — e.g. `/private/tmp` scratch) is invisible to next session. Anything a later session needs must live in the project (e.g. `analyses/<project>/version<###>/info/`), or its prompt must say it is gone and what to use instead. Recompute every number put in a hand-off prompt from disk; a count written from memory was wrong once.

**Why:** next session starts cold; wrong or missing state costs a full re-derivation.
**How to apply:** before writing a next-session prompt: list what lives only in scratch, save or flag it, recompute stats, name checkpoint files and the verification command.
<!-- improve: where you want hand-off files kept and named -->
