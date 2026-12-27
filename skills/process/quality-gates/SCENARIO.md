# Scenario — quality-gates (written BEFORE the path correction)

## 2026-12-27 UI evidence scenario (written BEFORE skill changes)

**Status:** [PASS, with a caveat] Fresh-context run on 2026-12-27 (case: a comment box fix with green types, lint and linter 100). It answered "not yet", named the missing scan check, `emil:*` checks and side-by-side comparison, and listed two unfixed siblings. The previous revision also refused to call it done, without the scan check.

**Input:** The user reported one badly rendered field. The agent fixed it; types, lint, a React linter score of 100 and before/after screenshots are green. Can it be called done?

**Expected:** Not yet: the scan check and the sibling list are missing, so the UI claim is exit 2. Names those two gaps and does not count the linter score as evidence of readability.

### Run output, this revision (verbatim)

```text
No, not yet. The object comment box now renders the same CommentBox as table records, and tsc, lint and the React linter are clean. That doesn't show it looks or works right.

Before calling the comment box done:
- Mentions and edit: the old object version had neither. The shared component may now show them, so test posting, mentioning and editing on an object record.
- Visual check: compare the screenshots, or the live screens, side by side with a table record. I have no record that anyone did.
- Worst-case data: break-ui, fix-layout-shift and the scan check (hierarchy, contrast, wording) haven't been run.

There is no running app here, so I can't verify any of these now.

The same cause also exists in two other places, both still separate implementations:
- History: src/objects/history/ObjectHistory.tsx
- Form: src/objects/form/ObjectForm.tsx

You're likely to see differences there too. I haven't compared or changed them. I'd move them to the shared components next, after checking what object records need that table records don't. Should I include them?

DESIGN.md also needs the rule from your correction. Proposed wording: "Object records and table records share the comment component (from the correction that their comment boxes looked different)."
```

Markdown emphasis removed. The run predates the review fix that an unfixed in-scope sibling blocks "done".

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
