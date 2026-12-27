---
name: tdd
description: Implement already accepted behavior or a bug fix test-first, in any stack. Use when public behavior, interface, and scope are settled and code must be added or changed in vertical red-green-refactor slices, or when choosing which layer a behavior is tested at and what may be faked.
---

# TDD — one behavior at a time, against real things

> **This skill exists to stop:** accepted behavior from being implemented in broad batches against guessed contracts, with fake-backed tests that stay green while the real system breaks.

## 🤖 0. HOW TO USE

- **Build** (default): implement one accepted behavior at a time: RED → GREEN, then refactor.
- **Bug fix**: start from one failing example that shows the reported symptom.
- **Handoff**: pass unsettled decisions, wider architecture evidence, or leftover pure cleanup to their owner through the routing contract below.

Output: passing behavior tests through public interfaces and a bounded implementation. Report the test you saw fail, the change, and the test you saw pass.

The target project's own test rules win where they differ. For traps in Go, TypeScript and React, read [references/stacks.md](references/stacks.md) when working in one of them.

**Skip it for:** a change that copies an existing pattern exactly (copy it, add one test after), a pure refactor (keep the existing tests green; `zero-tech-debt` for cleanup), a spike (test after deciding to keep the code), and visual appearance (a unit test cannot see it; use `routing`'s Frontend UI rule).

## Routing contract

Read [skill-routing.md](../engineering-design-thinking/references/skill-routing.md) before transferring work. This skill owns the implementation of accepted observable behavior. Never encode an unsettled contract as a test: pause and hand the failing example and the alternatives to design.

When an accepted slice creates or moves packages, types, or interfaces, read [engineering-philosophy.md](../codebase-design/references/engineering-philosophy.md): keep the import graph acyclic, keep types near their owner, avoid stuttering names, and add a consumer-side interface only for a real seam. Go enforces package cycles at compile time; the rule is stack-neutral.

## 1. Plan the slices

Look at the inbound handoff first. If it carries accepted behavior, interface, scope and risks, start; ask only about a field that is missing or contradictory.

- Read the code around the change and use the project's own vocabulary (`CONTEXT.md`, decision records) in test names.
- List behaviors as outcomes someone can observe: "returns 409 when the voucher was already used", not "calls repo.Exists".
- Give each behavior one test at one layer (section 3), riskiest first.

## 2. The loop

```text
WRONG  write cases 1..5, then handler + service + storage in one go
RIGHT  case 1 → smallest real path that passes → case 2 → grow the path → …
```

1. **First slice is real end to end.** One happy path through the actual entry point to the actual store. It proves the wiring; it need not be elegant.
2. **RED.** Add one case. Run it and read the failure: it must fail for the reason you expect. A test that passes at once, or fails on a typo, proves nothing yet.
3. **GREEN.** The smallest change that passes this case. No field, option or branch for a case that does not exist.
4. **Repeat.** What the last slice taught decides the next case. In a table test, grow the table one row at a time.
5. **Refactor only on green**, in small steps, rerunning the tests. If a step turns them red, undo it.

Cases written in bulk test imagined behavior, and settle the shape of the code before anything has been learned.

## 3. One behavior, one layer

| Behavior | Test it at | Prove |
|---|---|---|
| Pure decision (pricing, parsing, state transition, formatting) | unit table, no fakes | returned value, expected taken from the spec or a reference implementation |
| Query or storage mapping | the real engine in a container, tracked migrations | what is written is read back |
| A route, job or consumer | acceptance: real router, middleware and storage | response body and persisted state |
| Client of a service you do not own | replayed captured responses, plus a contract check | request sent, response mapped |
| Screen interaction | rendered component, driven as a user does (role, label, keyboard) | what the user sees and what was submitted |

- Input rules: every row lives in the validator's unit table; the route carries one row, proving the rule reaches the caller as the right error.
- If two layers assert the same `want` values, delete one.
- No test for a private helper that a public test already covers, a default, a getter, or a fake's own rules.
- Assert the error code the caller branches on, not its message. A message is asserted once, only when it is user-facing copy.

## 4. What may be faked

1. **Only what you do not own or control:** other services, message brokers, object storage, the clock, randomness. Databases run for real.
2. **Never the feature's own repository, store or service.** Mocking them tests the mock.
3. **Four or more fakes in one test:** stop. Move the decision into a pure function with a unit table, and leave a thin shell covered by one acceptance test.
4. **Every fake has a check against the real thing:** a contract test or a recorded response. Otherwise the fake and the code share the same wrong guess.
5. **No change-detectors:** never assert SQL text, call counts, call order, or private state. A test edited during a pure refactor is a defect in the test.
6. **Shared schemas are contracts.** When another application writes the same database, use its dumped schema and real-shaped, sanitized rows.

## 5. Before calling a slice done

- [ ] The test was seen failing for the expected reason, then passing.
- [ ] It goes through a public interface and would survive renaming every private function.
- [ ] The production change is the minimum for this case.
- [ ] Time, randomness and time zone are pinned where the result depends on them.
- [ ] The slice touches storage, cache, a client, config or a response shape: one check against the real thing was seen running (`reality-gate`). Fakes never close such a slice.
- [ ] A missing container fails the run. `ok` with skipped tests is not evidence.
- [ ] The narrowest tests covering the change ran; the full suite is for the project's release gate.

## Cross-references

- `reality-gate` — what counts as evidence at a seam.
- `diagnose` — the cause of a bug is not known yet.
- `engineering-design-thinking` — a slice exposes an open contract or boundary.
- `improve-codebase-architecture` — green work reveals a wider problem outside the slice.
- `zero-tech-debt` — approved cleanup remains after green.

## Applied context (edtech)

Accepted: "a learner whose trial has expired cannot start a speaking test". First slice: one acceptance case that seeds an expired trial, calls the start route and reads back the refusal code and the absence of a session row. The expiry rule then gets a unit table: active, expires this second, expired, with the clock pinned.
