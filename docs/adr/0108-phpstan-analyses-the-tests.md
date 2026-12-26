# PHPStan analyses the tests, at the level of the code

> Superseded in part by [ADR-0110](0110-phpstan-tests-come-after-level-6-into-the-baseline.md): the Stage comes
> after level 6, in one merge request, and its findings go into the baseline.

> Amends [ADR-0103](0103-phpstan-extensions-take-no-baseline.md): PHPStan PHPUnit has an effect only where the tests are
> analysed, and a Stage of its own brings them in.

A target whose `phpstan.neon` analysed only its production code stayed that way: `phpstan-level-0` let the tests be
appended, and only on a new adoption; no Stage read `paths`. PHPStan PHPUnit was then fulfilled at once without
effect, and the order that puts it before level 1 so the tests' false alarms are not fixed by hand assumed tests that
were not analysed. In a target at level 9 on `src` alone, a trial over the tests reported about 900 findings, and the
tests the coverage tickets write add to them.

## Decision

- **A new adoption takes the tests in.** `phpstan-level-0` puts every `autoload` and `autoload-dev` directory into
  `paths`, so the tests are analysed from level 0, where they cost almost nothing.
- **A Stage `phpstan-tests`**, "PHPStan Tests", Guardrails, requires `phpstan-phpunit`; `phpstan-level-6` waits for it,
  so a rejection releases level 6. Fulfilled when every `autoload-dev` directory, or with none the test suites'
  directories of `phpunit.xml(.dist)`, is in `paths`, no `phpstan.tests.neon` is left, and the analysis is green. An
  adoption at level 0 fulfils it at once.
- **The tests at the level of the code**: one config and one chain, and every later level raises the tests too.
- **A baseline ticket cut by directory**, the fewest findings first, counted in a temporary config. A second config,
  `phpstan.tests.neon`, includes `phpstan.neon` and lists the finished directories; CI runs it beside the main
  config, and the last part moves them into `phpstan.neon` and deletes it. Nothing goes into the baseline. A part
  changes test code only; a finding caused in the production code gets a ticket of its own, and its directory waits.

## Considered Options

- **A stricter `phpstan-level-0` or `phpstan-phpunit`.** Rejected: on an existing code base the findings would go into
  the baseline, leaving the level unfulfilled and, below level 6, holding up the Safety Net.
- **A lower level for the tests.** Rejected: a second config with a level of its own, a second CI job and a chain of
  its own to keep.
- **The Stage in the Safety Net.** Rejected: structural work does not need the tests analysed.
- **The coverage Stages wait for it.** Rejected: that holds up the work of more value; the rollout absorbs the tests
  they add.
- **`phpstan.rollout.neon` as the second config.** Rejected: the strict rules' rollout uses that name, and both may
  run at once.

## Consequences

- A target already past level 6 gets the Stage as its next Guardrails step; one below reaches it at level 5.
- PHPStan PHPUnit's rules report in the tests once they are analysed; their findings are fixed in the same parts.
