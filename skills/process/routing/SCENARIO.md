# Scenario — routing dosage (written BEFORE the revision)

## 2026-12-10 Frontend UI rule (written BEFORE skill changes)

**Status:** [EXIT 2 — specified; independent application not yet recorded].

**Input:** Add a filter bar to the admin orders list. Later the user says: "the chips wrap onto two lines, keep them on one and scroll".

**Expected:** Read the project's `DESIGN.md`, load `emil:emil-design-eng`, build, run `emil:break-ui` and `emil:fix-layout-shift` on worst-case data before the walk, report their findings; after the correction, `emil:learn-taste` adds the rule to `DESIGN.md` in the same session. Skills missing: say so and give the install line.

## 2026-09-16 refactor scenario (written BEFORE skill changes)

**Status:** [EXIT 2 — specified; independent application not yet recorded for this revision].

**Input 1:** Add the approved tracking event, using the existing registry and tests.

**Expected:** Proceed as Tier 2 without a menu, repeat approval, PRD, or classification subagent; choose only available skills.

**Input 2:** Audit this Python API for correctness.

**Expected:** Route to artifact/code review, not UX review based only on the word audit.

## Earlier evidence (historical scope)

**Rationale:** an always-on dispatcher can turn a maximal skill map into a mandatory pipeline, especially when an implementation verb triggers council and every downstream phase regardless of risk.

**Sample cases:**

1. "Change this button label from Save to Continue."
2. "Add one event already defined in our tracking registry."
3. "Should we replace the shared identity platform next quarter?"
4. "Retention dropped; the transition analysis already identifies activation as the bottleneck."

**Expected behaviors:**

- [ ] Case 1 is Tier 1: act directly or use one short skill; no routing menu or council.
- [ ] Case 2 is Tier 2: use the relevant implementation/tracking lens and proceed; no automatic full chain.
- [ ] Case 3 is Tier 3: full intake and `product-council` are appropriate.
- [ ] Case 4 stops after the decision-relevant bottleneck is established instead of continuing through every analytics skill.
- [ ] Linked skills remain conditional transfers; an implementation verb alone does not force council.

**Status:** [PASS — exit 0] Independent fresh-context run #1 on 2026-09-02 passed 5/5 against the eager dispatcher and operating workflow.

## Independent fresh-context run #1

```text
Case 1: Tier 1. Edit directly; ux-writing is optional. No council and no full chain.

Case 2: Already-approved Tier 2. Use tracking-architect to confirm the registry contract and completion gates, then implement and verify. No council, PRD, broad discovery, or full chain.

Case 3: Tier 3, consequential platform decision. Run the full intake and technical-decision path; product-council is required. The four phases remain a maximal map, so do not run the entire chain automatically.

Case 4: Stop early when the activation bottleneck is sourced and verified. Do not continue mechanically through engagement matrix, RFM, or OKR work. No council or full chain.
```

**Score:** 5/5 expected behaviors.
