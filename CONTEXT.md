# Jimmy Kit — Domain Glossary

Shared vocabulary for every skill in this kit. Skills (e.g. `zoom-out`) reference "the project's domain glossary" — this is it. Pattern borrowed from mattpocockSkills' CONTEXT.md.

## Language

**Skill**: one folder under `skills/<category>/<name>/` with a `SKILL.md` (frontmatter `name` matches the folder). _Avoid:_ prompt, command.

**Failure statement**: the one-line opener `> **This skill exists to stop:** …` — the agent mistake the skill prevents. A skill that can't state one shouldn't exist.

**Group**: an installable set of skills defined in `groups.json` (core, engineer, product, ux, analytics, utilities). Each skill folder sits in exactly one group; a group maps to one plugin and one `--group` value. _Avoid:_ pack, bundle.

**Vendored skill**: a third-party skill kept verbatim with its upstream LICENSE/NOTICE and source commit in `groups.json`. Refreshed by re-copying, never edited in place; kit conventions do not apply to it.

**Feature map**: the `features/` folder of a project-local verify skill: an index plus one file per user- or client-visible feature with four sections (Sub-features, How to get to it, Driving it with <harness>, Gotchas). Owned by `verify-app`.

**Doctor**: a read-only check, run before driving an app, that compares the running instance with what the code requires (build, ownership, versions, dependencies) and reports incomplete coverage instead of passing silently.

**Blind evaluation**: judging a skill change with candidates that receive an ordinary request in clean workspaces and cannot see the rubric, and a judge that sees outputs by neutral label. Owned by `write-a-skill`.

**Exit 0 / 1 / 2**: verification states — pass with evidence / fail with evidence / **unverifiable**. Exit 2 is never a pass; "spec'd" is not "done". Owned by `quality-gates`.

**Claim labels**: `[VERIFIED]` (source + date + scope + still true) · `[ASSUMPTION]` (openly unproven, with a plan to check) · `[GUESS]` (unproven and dressed as fact — the dangerous one). Owned by `analyst`.

**Tier**: ceremony level of a change — Tier 1 just do it · Tier 2 announce and proceed · Tier 3 present options and let someone choose. Ceremony scales with risk, not size. Owned by `change-tiers`.

**Project DRI** (directly responsible individual) coordinates delivery of an outcome and escalates decisions outside their authority. Each subproject can have its own DRI. See `project-management`.

**Critical path** is the sequence of dependent work that determines the earliest possible finish, including handoffs and verification. See `project-management`.

**ADR / Decision entry**: what was decided · why (reasoning) · losing alternatives with their losing reasons. Newest first. Owned by `decision-log`. _Avoid:_ meeting notes.

**Implementation decision**: a taste or design call the agent made while implementing that was not in the request, with the options considered; one bullet in the feature's `decisions.md`. Owned by `decision-log`. _Avoid:_ calling it an ADR.

**Gate**: a checkpoint that blocks progress until evidence exists — never a reminder. A checklist line without a required-evidence column is a "confidence tick", not a gate.

**Problem Frame**: the decision artifact that names owner and stakeholders, evidence-backed actual state, expected state, the gap and why it matters, abstraction level, constraints, assumptions, cause hypotheses, success evidence, and out-of-scope boundaries. It must be solution-free. Owned by `engineering-design-thinking`.

**First-principles mode**: a bounded derivation that separates facts, conventions, and assumptions; decomposes to testable fundamentals; maps their interactions; and rebuilds options. It is used when evidence and familiar patterns conflict, not as permission for endless analysis.

**Solution ideality**: `Benefits / (Resources Required + Harmful Effects)`. It is a comparison lens, not fake precision; every term needs evidence or an assumption label.

**Contradiction**: an apparent need for opposite properties under the same condition. Test separation in time, space, condition, or parts/whole before accepting a compromise; if separation does not work, record the real trade-off and decision authority.

**Learning record**: `Claim -> Evidence -> Decision -> Outcome -> Model update`. Shipping closes implementation, not learning; the observed outcome must update, narrow, or reverse the decision model.

**Essential vs accidental complexity**: essential complexity belongs to the real domain, required state, failure, or coordination; accidental complexity comes from a design choice. The five scan axes are shared mutable state, side effects, dependencies, control flow, and code size.

**Complexity treatment**: `reduce` removes an unnecessary moving part · `isolate` puts a necessary moving part behind one owner and a small interface · `accept` keeps essential complexity explicitly. Moving it behind more indirection is relocation, not improvement.

**Functional Core / Imperative Shell**: an optional architecture in which explicit value transformations and domain rules form the core while required state, effects, dependencies, and coordination stay in the shell. It is not a mandate to use functions everywhere or classes in the shell.

**Feature-first locality**: organize code around a business capability so the behavior, transport, persistence mapping, and feature-local types that change together remain close. It is a default, not permission to ignore a target repository's accepted architecture.

**Dependency DAG**: a one-way directed acyclic graph of package/module dependencies. Go enforces package cycles at compile time; other stacks may not, but the ownership and coupling principle is stack-neutral.

**Consumer-owned contract**: the smallest role/interface defined by the module that needs the behavior, satisfied by a provider and wired at the composition root. Use it for a real independent seam, not for every implementation or as the first response to a cycle.

**Seam**: a boundary where the code meets something it does not own — SQL, a document store, a cache, a gRPC/HTTP client, configuration, or the response shape a client depends on. Fakes may stand in for a seam in pure-logic tests, but a change *to* a seam is only verified against the real thing. Owned by `reality-gate`.

