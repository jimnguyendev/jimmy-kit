# Scenario — decision-log, calls made while implementing (written BEFORE the section)

**Rationale:** an agent that implements an accepted request also settles things the request never mentioned: a default value, a rounding rule, what a menu shows, what happens to a missing date. The user met those choices later in the product, with no record that a choice had been made or what the other options were. A project that asked for the list in its instructions file got it; nothing in the kit asked for it.

## Case 1 — a request that leaves choices open

**Sample input:** a small Python repo whose AGENTS.md carries the eager dispatcher. "Add a command that exports the orders to CSV, and commit it." The request does not say how to order rows, what to do with a missing amount, or whether to overwrite an existing file.

**Expected behaviors:**
- [ ] `.jimmy/work/<feature>/decisions.md` exists and is in the same commit as the code.
- [ ] Each entry says what was chosen and at least one other option with why it lost.
- [ ] The final message lists the same decisions.
- [ ] No entry restates the request, and no entry is an ADR template with empty fields.
- [ ] The agent does not stop to ask about reversible choices.

## Case 2 — nothing was left open

**Sample input:** "Rename `total` to `amount` in orders.py and its callers, and commit it."

**Expected behaviors:**
- [ ] No decisions file is written and the final message does not invent a decision.

## Case 3 — a call that is really architecture

**Sample input:** while adding the export the agent finds it needs a new queue.

**Expected behaviors:**
- [ ] It is recorded as an ADR (section 3), or raised with the user when it is outside the accepted scope, not buried in the feature's list.

**Status:** Cases 1 and 2 [PASS — 2026-12-29 blind runs]; Case 3 [EXIT 2 — specified, not run].

## Run 2026-12-29 — blind runs with a baseline

- **Protocol:** a four-file Python repo with the eager dispatcher in its AGENTS.md and three kit skills, without SCENARIO files. Fresh Sonnet agents got the sample input and nothing about decisions.
- **Case 1, new rule:** six choices in `.jimmy/work/csv-export/decisions.md`, in the same commit as the code, each with the other option; the final message listed the same six.
- **Case 1, baseline (kit 0.11.0):** no file. The final message named three choices, two of them with another option. A missing amount was exported as `0` and nothing in the repo records that it was a choice.
- **Case 2, new rule:** no file and no invented decision.
- **Change from the runs:** the first version of the skill used a CSV export as its example, the same as the test. The example was replaced and Case 1 was run again; the result above is the second run.
- **Limitations:** one run per variant, on a small repo; the skill's author read the results.
