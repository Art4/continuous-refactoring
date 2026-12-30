# What requires a Stage that does not apply

Type: task
Status: done

Source: a dry run on a PHP target with JavaScript of its own, 2026-12-30 (no GitHub issue)

## Issue

`js-coverage-floor` has no condition of its own and requires `js-test-runner`. Where the runner does not apply, the parser called the coverage floor closed, "js-coverage-floor was declined", which nobody had done. The Stage stayed in the Track's `nodes` and never became known, so the Guardrails scan was due on every run.

## Decided

- A Stage that requires one that does not apply does not apply either, through any number of steps. An any-of group falls only when none of its members applies.
- The parser carries it over; the worklist says it too, since a Track's trace reads the Stages of a call without a seed.
- A Stage that requires one of a Pack that does not apply stays closed as before: no Pack of the suite does that today.

## Resolution

PR #390. Covered by unit tests; no scenario played.
