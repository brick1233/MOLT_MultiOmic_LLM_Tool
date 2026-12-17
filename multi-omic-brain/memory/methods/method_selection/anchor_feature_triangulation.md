---
name: anchor_feature_triangulation
description: Single-anchor multi-method synthesis — count evidence families not arms, tiers all/≥2/1, three agreement tests (Fisher overlap / conditional profile permutation / axis rho); runbook multi-omic-brain/protocols/anchor_synthesis_protocol.md
metadata:
  type: stat-fact
---

Single-anchor multi-method synthesis: count evidence families (arms sharing an input statistic = one), not arms; tiers all/≥2/1 families. Agreement: (a) Fisher top-list overlap (descriptive), (b) factor weight vs per-feature anchor rho, anchor-permutation null conditional on factor choice ([[rho_across_correlated_features_needs_permutation]]), (c) component vs factor score rho. Zero top-list overlap + profile agreement = same direction, different representatives of correlated blocks. Runbook `multi-omic-brain/protocols/anchor_synthesis_protocol.md`.

**Why:** top-k overlap alone can make two methods look like they disagree while whole-profile rho shows agreement (different representatives of correlated blocks). Arm counts inflate agreement via shared t.
<!-- improve: add your own language or context here -->
**How to apply:** any single-anchor multi-method project → protocol; report all three tests.
<!-- improve: your shorthand or trigger condition -->

**Source:** `multi-omic-brain/protocols/anchor_synthesis_protocol.md` (protocol convention, tested 2026-12-13)
