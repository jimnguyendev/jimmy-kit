---
name: routing
description: Choose a workflow. Use when the user asks where to start or a request spans skills and its current decision or next action is unclear.
version: "1.0.0"
type: system
---

# Routing depth

Choose the smallest workflow that resolves the user's current decision. The optional
kit dispatcher in the target repo's AGENTS.md provides shortcuts; this skill also
works on its own when only selected skills are installed.

## Dosage and authority

- **Tier 1:** act directly or use one short skill. No menu or council.
- **Tier 2:** announce and proceed with one or two relevant skills. Reuse accepted
  scope, supplied context, and existing authorization; do not add approval stops
  for specs, plans, or skill handoffs.
- **Tier 3:** use the full intake and council for unresolved consequential decisions.
  If the user already accepted a decision, carry it forward. Ask only about a
  material gap, contradiction, changed risk, or action outside that authorization.

This dosage rule governs the workflow recipes below and in linked skills. A recipe
is not a new permission boundary. Continue authorized work through relevant checks
and fixes; finish when the requested output and its acceptance criteria are met.

## Select by intent and current state

Use the request and available evidence to classify in context; routine routing does
not need a classifier subagent. Topic words alone do not determine the workflow.

| Current need | Relevant owner |
|---|---|
| Problem or decision is unclear | `analyst`; `engineering-design-thinking` for an engineering gap |
| Customer jobs or evidence are unknown | `jtbd` or `ux-discovery` |
| Accepted needs need requirements | `prd`; `ux-specify` for user-facing gaps |
| A technical choice is unresolved | `architect` or `engineering-design-thinking` |
| A project needs delivery coordination, a recovery plan or a weekly stakeholder update | `project-management` for team delivery, `orchestrate` for coding agents, `retrospective` for lessons after close |
| Accepted behavior needs implementation | The project's own test-first workflow, else `tdd` |
| A bug needs diagnosis | `diagnose` |
| A document or code needs review | `independent-review` |
| Why a screen feels awkward, or which of two designs is better | `product-taste` |
| An existing UI needs usability review | `ux-review`; conversion questions use `ux-cro-audit` |
| A web screen or component is built or changed, or the user corrects one | Frontend UI rule below |
| A retention bottleneck is unknown | `growth-markov-duolingo`; other analytics only if needed |

Load only available skills. If a specialist is absent, state that limitation and
apply the relevant criteria from the current skill or target project. Do not
invoke nonexistent commands or require installing the entire kit.

## Frontend UI rule

Applies to every tier when a task adds or changes a web screen or component. The skills are Emil Kowalski's, not bundled: https://github.com/emilkowalski/skills. Claude Code: `/plugin marketplace add emilkowalski/skills`, then `/plugin install emil@emilkowalski`; other agents: `npx skills@latest add emilkowalski/skills` (names without the `emil:` prefix).

- Before building: read the project's `DESIGN.md` if it has one, then `emil:emil-design-eng`.
- Before the walk: `emil:break-ui` and `emil:fix-layout-shift` on realistic worst-case data from the target environment.
- Before the walk: the scan check below, on several real rows; for a screen without rows (a login form), on its main states: empty, filled, error.
- Done evidence names what each found and what was fixed. A skipped check makes the UI claim unverifiable (`quality-gates` exit 2).
- The user corrects a screen: `emil:learn-taste` writes the rule into the project's `DESIGN.md` in the same session.
- The correction also names its siblings: find the other screens with the same cause or a separate implementation of the same thing (comments, history, form, field rendering), fix those inside the accepted scope, list the rest.
- A rule written into `DESIGN.md` states its scope and the correction behind it, so it is not applied where it does not belong.
- Skills not installed: say so, apply the same checks by hand, and give the install line.
- A miss that code can detect (a token, a banned pattern) becomes a project lint or a path-limited gate (`retrospective` §4), not another sentence.

### Scan check

A screen can pass lint, layout and accessibility tooling and still be hard to use. Look at the rendered screen, not the JSON or the component, and answer:

1. Who reads this, and what must they spot first? State it; mark it as an assumption if nobody said so.
2. Does that stand out? Ordinary values (active, signed, official) stay neutral. Strong colour is for what needs action, normally one status per row.
3. Can it be read? Measure text contrast: at least 4.5:1 for normal text and 3:1 for large text (24px, or 18.66px bold), in every theme the product ships. Meaning survives without colour.
4. Do the words work in place? Two labels on the same screen must not be confusable ("Status" next to "Work status"), and one concept keeps one name across screens.

It applies equally to screens an agent produces through configuration (tables, forms, option colours, field names). Fix a bad value where it is chosen. Colours and names a customer chose are theirs: report the problem, do not override them in the renderer. `ux-review` covers a deeper review; `ux-writing` covers the wording.

## When to ask

One clear route: announce it and proceed. Multiple compatible skills: select the
smallest sufficient set. If different routes would produce materially different
outcomes and the user's intent does not settle the choice, ask one focused
question with a recommendation. A routing menu is optional, not a default gate.

## Worked examples

- "Audit our checkout UX" → review the supplied UI; no menu unless scope is unclear.
- "Audit this API's error handling" → code/contract review, not UX review.
- "Add the approved event" → inspect the existing tracking contract, implement,
  and verify; no new PRD or repeated approval.
- "Improve onboarding conversion" → inspect the available funnel and experience;
  ask only if missing evidence prevents a meaningful next step.
- "Change the button color to blue" → Tier 1; make and inspect the change.
- "Add a filter bar to the orders list" → Frontend UI rule: `DESIGN.md` and `emil:emil-design-eng`, build, then `emil:break-ui`, `emil:fix-layout-shift` and the scan check before the walk.

## The failure this prevents

The routing chain exists because the alternative is an agent that treats every
request as a DELIVER request — the default failure mode, and the one that ships
a fix for a problem nobody diagnosed. If a request is a question, answering it
with an implementation is not efficiency. It is a wrong answer that took work.


---

## Applied context — kit routing table (not part of the original)
This kit's concrete routing map lives in `docs/OPERATING-WORKFLOW.md`: real problem shapes → conditional skill chains, plus the 7-question intake layer and the risk-dosed product-council gate. Classify dosage first: Tier 1 may act directly, Tier 2 normally uses one or two skills, and Tier 3 uses the full intake plus council. By default, Tier 1 and already-approved Tier 2 bypass council. Explicit red-team/pitch requests and consequential product/platform decisions are exceptions: they invoke council directly but do not expand the rest of the workflow unless the work is Tier 3. Stop when the current output settles the decision. The map is optional when the full kit is installed. When routing is needed, choose by problem shape first (vague metric complaint → analyst+tracking-architect; solution-in-disguise → engineering-design-thinking Problem Frame; page optimization → ux-cro-audit; quarterly goals → okr-outcome-architect; retention drop → growth-markov chain; post-test/incident → retrospective+decision-log; tech decision → change-tiers+architect). Time estimates are "guesses wearing a number's clothing" — give ranges with conditions.
