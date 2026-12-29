<!-- Jimmy Kit eager dispatcher v1 — append this block to the TARGET repo's AGENTS.md
     (and let CLAUDE.md point at AGENTS.md). It is the always-on Layer 1 that the
     `routing` skill's Layers 2–3 assume. Single source: edit it HERE in the kit,
     then re-copy; do not fork per-repo. -->

## Jimmy Kit — route every request (always-on)

For a substantial task, use a Jimmy Kit skill when its specific guidance improves the work.
Choose by the current problem state before topic keywords. An implementation verb does not prove the problem, contract, or boundary is accepted. Then use the deterministic map:

Dose the workflow before following the map:
- **Tier 1:** act directly or use one short skill; no menu or council.
- **Tier 2:** announce and proceed with one or two relevant skills; stop when the decision is resolved.
- **Tier 3:** run the full intake and council gate.

| Request mentions | Go to |
|---|---|
| proposed solution is named but stakeholder / actual state / expected state / evidence is unclear | `engineering-design-thinking` → Problem Frame |
| coordinate project delivery / recover a slipping milestone / weekly project update | `project-management` for team delivery, `orchestrate` for coding agents, `retrospective` for lessons after close |
| build / implement / create / add / ship / feature | `change-tiers` → (spec? if none: `prd`) → engineering skills → `quality-gates` |
| fix / bug / error / crash / failing / debug | `diagnose` |
| slow / latency / throughput / load target | slower than before → `diagnose`; a target to reach → `engineering-perf-optimization-process` |
| architect / redesign / migrate / rewrite / "which technology" | `architect` → `decision-log` |
| understand / research / interview / user needs / jobs | `jtbd` (+ `ux-discovery`) |
| design / wireframe / brief / PRD / prototype / mockup | `ux-brief` / `prd` / `prototype` |
| build / change a web screen or component · the user corrects a screen | `routing` → Frontend UI rule (`emil:*` skills from github.com/emilkowalski/skills, then the scan check) |
| create / configure tables, forms, option colours or field names that people will read | `routing` → scan check on the rendered result |
| why does this feel awkward / which design is better / raise the quality bar | `product-taste` |
| review / audit / evaluate an existing UI for usability | `ux-review` — conversion, pricing or landing page → `ux-cro-audit` |
| review / audit a document, plan, code, or non-UI artifact | `independent-review` |
| OKR / quarterly goals / key results | `okr-outcome-architect` |
| red-team / debate / council / "what will leadership ask" | `product-council` |
| tracking / event / instrument / funnel numbers | `tracking-architect` |
| retention / churn / segments / DAU | `growth-markov-duolingo` → `engagement-matrix-analytics` → `advanced-rfm-segmentation` |
| retro / lessons / post-mortem / A/B ended | `retrospective` → `decision-log` |
| stuck after 3+ attempts / complexity spiraling | `problem-solving` |
| prove it works in the real app · agent keeps asking a human to run/click/paste · make this repo verifiable by agents · verify skill is stale | `verify-app` |
| write a test first / which layer to test / what to mock / implement accepted behavior | `tdd` |
| catch me up / what happened / I'm back · first message after a compaction or long silence · about to ask the owner to decide or approve | `ketchup` (catch-up, decision brief) |
| tests pass but QA / real DB / real UI fails · acceptance criteria for a packet touching SQL, config, or response shape · "integration green" · regression replay suite | `reality-gate` |

One clear match → announce and proceed. Several compatible matches → choose the smallest sufficient set. Ask only when materially different outcomes remain unresolved.
None, or the request is ambiguous → load the `routing` skill (classifier fallback
+ confirmation format); the problem-shape chains live in the kit's
`docs/OPERATING-WORKFLOW.md`.

Standing rules on top of the map:
- **Gate:** run `product-council` as part of the full Tier 3 flow. By default, Tier 1 and already-approved Tier 2 bypass council. Explicit red-team/pitch requests and consequential product/platform decisions are exceptions: they invoke council directly but do not expand the rest of the workflow unless the work is Tier 3. Verdict ⚠/✗ means back to the problem, not forward to code.
- **Authority:** accepted scope, context, and authorization carry through skill handoffs. Continue authorized work through relevant verification and fixes. Ask only for an unresolved material decision, expanded scope, or an external action not already authorized, and ask with a decision brief (`ketchup`). This dosage rule takes precedence over generic workflow recipes.
- **Implementation decisions:** while implementing, keep a running list of the taste and design decisions that were not in the user's request. Write each one when you make it, with the options considered, to `.jimmy/work/<feature>/decisions.md` (`decision-log` section 4), commit it with the change, and list them at the end. No file when there were none.
- **Constitution:** apply relevant engineering principles — test changed behavior, no silent failures, secrets never in code, dependencies explicit, changes reversible. Installing skills does not install hooks or CI enforcement.
- **Evidence:** distinguish verified facts from assumptions where they affect a decision; never invent numbers or baselines. Missing evidence blocks only the conclusion or action that depends on it; useful drafts and investigation may proceed with explicit limits.
