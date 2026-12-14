---
name: diablo_poor_performance_troubleshooting
description: Checklist for poor DIABLO classification — raise keepX 10→20–50, adjust design (0.05/0.5/0.7), ncomp 3–4 via tuning ncomp=5, check replicates, batch-correct, accept weak signal; beware tuning optimism
metadata:
  type: stat-fact
---

Protocol Problem 2 (steps 14–15). Causes: conditions biologically too similar, or suboptimal parameters. Try in order:
1. Increase keepX per component from 10 to 20–50.
2. Adjust design weights — values + rationale → [[diablo_design_matrix]].
3. Increase components from 2 to 3–4; rerun tuning with ncomp = 5 to choose systematically.
4. Check replicates per condition vs minimum ([[diablo_implementation]] sample size).
5. Check batch/technical effects → [[batch_and_confounder_adjustment]].
6. Consider that conditions may genuinely lack strong molecular differences.
- Caveat (inference): tuning keepX/ncomp to boost accuracy on same small dataset inflates optimism → repeated CV (nrepeat), report CV error not training fit; ideally nested CV ([[diablo_implementation]]).
- Also: block weights / many selected variables may signal no predictive features in a block → [[diablo_prediction]].

**Source:** Anagho-Mattanovich2026-ju p.10; Novoloaca2024-mq p.6
