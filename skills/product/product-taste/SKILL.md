---
name: product-taste
description: >-
  Use when deciding which product detail to keep, change, borrow or remove at a customer journey transition, comparing competing experiences, or turning a subjective preference into a testable standard for a specific audience.
---

# Product taste

> **This skill exists to stop:** copying a polished interaction or optimizing a visible step while losing the outcome the customer came for.

## 🤖 0. HOW TO USE

- **Quick choice** for one reversible decision. Answer inline with the audience, transition, choice, cost and reversal condition.
- **Compare** two alternatives for the same task. Return the comparison and one decision card below. Include the current experience if it is a viable alternative.
- **Review** a previous decision against new evidence. Quote the original prediction, identify surprises and revise the rule with an exception. If the prediction is missing, label the review retrospective.

Use the smallest mode that answers the question. Reuse any existing journey or interview notes. For a full map, use `ux-discovery` if available. For an unknown underlying need, use `jtbd` or ask about the last actual attempt. Neither is a prerequisite. Keep the answer inline unless a durable record is requested, then use `.jimmy/work/<feature>/product-taste.md`.

## 1. Locate the decision

Identify who is doing what, the constraint, what happened just before, and what they must be able to do next. Include offline alternatives and doing nothing when relevant. Pick one consequential transition. A journey can loop, skip a stage or end successfully.

Separate direct observations, reported experiences, measured behavior and hypotheses. Include source and scope when available. A screenshot establishes visible content. A walkthrough establishes a possible path. Neither establishes typical behavior, emotions, learning, demand or design intent. If the decision depends on missing evidence, state the smallest observation needed and make any interim recommendation conditional.

## 2. Compare choices in context

Define good in observable terms before comparing. Keep the task and constraints constant. Look at one concrete detail such as default selection, ordering, timing or recovery. Ask what disappears if the detail is removed. Name the person who benefits from the alternative.

| Option | Observable detail and source | Predicted effect on the next action | Cost or excluded user |
|---|---|---|---|
| Current or simplest path | | | |
| Alternative | | | |

Do not reward novelty, fewer clicks or visual similarity by default. Preserve friction that prevents a meaningful error. If a full comparison is impossible, avoid inventing a winner and recommend a reversible probe.

## 3. Make and revisit the call

- **Choice.** Keep, change, remove or defer one detail. State the trade-off, what work to drop, and the context where the other choice wins.
- **Prediction.** State what a person will be able to do, in what window, compared with what baseline. Include one cost that must stay acceptable.
- **Evidence.** Choose the smallest discriminating test. For rates define the eligible population before the change, observation window and missing outcomes. Compare equivalent tasks. Separate a qualitative probe from a causal test.
- **Reversal.** Say what would make you change course. Do not invent thresholds, owners, results or deadlines. End with an actionable next step within the requested scope.

For reuse, record the transferable principle with its exception and a dated example. Keep observations separate from the decision. Respect existing approval boundaries.

## Applied context (edtech)

Use these prompts selectively. A trial lesson can precede purchase.

| Moment | Evidence worth looking for |
|---|---|
| Discover a gap | The learner identifies a concrete mismatch between present ability and goal. |
| Consider paths | They can explain why a plan fits better than self-study or waiting. |
| Purchase | They can describe the commitment, price and limits before agreeing. |
| Start | They can select a first activity appropriate to their gap. |
| Practice and succeed | They independently apply a correction to a comparable unseen task. |
| Continue or finish | Their next step follows from remaining needs. Completion can explain departure. |
| Recommend | They can describe an outcome and who might benefit. Sharing remains voluntary. |

Example rule: after an error, offer a concise reason and optional practice. Allow a fluent learner checking a known answer to skip it. To test learning, give both variants the same independent follow-up task. Count first-attempt successes among all eligible learners and report skipped attempts separately. A delayed check is needed to assess persistence.
