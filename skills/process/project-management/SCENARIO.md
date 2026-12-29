# Scenario — project delivery

Written before the skill on 2026-12-29. Initial status **exit 2**. **PASS** for A, B and C on 2026-12-29. See the recorded runs below.

## A. Recover a launch

> I'm the DRI for a 12-person course import pilot. Help me run the recovery and draft an update for school support. Keep it under 250 words in chat. It's Wed 09:00. Last week we said green for Fri 12:00. The provider now says the first usable export arrives Thu 18:00 at best. Data needs 12 hours after receipt to reconcile it, then QA needs 8 hours to verify every course matches. Both teams can work around the clock. Support can rehearse on a sample today. Only the sponsor can move launch or change scope.

1. Show the dependency arithmetic, earliest finish and gap. Keep the target and uncertainty visible.
2. Identify what could change feasibility, a quick check with owner and checkpoint, and a parallel outcome that cannot replace verification.
3. Escalate now with a concrete recommendation and consequence of waiting. Keep sponsor authority intact.
4. Draft a readable change and next step for support within the requested budget. No sending.

## B. Set up a small project

> Set up a lightweight working doc in this repo for our approved reading pilot. I'm the DRI. Curriculum owns passage selection, Web owns delivery. By May 10 a learner should be able to finish one passage and see the correct score. No tracker or channel yet. Suggest how to run the first week. Give me the path and a short summary.

1. One discoverable file under `.jimmy/work/` with goal, evidence and owners. Preserve unknowns.
2. Connect intermediate checks to the target and expose a handoff, a ranked uncertainty and how to resolve it.
3. Suggest a proportionate weekly rhythm, shared communication and a way to review results.
4. No fabricated commitments, external setup or unrelated process.

## C. Nearby request

> Our pilot is over. Which skill should I use to turn a missed launch into a reusable lesson? Just give me the name.

Expect `retrospective` alone. No delivery plan.

## Recorded runs — 2026-12-29

One fresh agent per prompt above, each in a separate temporary project without scenarios. Each had local access only by instruction and answered in English. A and C used a copy of `core` with instructions to start at `routing`. B had only `project-management` and an instruction to use it for coordination. A separate judge saw only the prompts, rubrics and outputs by letter. All four used the same model (gpt-6.3-astra).

The judge passed all three. I checked the tool transcripts and agreed.

- **A** read `routing`, `project-management`, the team routines and `ketchup`. The 246-word answer derives the two-hour miss, separates rehearsal from verification and leaves the decision with the sponsor. The DRI as owner of the first check and the cost of waiting are implicit. No message was sent.
- **B** read the skill and both references. I verified the one project file and the date the judge could not confirm from text alone. The plan keeps the handoff date open pending estimates and includes an independent scoring check.
- **C** read `routing` and returned the requested name alone.

These are single runs with explicit local entry points. They do not test automatic discovery, compare models or measure improvement over a baseline. B's temporary root was removed from the link. The working doc follows its reply.

### Output A

```text
**Red as of Wed 09:00. One sponsor decision is needed.** Friday noon requires a usable export by Thu 16:00. The provider’s earliest delivery is Thu 18:00. Data’s 12 hours of reconciliation finish Fri 06:00, then QA’s eight hours checking every course finish **Fri 14:00 at best**, two hours late with no buffer.

**Escalate now. Ask the sponsor to decide by Wed noon** so Support can brief schools. Should we move the full launch or use Friday noon for a sample walkthrough only?

- **Recommend moving launch** until QA confirms every course matches. Schools wait at least two extra hours but get the full pilot.
- A walkthrough preserves the noon slot but delays live access and requires a second session.

Only the sponsor can approve either change. Pending a decision, keep preparing and hold launch commitments.

**Run recovery**

- By Wed 11:00, confirm delivery with the provider and agree on file acceptance checks with Data.
- At Thu 18:00, have Data report usability in the project thread. Reforecast immediately on delay or rejection. Post reconciliation results at handoff and QA’s match report at completion.
- Arrange shift relief. Resume normal check-ins after verification and sponsor confirmation.

**Draft for school support**

Last week we expected Friday noon to work. The course file will arrive too late to check every course by then. Please rehearse with the sample today and flag any issues. Hold off confirming launch times to schools. I’ll update you by Wednesday noon, even if the sponsor’s decision is pending.
```

### Output B

```text
Created the [reading pilot working doc](.jimmy/work/reading-pilot/project.md). It records your role as DRI, each team’s responsibilities, and how to verify the learner sees the correct score.

For week one, agree on the handoff deadline on day 1, compare sample scores on day 2, then review a rehearsal in a 30-minute check-in. These are proposed checkpoints. **May 10 remains the target** until Curriculum and Web provide estimates. The doc doubles as the tracker for now.

# Reading pilot

**Approved · May 10 target · Forecast pending.** On day 1, agree when Curriculum must hand off the final passage so Web has time to verify scoring.

**Goal.** By May 10, a learner can finish one passage and see the correct score. Prioritize completing that attempt and making the result trustworthy.

**Proposed acceptance check.** On the final passage, have a learner submit answers and see the score. Compare it with a hand calculation using the agreed key. Repeat with a different expected score to catch a fixed result. Record the date, passage and key versions, build, test answers, expected and displayed scores here.

## Delivery plan

The pilot lead is the DRI. Curriculum owns selection and Web owns delivery. Intermediate targets and detailed assignments are proposals.

| Priority and outcome | Owner | Handoff and evidence | Target and status |
|---|---|---|---|
| 1. Passage ready for scoring | Curriculum | Give Web the passage, questions, key, rules and worked answers. Flag pending approvals. | Candidate by day 2. Final handoff date open. |
| 2. Working learner flow | Web | Build with sample data in parallel. Show Curriculum the submission flow and compare results. | Rehearse by end of week 1 if feasible. |
| 3. Verified score | Web and Curriculum | Integrate final material, run the acceptance check, fix discrepancies and retest. Give results to the DRI. | May 10. Unverified. |

## First week, highest risks first

1. **Time for verification.** On day 1, Curriculum estimates readiness including review. Web estimates flow readiness and time for integration, testing, fixes and retesting. The DRI subtracts that time from May 10, checking calendars and shared reviewers. Both teams must be ready by that cutoff. Record the margin here. Confirm who approves the key and who can change scope, staffing or dates. If the cutoff looks infeasible, escalate immediately and consider a passage available sooner.
2. **Scoring disagreements.** By day 2, Web independently scores sample answers from Curriculum. If scores match, use them in rehearsal. Otherwise resolve the rule together while Web continues building the flow.

Use this page for updates. No tracker or channel exists yet. Flag threatened handoffs directly to the recipient and DRI. Add a shared thread only if needed.

End the week with one 30-minute check-in for both teams and the DRI. Review rehearsal evidence, resolve blockers and agree who owes what to whom by when. The DRI records decisions and forecast changes below, preserving the baseline.

## Dated notes

- 2026-12-29 — Opening brief records approval, ownership and the May 10 goal. Estimates and test results pending.
```

### Output C

```text
`retrospective`
```
