# Stack notes

Only traps that have cost real time or that older examples get wrong. General syntax is left to the official docs; check the installed version before copying an API.

## Go

- **Container tests** sit behind a build tag (`//go:build integration`). Without Docker they fail unless an explicit variable (`INTEGRATION_SKIP_OK=1`) opts into skipping. Run with `-v` and quote the `--- PASS` lines.
- **`testing/synctest`:** use `synctest.Test(t, func(t *testing.T) { … })`. The experimental `synctest.Run` from Go 1.24 is gone from current releases. Inside the bubble, time is fake; keep real networks and containers out of it.
- **Loop variables** are per iteration since Go 1.22 (module's `go` line); `tt := tt` is only noise there.
- **Goroutines:** run with `-race`, and check leaks in `TestMain` with `goleak`.
- **Readiness:** wait on a health check or a successful ping with a deadline, never `time.Sleep`.
- **Query-plan assertions** depend on what `ANALYZE` sampled. With a skewed seed the default sample can miss the key and the planner picks a sequential scan. Raise the statistics target first (`ALTER TABLE t ALTER COLUMN user_id SET STATISTICS 1000`).

## TypeScript and React

- **Types are not tests of input.** Data from an API, storage or a form is unchecked at run time. Test the parser at the boundary with a captured payload.
- **Intercept at the network,** not by mocking your own hook or API module: a mocked hook hides a wrong URL, a wrong body and a missing loading state.
- **Find elements as a user does:** role and accessible name, then visible text. A test id is the last choice. Await the result that appears; do not sleep.
- **Fake timers** must be restored after each test, and user-event needs to be told to advance them, or the test hangs.
- **jsdom has no layout.** It cannot prove overlap, scrolling, truncation or contrast. Use a real browser (`verify-app`'s layout sweep).
- **Query caches** are created per test with retries off; a shared client leaks data between tests and turns an error case into a timeout.

## Any stack

- **Time of day:** a rule about quiet hours, daily caps or month ends passes by day and fails at night when the code reads the real clock. Inject the clock and pin instant and time zone.
- **Failure on an unrelated branch:** suspect the clock, sampled statistics, shared state or machine load before the diff. Rerun that one test alone.
