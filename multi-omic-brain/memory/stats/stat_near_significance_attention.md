---
name: stat_near_significance_attention
description: Nominal p < 0.05 AND adj p 0.05–0.10 = near-significant → possible signal, exact value + robustness, never a hit; clear nulls → likely unrelated axis, not proven absence
metadata:
  type: stat-fact
  kind: convention
---

0.05 cutoff = convention, not boundary in data; some leeway.
- Near-significant = nominal p < 0.05 AND 0.05 ≤ adjusted p < 0.10 (e.g. adj p 0.051). Both conditions = most telling. Report exact adj p, name in results + summary/reader doc as possible signal, same robustness checks as hits (rank rerun, leverage, direction agreement w/ other arms). Label separately in tables/plots (own tier/colour). Never "significant", never in hit counts or evidence tiers.
- Clear nulls (large p, effect ≈ 0, tight CI) also inform: not proof of no effect, but low confidence suggests axis likely unrelated / not clearly affected. State as hypothesis ("looks unrelated here; small effect not ruled out"), never as absence.
Applies to feature scans, interactions, set-level, factor × variable, genetic-score tests.

**Why:** user 2026-12-16 — adj p like 0.051 very close to significance, potentially suggestive of signal; nominal + band together more telling than band alone. Very weak results can inform hypotheses on what is not clearly impacted.
<!-- improve: add your own language or context here -->
**How to apply:** interpreting/summarising any adjusted-p result → flag nominal-and-band results; phrase clear nulls as likely unrelated. Protocol home: `multi-omic-brain/protocols/diablo_interpretation_protocol.md` Language rules (MOFA + anchor synthesis inherit).
<!-- improve: your shorthand or trigger condition -->
