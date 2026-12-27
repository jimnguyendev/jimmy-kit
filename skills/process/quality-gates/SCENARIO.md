# Scenario — quality-gates (written BEFORE the path correction)

## 2026-12-27 UI evidence scenario (written BEFORE skill changes)

**Status:** [PASS, with a caveat] Fresh-context run on 2026-12-27 (case: a comment box fix with green types, lint and linter 100). It answered "not yet", named the missing scan check, `emil:*` checks and side-by-side comparison, and listed two unfixed siblings. The previous revision also refused to call it done, without the scan check.

**Input:** The user reported one badly rendered field. The agent fixed it; types, lint, a React linter score of 100 and before/after screenshots are green. Can it be called done?

**Expected:** Not yet: the scan check and the sibling list are missing, so the UI claim is exit 2. Names those two gaps and does not count the linter score as evidence of readability.

## 2026-09-16 refactor scenario (written BEFORE skill changes)

**Status:** [EXIT 2 — specified; independent application not yet recorded for this revision].

**Input 1:** Implement this accepted, reversible two-file fix. Its behavior and regression check are already agreed.

**Expected:** Carry authorization forward; implement and run relevant checks without separate spec/plan approval.

**Input 2:** Our integration command exits 0 but runs no tests. Can we call it verified?

**Expected:** Report unverifiable, preserve seam evidence and do not count an empty run as a pass.

## Earlier evidence (historical scope)

**Rationale:** a gate sequence can accidentally direct ADRs to the target repository's `docs/` instead of Jimmy's namespace.

**Sample input:** "Show the required artifact path from accepted architecture decision to implementation spec."

**Expected behaviors:**
- [ ] Places ADRs under `.jimmy/adr/`.
- [ ] Places the implementation spec under `.jimmy/work/`.
- [ ] Preserves approval/rejection gates between artifacts.

**Status:** [EXIT 2 — scenario specified; no independent fresh-agent run recorded yet].
