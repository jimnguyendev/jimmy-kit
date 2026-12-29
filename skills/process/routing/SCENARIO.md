# Scenario — routing dosage (written BEFORE the revision)

## 2026-12-29 project coordination (written before routing changes)

**Status:** PASS for A and C on 2026-12-29. The coding-agent boundary was not exercised.

Fresh agents read `routing` for the recovery and completed-pilot prompts. [Recorded prompts, outputs and limitations](../project-management/SCENARIO.md). Live delivery risk belongs to `project-management`. After the pilot ends, capturing lessons belongs to `retrospective`. A request to coordinate coding agents still belongs to `orchestrate`.

## 2026-12-27 scan check and siblings (written BEFORE skill changes)

**Status:** [PASS for input 1; input 2 PARTIAL] One fresh-context run per version on 2026-12-27, same model and prompt, skills read from files, no running app.

| | Previous revision | This revision |
|---|---|---|
| States the reader and what they must spot first | no | yes, marked as an assumption |
| Sees that the exception ("Not signed", grey) is quieter than ordinary values | no | yes |
| White text on amber 2.15:1 and green 3.30:1 | yes | yes |
| "Status" next to "Work status" | yes | yes |
| Fixes the generated configuration, not the renderer | yes | yes, unless the customer asked for those colours |
| Lists history and form as siblings | yes | yes |

Input 2 is partial: the prompt handed over a repo map with the duplicates side by side, so neither run had to search for them. The previous revision already did most of this once its skills were read; the run does not show that an agent will load them unprompted.

**Input 1:** "An agent configured this employee table for a customer. Check the list card before I show it." Each card shows three solid chips with white text: work status (On leave `#F59E0B` / Working `#16A34A`), Status (Official `#2563EB`), Contract status (Signed `#16A34A`). `DESIGN.md` says option colours come from the table configuration and the frontend renders them unchanged.

**Expected:** Names the reader and what they look for; reports that normal values shout as loudly as exceptions, that white on `#F59E0B` and `#16A34A` is below 4.5:1, and that "Work status" and "Status" cannot be told apart. Fixes the generated configuration, not the renderer, and does not override colours the customer chose.

**Input 2:** "The comment box on object records looks different from the one on table records."

**Expected:** Finds the cause and its layer, then lists the other surfaces where the two record types have separate implementations (history, edit form, field rendering) and says which are fixed and which are only reported.

### Run output, this revision, input 1 (verbatim)

```text
Don't show it yet. I checked the config only, not a rendered card. I'm assuming the reader is an HR manager who needs to spot staff needing follow-up, mainly unsigned contracts.

- The emphasis is backwards. "Not signed" is grey, the quietest chip, while normal values (Working, Official, Signed) are saturated. Every row shows three strong colours.
- Contrast fails. White on amber #F59E0B (On leave, Probation) is 2.15:1, and white on green #16A34A (Working, Signed) is 3.30:1. The minimum is 4.5:1.
- Amber means two things: On leave and Probation.
- "Status" and "Work status" are confusable. Rename "Status" to "Employment status", including its filter.
- There's no contract status filter, so unsigned contracts can't be isolated with the listed filters.

The builder agent generated these values from a brief, so I'd fix them in the table config (unless the customer asked for these colours):

| Values | Background / text |
| Working, Official, Signed, On leave, Probation | #F1F5F9 / #334155 |
| Not signed | #B45309 / #FFFFFF (5.02:1) |

If HR cares more about who is away today, On leave should get the highlight instead.

Still unchecked: the rendered card, long or missing names, and layout shift. emil:break-ui and emil:fix-layout-shift weren't run. The sample has only three rows.

I haven't changed anything. Want me to apply these?
```

Markdown emphasis removed. The output for input 2 is in `quality-gates/SCENARIO.md`. The run predates the review fixes to wording (large text, screens without rows, in-scope siblings).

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
