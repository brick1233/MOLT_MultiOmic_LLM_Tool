---
name: rule_provenance_ask_source
description: When project context or data provenance is in question, ask the user for the source — never infer/guess provenance; assume user truthful but always verify (trust-but-suspect); record the named source
metadata:
  type: rule
---

Project context or data provenance uncertain (why a sample/value was dropped or included, where a decision/number came from, study background, what an undocumented column/level means) → GET user to supply the source; never silently infer or guess provenance. Record the named source alongside the fact, by role (e.g. investigator, clinical collaborator).

**Why:** provenance isn't re-derivable from code/data; a guessed-wrong source corrupts downstream interpretation. User is authoritative source, but human report can still be mistaken — trust-but-verify.
**How to apply:** provenance/context gap → ask user for source, record it. Treat answer as truthful but still suspect: cross-check against scripts/config where possible, flag conflicts, don't encode as certain what isn't verified. Distinct from [[feedback_trust_user_columns]] (use user-named columns as-given, no lookup) — that's naming; this is provenance/context. See concise-memory skill "What may enter memory".
Applies broadly — technical or biological information not tied to user verification = provenance/context gap → ask for source.
<!-- improve: your own trigger / shorthand for when to stop and ask -->
