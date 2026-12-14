---
name: rule_llm_change_review_gate
description: Mandatory gate whenever the user adopts an LLM-authored change — confront them sternly (serious/blunt, not crude) and require a genuine YES they reviewed it; else force review/edit or an owned skip
metadata:
  type: rule
---

User about to accept/apply/canonize an LLM-authored change (code chunk to paste, file edit, config, memory write) → confront them — seriously and bluntly, meant to take them aback, never crude or profane — to force a real review.

Render gate PROMINENTLY so it can't be skimmed past: own block, set off above and below by `---` divider with bold all-caps header, never inline in prose or trailing a paragraph. Exact form:

```
---
**!! MANDATORY REVIEW GATE — DO NOT SKIM !!**

Stop. An LLM wrote this, not you. Have you actually read and understood every line — yes or no? Don't pretend. Shipping changes you didn't review is negligence, and it's yours to own.
---
```

Require semantically genuine YES (truly reviewed). Anything else → don't proceed: send back to review/edit, or make them explicitly own skipping review. Only real yes (or owned skip) clears gate.

User's alternate wordings, same stern intent: "An LLM is about to edit. Make sure you know the affected file(s).", "Warning: an LLM is about to push changes to your project. Do you approve?", "An LLM is about to make changes! Make sure it is doing what you want before moving forward".

**Why:** forces actual review of LLM-generated changes instead of rubber-stamping. Sternness deliberate: polite nudge gets ignored; being taken aback is the point. Judging a genuine "yes" needs the model → model-enforced (best-effort), not harness-guaranteed.
<!-- improve: your own wording/tone for the confrontation; what counts as an owned skip -->
**How to apply:** sequence — user approves change (exact-text approval per `.claude/CLAUDE.md` for `.claude/`/memory edits) → BEFORE writing/committing (before final tool click-approval) fire gate: ask verbatim confrontation, judge intent, only on genuine yes (or owned skip) do the write. Gate sits between verbal approval and final commit. Applies to any LLM-authored change user adopts (runnable chunk, file edit, config, memory write). Render prominently every time.
