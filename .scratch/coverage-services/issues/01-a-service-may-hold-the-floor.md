# A coverage service may hold the floor

Type: task
Status: done

Source: maintainer, 2026-12-27, before the coverage slice of the JavaScript Pack (no GitHub issue)

## Issue

Projects may use Codecov or a like service that measures coverage and can fail a pull request that lowers it. The
suite knew none of them: `test-coverage-floor` always asked for a committed `.coverage-floor`, so such a project would get
a second floor beside the first, and every merge request would raise it.

## Decided

- Recognise, never set up: an account, a token and data at a third party are the human's decision.
- What the service does counts, not its name: it holds the floor where its check on the whole project's coverage can fail. One that only
  shows leaves the floor missing. Unclear → the newest merge requests' checks, then a question on the ticket.
- Where it holds the floor, no `.coverage-floor` is written; a tolerance is the target's choice.
- The suite still measures locally for the numbers per class.
- One reference for every language, `coverage-service.md`; the PHP Pack uses it first, the JavaScript Pack's coverage
  Stage next.
- Codecov's documentation, read 2026-12-27: `target: auto` compares with the base commit, `informational: true` always passes.
  What Codecov does without a configuration file was not found there, so the text does not claim it and has the run read
  the checks.

## Resolution

PR #376. The rule stands in `coverage-service.md`. Played: r36 A and B, pass, every line.
