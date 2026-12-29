# Operating Workflow — how the 62 skills fit together

Three layers. The spine is Sage's intent spectrum (UNDERSTAND → ENVISION → DELIVER → REFLECT); this kit extends it with an intake thinking layer and a red-team gate.


## Dosage — read this before the chains below
The chains in this document are MAXIMAL maps ("what could apply"), not mandatory pipelines. Using every skill on every problem is bureaucracy — the exact failure `change-tiers` exists to prevent. Rules of thumb:
- **Start with ONE skill.** Escalate only when its output surprises you or leaves a decision open.
- **Tier 1 work (small, reversible):** zero skills, or one 5-minute skill (`ux-writing` for a label; `zoom-out` when lost in code).
- **Tier 2 work:** one or two skills used as a lens (`okr-outcome-architect` mode A for an OKR review; `tracking-architect` for "can we add event X?"; `ux-cro-audit` negotiation mode when the boss dislikes a design).
- **Tier 3 work (ambiguous, expensive, one-way door):** the full 7-question intake + `product-council`. Realistically 3–5 times a quarter, not daily.
- **Two signs you are being mechanical:** a skill's output changed none of your decisions (you ran it for show); you needed this table to know the next step (the map is driving you).
- **Stop early.** "Retention dropped" → `analyst` (is the number real?) → `growth-markov` (which transition leaks) → STOP if the bottleneck is clear; `engagement-matrix`/`advanced-rfm` only when it is not.
- **Use `problem-solving` as recovery, not intake.** Trigger it after 3+ failed approaches or when complexity keeps increasing; return its reframed problem to the appropriate phase owner.

Accepted scope, supplied evidence, and authorization carry through every skill handoff. A workflow recipe does not create another approval requirement. Continue authorized work through its acceptance checks; ask only about a material unresolved decision, changed scope, or external action not already authorized.

## Layer 1 — Intake: the 7 questions (run in your head first)
0. How big is this, what does "done" mean, who confirms? → `change-tiers`
1. What do I actually KNOW? (label [VERIFIED]/[ASSUMPTION]/[GUESS]) → `analyst`; for engineering decisions capture stakeholder + actual state + expected state + gap → `engineering-design-thinking`
2. What job is the user hiring us for? → `jtbd`
3. Which assumption kills everything if wrong — cheapest way to test it? → spike
4. At least 2 options — and how does each fail? → `architect` + `decision-log`
5. Which hard case breaks the spec? → `prd` / `ux-specify`
6. What evidence counts as done? → `quality-gates`
7. How do I say it back in 4 lines? (Bottom line / Verified / NOT verified / Lesson)

## Layer 2 — Conditional red-team gate
Run `product-council` as part of the full Tier 3 flow. By default, Tier 1 and already-approved Tier 2 bypass council. Explicit red-team/pitch requests and consequential product/platform decisions are exceptions: they invoke council directly but do not expand the rest of the workflow unless the work is Tier 3. The council uses 4 role lenses (CEO/Business · PD/Strategy · CTO/Engineering · UX/Human); every seat must state its acceptance condition. Verdict ⚠/✗ → back to Layer 1.

## Layer 3 — The 4-phase chain
| Phase | Skills | Produces |
|---|---|---|
| UNDERSTAND | analyst · jtbd · ux-discovery · product-vision · zoom-out · youtube-transcript · facebook-transcript | Problem statement + jobs + sourced benchmark |
| ENVISION | opportunity-map · product-strategy · ux-brief · ux-design · prd · ux-specify · ux-writing · ux-plan-tasks | Spec with hard-cases-first + clean copy |
| DELIVER | project-management · architect · change-tiers · decision-log · constitution · quality-gates · okr-outcome-architect · the `skills/engineering/` category | Delivery plan + 2 options + ADR + gates + bets wired to KRs |
| REFLECT | tracking-architect · growth-markov-duolingo · engagement-matrix-analytics · advanced-rfm-segmentation · ux-review · independent-review · ux-cro-audit · retrospective | Gated metrics + independent review + WHEN/CHECK/BECAUSE lessons |

