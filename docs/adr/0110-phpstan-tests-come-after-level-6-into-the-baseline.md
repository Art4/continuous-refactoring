# PHPStan Tests comes after level 6, and its findings go into the baseline

> Supersedes in part [ADR-0108](0108-phpstan-analyses-the-tests.md): the order, the rollout by directory through
> `phpstan.tests.neon`, and the rule that nothing goes into the baseline.

ADR-0108 took the tests in without a baseline, one directory per merge request through a second config, so that
the findings never filled `phpstan-baseline.neon`: with level 6 waiting for the Stage, it ran at level 5, where a
baseline with entries would leave a Safety Net level unfulfilled and stop structural work. But a merge request
without a baseline can only state that it fixed findings; a reviewer cannot see which. With a baseline, each diff
shows the entries it removes. The Safety Net is reopened only because of where the Stage sits.

## Decision

- **After level 6.** `phpstan-tests` requires `phpstan-level-6`; level 6 no longer waits for it. A baseline with
  entries then leaves a Guardrails level unfulfilled, never the Safety Net.
- **One merge request.** It adds the directories PHPStan does not analyse yet to `paths` and regenerates the
  baseline, fixing nothing. Which directories, it reads from `autoload-dev`, else the test suites of
  `phpunit.xml(.dist)`; tests under a path already analysed need nothing. The Stage is fulfilled once they are in
  `paths` and the analysis is green with the baseline.
- **The level's own ticket clears them.** The entries belong to the current level, so "PHPStan Level N: shrink the
  baseline" works them part by part, and the next level waits for the empty baseline as always. A finding in the
  tests whose cause is in the production code gets a ticket of its own, and its entry stays until it is done.
- **The extensions stay as they were**: their findings are taken in rule by rule with `Not yet:`, never into the
  baseline, since they fall in production code too and PHPStan PHPUnit is a Safety Net Stage.

## Considered Options

- **The baseline split by path**, entries under the test directories belonging to the Stage. Rejected: it takes a
  layout for granted, tests apart from the code, that a target need not have.
- **A mark in `phpstan.neon` naming the paths the Stage added.** Rejected: a second owner of one file, where moving
  the Stage after level 6 needs none.
- **Waiting for an empty baseline before the Stage.** Rejected: not expressible in the model, and the diffs show the
  removed entries either way.

## Consequences

- A target climbing the chain takes its tests in at level 6, with somewhat more findings than at level 5.
- `phpstan.tests.neon` is gone from the suite.
