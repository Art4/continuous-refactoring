# Tests that assert, and a coverage floor

Type: task
Status: done

Source: measurements on a copy of a JavaScript target, 2026-12-27 (no GitHub issue)

## Issue

The JavaScript Pack stops at a test runner and ESLint; nothing keeps coverage from falling. Measured:

- 16 of 264 Jasmine specs check nothing: their assertions run after the spec has ended. `failSpecWithNoExpectations` turns
  exactly these red.
- Repaired, they are green with no change to the code. Two earlier tries were red only because the event waited for does not come on every path.
- The repair raised line coverage from 41.3 % to 49.8 %, one central file from 19 % to 78 %: the silent specs had ended before the code ran.
- The number is not stable: 49.78 % instead of 49.85 % in about one run of ten, with c8 and with nyc, since one spec draws random input.
- Per runner: Vitest `requireAssertions`, Jest `hasAssertions` in a setup file and AVA's default turn an empty test red; `node:test` and
  Mocha pass it. Jest's and Vitest's switches also fail a test that asserts with `node:assert` or Chai.
- c8 without `all` reported 100 % on a project with a file no test loads.

## Decided

- Two Stages in Guardrails: `js-tests-assert`, then `js-coverage-floor`, which waits for it. Where the runner has no switch the first
  does not apply, and none is built.
- The floor stands in the coverage tool's own config, not in `.coverage-floor`: c8, nyc, Jest and Vitest enforce it by themselves, on every
  system, and a target with PHP beside it needs two floors.
- No rule on a number that swings between runs: one spec of one target showed it, and an agent may well settle it by itself. A real run
  is watched for it first. A rule was written, played in r37 B and taken out again before the merge.
- No Stage raises coverage to 100 % yet.
- The Tool of the runner is now `js-testing`, since a Tool with two Stages needs a slug of its own; the Stage `js-test-runner` keeps its name.

## Resolution

PR #380. r37 A and B passed; the text was made clearer afterwards, as named in the pull request.
Two real runs on a target built both Stages from this branch; the text needed no change for them.
