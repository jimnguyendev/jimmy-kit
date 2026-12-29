---
name: orchestrate
description: Coordinates repository work with executor subagents. Size the task, write a short brief, dispatch, verify, land once. Use when the user asks to orchestrate, dispatch, delegate, land, or resume work across agents, or invokes /orchestrate.
---

# Orchestrate: root decides, executors code, land once

The root is the model in the conversation. It owns scope, the brief, integration, the real-app check and the report. Executors implement. Nothing lands on an executor's word: the root reads the diff and runs the checks.

## Size the task first

| Size | Example | Who codes | Written | Checks before merge | Real-app check |
|---|---|---|---|---|---|
| Tiny | ≤100 lines, one package, a fix | root | nothing | build, vet, lint, unit tests of the touched package | when UI or an outside service is touched |
| Small feature | one feature, backend + UI | root, or 1–2 executors in parallel when backend and UI split cleanly | a brief; an ADR only when the repo's ADR rules require one, in the same MR | the repo's fast gates + container tests of touched packages only | before coding (the outside dependency) and before merge |
| Big | cross-feature contract, queue/lock/retry semantics, more than a day | executors in a wave | ADR first, one brief per executor | the repo's full gate set once on the wave branch | per unit |

Pick the smallest size that fits. Escalate for risk, never for process.

## Prove the risky part first

Before dispatching, spend up to 10 minutes trying the outside dependency for real: the third-party API, an OAuth consent, a cloud console setting, a production config. Gates never find a disabled API or a missing permission.

## Brief (the executor prompt, at most 30 lines)

1. Goal: the user-visible behaviour, one or two sentences.
2. Context: the files and facts the root already read, and the existing code to copy.
3. Contract: only when two executors run in parallel. Routes, fields and codes, fixed by the root.
4. Owned paths and checks: what it may edit; the narrow test commands for the touched packages.
5. Report: commit (never push), files with one line each, checks with exit codes, decisions the brief did not spell out with the options considered (`decision-log` section 4), anything unsure.
6. Frontend UI (when a screen changes): the lines of `routing`'s Frontend UI rule: the project's `DESIGN.md` and `emil:emil-design-eng` before building, `emil:break-ui` and `emil:fix-layout-shift` findings in the report.

Executors stage and commit. They never push, tag, land, or write to shared databases. If the code contradicts the brief, they stop and report.

## Verify and land

- Read the diff. Fix small integration gaps yourself instead of dispatching again.
- Land once with the repo's land command. It merges main, runs the gates, and opens and merges the PR/MR.
- Gates test what the diff can break, not the whole repo: unit tests of the changed packages and the packages importing them (`make test-affected` in a go-starter-kit service), container tests of the touched packages only, at most two packages at a time. A full suite on every land overheats a laptop; it runs before a release or when the user asks.
- A failure in a package the diff did not touch is a flake until shown otherwise. Rerun that one test alone; if it passes, land. Never rerun the whole suite to be sure.
- Walk the change in the running app, on the environment the user tests on, before reporting. A UI change walks after `routing`'s Frontend UI checks; a user correction of a screen goes into `DESIGN.md` (`emil:learn-taste`) before the session ends.

## State

Git history and the PR/MR are the record. If the repo keeps a sprint log, add one line per landed change. No per-step logs, no handoff rewrite per land.

## Report

Lead with what works now and what does not, then the user's next action. Pass on the decisions the executors reported, together with your own. Name every check that ran and every one that did not.

## Scripts

- `scripts/land.sh <worktree> "<title>"`: merge main, run the gate file (`ORCH_GATES_FILE`, gates limited by paths), push, open and merge the PR/MR. GitLab needs `GITLAB_TOKEN` (api scope) and `GITLAB_PROJECT`. `ORCH_MAX_LOAD=0` skips the wait for a quiet machine.
- `scripts/gates.sh [--base <ref>] <worktree> [gate-file]`: the gates alone. A line `name @glob,glob: command` runs only when the diff touches a matching path.
- `scripts/orchestrate-context.sh snapshot|resume`: PreCompact and SessionStart hook that keeps the root's state across a compaction.