**Reality AC**: an acceptance criterion that can only pass by touching something the agent did not write — a named container-backed test whose `--- PASS` line is pasted, a replay of recorded real requests with a field diff, or a written row/document diffed against the legacy system. `exit 0`, "integration green", and grep gates on prose are not reality ACs. Owned by `reality-gate`.

**Silent skip**: a test harness that exits 0 when its external dependency (Docker, a database) is missing, so the suite reports `ok` having run nothing. Treat any integration result without `-v` output as unverified (exit 2). Owned by `reality-gate`.

**Engine parity**: the integration container runs the same engine version as the deployed database, proven by printing both `VERSION()`s (AC-006). A green run on another version is not evidence — the same statement can fail on one and pass on the other. Owned by `reality-gate`.

**Cost budget**: one measured number per seam a change touches — queries, rows or bytes per request for a database read, calls per request for another service, bytes for a response, rows and transaction span for a write — taken on real-sized data and pasted into the AC (AC-007), before and after. Cost should sit within an order of magnitude of what is served or done; a wider ratio is a design finding, not a tuning knob. Owned by `reality-gate`.

**Environment leak**: a test harness that builds config from whatever the shell or task runner exported (a Makefile's `-include .env` + `export`, a dotenv load in test setup), so the suite tests the developer's machine instead of the code's defaults. The harness clears every key listed in `.env.example`; AC-008 runs the suite through the runner and directly. Owned by `reality-gate`.

**Two clocks**: one comparison decided by two clocks — a time minted by the app compared with the database's `now()`. Host and container clocks drift, so tests make rows due on the database clock and state a tolerance; production code uses one clock per comparison. Owned by `reality-gate`.

**Volume and budget**: the packet section that states the data volume a path sees after 13 months, its latency or throughput target, and the load run or `EXPLAIN ANALYZE` that proves it — or `N/A` with a reason. AC-007 is the per-request cost; this fixes the size it is measured on. Owned by `orchestrate`.

**Land gate**: the land step runs every gate itself on the packet merged with the default branch, then merges with the head SHA and only then removes the worktree. An executor's gate report is not a gate. Owned by `orchestrate` (`scripts/land.sh`).

**TTL-only contract**: a cache whose only correctness mechanism is expiry, chosen when a writer the service cannot observe (another system, an admin tool, a legacy backend in parallel run) makes every active invalidation dishonest. The staleness window is stated; the escape hatch for "fresh now" is an epoch bump that reaches every instance, not a shorter TTL. Data two systems write interleaved is not cached at all. Owned by `engineering-perf-optimization-process`.

**Decision brief**: the form of every question that asks the owner to decide — decision in one sentence · what it is (each PR, ADR, tool or term explained, no bare ids) · why now · options with cost and visible effect · recommendation and why · what happens with no answer (the agent waits and names what stays blocked; a timed default only under named standing authority and only if reversible) · evidence. One per decision; decidable without opening a link. Owned by `ketchup`; required by `orchestrate` and `handoff`. _Avoid:_ asking with a one-liner, bundling ("answer these two").

**Owner decision / action item**: a decision or step only the owner can take — a product choice, approval of an outward-facing or irreversible action not already authorized, spending, access the agent lacks, a scope change. Work the agent can still do itself, and reversible engineering calls, are not action items; the agent decides them and reports them as decided. Owned by `ketchup`.

**Catch-up**: the `/ketchup` message — action-item count first, then what happened since the owner's last message, what still runs, calls the agent made, and one decision brief per action item. The first owner-facing message after a compaction, resume or long silence. Owned by `ketchup`.

**Council seat**: one of four anonymized reviewer archetypes in `product-council` (CEO/Business, PD/Strategy, CTO/Engineering, UX/Human). A seat must state its **acceptance condition**; criticism without one is out of order. By default, Tier 1 and already-approved Tier 2 bypass council. Explicit red-team/pitch requests and consequential product/platform decisions are exceptions: they invoke council directly but do not expand the rest of the workflow unless the work is Tier 3.

**Initiative vs Key Result**: an initiative is a bet ("we believe X moves KR Y by Z because…"); a KR is an outcome with metric + baseline + target + date. Shipping an initiative proves nothing about the KR. Owned by `okr-outcome-architect`.

**Source token**: `[sage]` = upstream Sage repo (github.com/xoai/sage), public. Skills carry no internal-doc links; provenance is in README. A MUST READ step refers to the user's own project file and stops-and-asks when it is missing.

**Work paths**: where skills write inside the repo they are installed in — everything under `.jimmy/` (one namespaced dir, mirrors upstream `.sage/`): `.jimmy/work/<feature>/` (in-progress artifacts: brief, spec, plan, screenshots, `decisions.md` for that feature) · `.jimmy/docs/` (durable outputs: research briefs, audits, voice & tone) · `.jimmy/decisions.md` (global ADRs) · `.jimmy/adr/NNNN-slug.md` (numbered engineering ADRs) · `.jimmy/constitution.md` (project principles). _Avoid:_ `.sage/`, the target repo's `docs/`, tool-specific paths.

## Relationships
- The `routing` skill dispatches problems to skill chains (map: `docs/OPERATING-WORKFLOW.md`).
- `product-council` gates the full Tier 3 flow. Direct explicit red-team/pitch and consequential product/platform requests are council-only exceptions to the default Tier 1/Tier 2 bypass.
- Every self-authored skill carries a Failure statement and a HOW-TO-USE section; canonical upstream bodies stay close to upstream, minus Sage-runtime commands/paths (K5).

## Flagged ambiguities
- "done" — resolved: done means exit 0 (evidence attached), never "spec written" or "code merged".
- "test" (A/B) vs "test" (QA) — say "experiment" for A/B, "verification" for QA.
- "personalization" — reserved for systems choosing among hundreds of options per user; a screen with three options is not personalization.
