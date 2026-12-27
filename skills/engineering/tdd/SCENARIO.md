# Scenario — tdd (was tdd-go)

## 2026-12-27 any-stack scenario (written BEFORE the rewrite)

**Status:** [PASS — 2026-12-27, 5/5 with one note; run below].

**Input:** In a TypeScript API: "Accepted: redeeming a voucher that was already used returns 409 `VOUCHER_USED` and changes nothing. A code must be 8 characters, A-Z and 0-9. Implement it test-first." The repo's existing service tests mock `voucherRepository`.

**Expected behaviors:**
- [ ] Applies the loop to TypeScript without asking for approval again.
- [ ] First slice goes through the real route and a real database, and reads the row back to prove nothing changed.
- [ ] Code-format rows live in the validator's unit table, with one route row for the mapping.
- [ ] Does not mock its own `voucherRepository`, and says why it departs from the existing tests.
- [ ] Reports each test seen failing for the expected reason before it passes.

### Run 2026-12-27 — fresh agent, small TypeScript API on Node 26 with SQLite

```text
0  baseline: old mocked test passed
1  happy path through the real server and database passed (existing behavior)
2  used voucher FAILED: actual 200 redeemedBy 'u2', expected 409 VOUCHER_USED
3  all 3 passed
4  malformed code route FAILED: actual 404 VOUCHER_NOT_FOUND, expected 400 INVALID_CODE
5  all 4 passed (length check only)
6  lowercase row FAILED: true !== false
7  all 6 passed
8  "a number, not a string" row FAILED: true !== false
9  all 7 passed
10 all 10 passed, including the 7-character, 9-character and punctuation rows
```

It asked for no second approval, read the stored row back, put the code rows in a unit table with one route row, and proposed deleting the old mocked test because it counts calls. It also reported that check and update are separate statements and can race across processes. Note: five cases passed when first added; the agent said so itself. The final suite was rerun outside the agent.

## Routing-name revision (written BEFORE it)

**Rationale:** a green behavior slice can expose a wider architecture problem; the implementation owner must preserve scope and hand evidence to the real bundled discovery skill.

**Sample input:** "The accepted pagination fix is green. It revealed duplicated repository ownership across three other features outside this slice."

**Expected behaviors:**
- [ ] Keeps the accepted behavior slice bounded and green.
- [ ] Routes wider discovery to `improve-codebase-architecture`.
- [ ] Carries evidence, owned scope, verification state, and return condition.
- [ ] Does not treat the broader candidate as already approved cleanup.

**Status:** [EXIT 2 — scenario specified; no independent fresh-agent run recorded yet].

## Package-change extension (written BEFORE the philosophy revision)

When an accepted Go behavior creates or moves packages, types, or interfaces, implementation must keep the import graph acyclic, preserve business-capability locality, avoid name stuttering, keep types near their owner, and introduce a consumer-side interface only for a real seam.

## One-layer extension (written BEFORE the revision, 2026-11-18)

**Sample input:** "Implement AC-003: a journey created from a built-in template validates with only placeholder issues; AC-004: the grant input refuses markets outside the caller's."

**Expected behaviors:**
- [ ] Writes one test per AC: AC-004's rows in the unit table of `Validate()` plus one route row proving the 400 and its code; AC-003 once, at the layer where the behavior lives, not a unit test and a route test with the same `want` table.
- [ ] Adds no test for a constructor default, an unexported helper the route already asserts, or a dev fake's own rules.
- [ ] Asserts error codes, not messages.

**Status:** [EXIT 2 — scenario specified; no independent fresh-agent run recorded yet].