## Real problems → skill chains
1. **"Conversion is low, do something"** → analyst (label the claim) → tracking-architect (is the number gated?) → jtbd → product-council (when Tier 3, explicit, or consequential) → prd → okr-outcome-architect → quality-gates → retrospective.
2. **"Just build feature X"** (solution smuggled into the brief) → `engineering-design-thinking` Problem Frame (actual/expected gap; no solution words) → jtbd when the user job is unclear → product-council (when Tier 3, explicit, or consequential) → opportunity-map → prd.
3. **Audit / optimize a landing or pricing page** → ux-cro-audit (15-topic table) → ux-writing → tracking-architect (before/after events) → single-variable A/B.
4. **"Boss dislikes the design" / popup demands** → ux-cro-audit negotiation mode (stakeholder fear map; change the trigger, don't ban the goal).
5. **Write or review quarterly OKRs** → okr-outcome-architect → OKR–initiative matrix → weekly confidence check-ins.
6. **"Is tracking done?" / add an event** → tracking-architect (MUST READ registry; status by gates; 4-line report).
7. **"Retention is dropping"** → growth-markov-duolingo (which transition leaks) → engagement-matrix-analytics (which feature retains) → advanced-rfm-segmentation (which segment to save) → okr-outcome-architect (bet wired to a KR).
8. **A/B test ended / incident closed** → retrospective (WHEN/CHECK/BECAUSE; 5-whys) → decision-log (ADR) → constitution if the new rule needs enforcement.
9. **Leadership pitch next week** → product-council red-team → 4-line report → 10-slide narrative → tough-question bank.
10. **Technical decision** (pick a technology, change architecture) → change-tiers → engineering-design-thinking (Problem Frame → first principles when needed → options/contradictions) → architect for specialist option stress → decision-log → quality-gates.

11. **"How do we grow this?" / ad budget proposed** → go-to-market (retention gate first) → growth-loops (does a loop close?) → only then acquisition.
12. **"Lock more features to convert free users"** → subscription-paywall (hero-feature check, reverse trial, revenue-tree lever) → single-variable A/B.
13. **"Tests are green but QA on the real database / UI keeps failing"** → reality-gate audit (`scripts/audit.sh --probe`; map bugs to the ten mechanisms; find the un-gated rule) → reality AC in every seam packet (`templates/acceptance-criteria.md`; engine parity AC-006 when a container is the evidence, cost budget AC-007 on any cost-bearing seam, harness isolation AC-008 when the task runner loads an env file) → tracked replay suite → verify-app for behavior proven by driving the running app (feature map + evidence directory) → quality-gates (pasted `--- PASS`, never exit code).
14. **Backlog ordered by loudest voice / "delete the unused feature"** → product-vision (vision sentence, questions-behind-requests, ripple check) → opportunity-map.
15. **New product or platform proposed** → product-strategy (classify, weapon, resource law, gates, mission) → change-tiers → architect.
16. **"Something is broken"** → diagnose (feedback loop first, then ranked hypotheses, then the fix and a search for siblings) → tdd for the regression test → quality-gates. An accepted fix with a known cause starts at tdd.
17. **Accepted behavior needs code** → tdd (one slice at a time) → reality-gate when the slice touches storage, config or a response shape → verify-app → quality-gates. Several agents: orchestrate around the same steps.
18. **A web screen is built, changed or corrected** → `routing` Frontend UI rule (`DESIGN.md`, `emil:*` skills, scan check) → verify-app walk and layout sweep → quality-gates. Why it feels awkward: product-taste.
19. **"The API is slow"** → diagnose when it got slower; engineering-perf-optimization-process when there is a target to reach (target, hot path, profile, then the simplest sufficient change) → quality-gates.
20. **The owner has to decide, or comes back after a long run** → ketchup (catch-up, then one decision brief per open decision).
21. **"Will the pilot still launch on Friday?"** → project-management (trace dependencies, compare the forecast with the target, draft the team update) → ketchup if the owner needs to decide on scope or timing.

## Five laws that apply to every problem
1. Ground decisions in evidence; label assumptions and limit conclusions when evidence is missing. 2. Exit 2 (unverifiable) is never a pass. 3. Ceremony scales with risk, not size. 4. A rule that matters needs a mechanism, not a reminder. 5. Decision-relevant factual claims carry a source/date or an explicit uncertainty label; never invent measurements.
