# Scenario — ux-review (written BEFORE the runtime-note correction)

## 2026-12-27 scan check scenario (written BEFORE skill changes)

**Status:** [EXIT 2 — specified; independent application not yet recorded].

**Sample input:** A screenshot of a list where every row carries three saturated chips, two of them for ordinary values.

**Expected behaviors:**
- [ ] States who reads the list and which rows they need to find, marked as an assumption when not supplied.
- [ ] Measures text contrast instead of judging it by eye, and labels screenshot-sampled colours as estimates.
- [ ] Separates ordinary values from exceptions and flags labels that cannot be told apart.

**Rationale:** the kit-runnable UX workflow must not require or advertise a removed upstream runtime path.

**Sample input:** "Capture evidence for a UX review using the tools available in this agent."

**Expected behaviors:**
- [ ] Uses any available screenshot or browser tool.
- [ ] Stores work under `.jimmy/work/<feature>/`.
- [ ] Does not require an upstream runtime or its paths.

**Status:** [EXIT 2 — scenario specified; no independent fresh-agent run recorded yet].

---
## Current revision — 2026-09-16 (written before refactor)

**Status: exit 2 — prospective cases; independent execution not yet recorded.**

**Sample input:** Evaluate supplied current-state screenshots and dated category observations with no artifact files. Separately review a form with lost input on failure and an inaccessible control.

**Expected behaviors:**
- [ ] Loads only the requested local mode reference; no dead skill dependencies.
- [ ] Evaluates supplied evidence without demanding artifact filenames or repeated research.
- [ ] Labels unobserved behavior unverifiable, reports concrete accessibility and recovery failures.
- [ ] Carries accepted keep/change decisions forward; asks only for unresolved material choices.
