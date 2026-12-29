---
name: project-management
description: >-
  Use when a project lead needs to coordinate delivery across people, set up a project working doc,
  recover a slipping milestone, or draft a weekly project update. Use orchestrate for coding agents
  and retrospective for a completed project.
---

# Project management

> **This skill exists to stop:** a team reporting steady progress while a dependency makes its promised outcome impossible.

## 🤖 0. HOW TO USE

Pick the smallest output that answers the request. Use the audience's language.

| Situation | Output | Read when needed |
|---|---|---|
| Start a project or split ownership | Working doc with a testable goal, linked milestones, ranked risks and owners | [Working doc](references/working-doc.md) |
| Run a check-in or replan | What changed, effect on delivery, next actions and next check | [Team routines](references/team-routines.md) for meetings and channels |
| Recover a threatened launch | Earliest credible finish, gap, recovery options, escalation and when to stand down | Steps 2–4 below |
| Brief stakeholders | A ready-to-send update for the named audience | [Weekly update](references/team-routines.md#weekly-update) |

Reuse the accepted goal, team notes, tracker and latest results. If context is thin, show what can be concluded and mark the gaps. Ask only when the answer changes a material decision. A broadcast request alone needs only the draft. For file output, maintain one working doc at `.jimmy/work/<feature>/project.md`; keep history when updating it. Respect existing authorization for any external action such as posting, booking meetings or changing assignments.

## 1. Give people an outcome they can own

Identify the directly responsible individual (DRI), the decisions they can make, and who can change scope, staffing or dates. Compress the goal into one message a teammate could use to choose between two tasks. Include who benefits, the observable finish, the constraint and why it matters.

When one person can no longer track the details, split by independently verifiable outcomes. For each, name an owner, what they can decide, the evidence they owe the next team and when that team needs it. Give them responsibility for coordination and escalation too. Budget for the technical work they will have to put down. Mark proposed assignments as proposals.

## 2. Work backwards from the finish

- Trace the chain that governs delivery, including waits, reviews, integration and verification. Work backwards to the latest safe handoff. Then work forwards from current evidence. Add serial durations, take the latest of parallel prerequisites and check shared capacity, calendars and time zones.
- Compare the original target with the new forecast. State the gap or remaining margin, assumptions and source of each critical estimate. An earliest possible finish is a lower bound. If timing is unknown, give the condition for meeting the date and the missing estimate. Keep uncertain later milestones coarse.
- Compare each check-in with the last plan. Flag a missed handoff even if every other task is complete. Preserve the previous baseline when dates change. Report completion only against the agreed evidence.

## 3. Shorten the feedback loop

Protect time for the DRI to reconsider priorities. Run one **OODA** cycle on the most consequential uncertainty.

1. **Observe** what changed, with its source and time. Reconcile conflicting reports or show which claim needs checking.
2. **Orient** by ranking open questions by what they could invalidate and how soon an answer matters. Check who is actually working on the first one.
3. **Decide** which result would change the plan. Choose the quickest credible check. Run independent checks in parallel where capacity allows. Keep people on useful work when priorities swap.
4. **Act** within authority. Name who gets the answer, by when, where it goes and what happens for each result. If waiting for evidence, end with the next checkpoint and trigger. Do not simulate a reply.

## 4. Escalate while options remain

When a required handoff is already infeasible or the next routine check would be too late, surface it now. Compare feasible options against the same constraint. Extra people help only if they shorten the limiting step. Show the cost of cutting scope or moving the date. Preserve required acceptance checks.

For an owner decision, use `ketchup` if available. Otherwise give the decision, evidence, deadline, options and tradeoffs, recommendation, and what stays blocked without an answer. Continue independent work. A proposed change is pending until accepted.

In a crisis, shorten the interval between the teams producing and using evidence. Share the result and revised priorities with affected people. Name the condition for returning to normal cadence, recognize progress and plan relief for people covering the surge. For an ongoing team review use [team routines](references/team-routines.md#review-the-way-the-team-works). For a closed incident or durable lessons use `retrospective` if installed.

## Applied context (edtech)

A pilot needs scored answers by Friday noon. Scoring takes four hours after the answer key is approved, so approval is due by 08:00 at the latest. A Thursday rehearsal with sample answers can expose integration defects. It cannot prove the final key is correct. If approval slips past 08:00, tell the pilot lead which promise needs to change.
