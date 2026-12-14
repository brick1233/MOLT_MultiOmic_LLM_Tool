---
name: feedback_trust_user_columns
description: When user names specific colData/data.frame columns in a request, use them directly without verifying existence first; same for result sets the user supplies
metadata:
  type: user-feedback
---

User explicitly names columns → use as-is. Never colData lookup to confirm they exist.
Same for result sets user supplies (e.g. univariate case–control hits): trust them as done properly; make connections between result sets, don't audit their method (2026-12-13).

**Why:** user knows own data; verification round-trip wastes context + signals distrust.
<!-- improve: any exception where you DO want a check? -->
**How to apply:** column named in request → write code with it directly. Assume user supplies correct column names unless they say they want to modify the code. Look up only if name genuinely ambiguous or user asks for discovery. Trigger: whenever user references own code. Provenance questions (where a value came from) differ → [[rule_provenance_ask_source]].
<!-- improve: your trigger phrasing / shorthand -->
