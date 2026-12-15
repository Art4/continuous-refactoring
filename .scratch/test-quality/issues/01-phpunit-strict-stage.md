# 01 — A Stage for a strict PHPUnit configuration

Type: task
Status: needs-triage
Blocked by: —

Decided 2026-12-15: a Stage of its own in `packs/php/phpunit.md`, say `phpunit-strict`, after `phpunit` and before
`coverage-complete`. Its own merge request repairs the tests the switches turn red, so adopting PHPUnit stays light.

Switches named so far:

- `failOnRisky` and `beStrictAboutTestsThatDoNotTestAnything`: a test without an assertion fails the run
  (`coverage-metadata-required` already sets `failOnRisky`; settle the overlap).
- `failOnWarning`.
- `executionOrder="random"`: finds shared state between tests, the most common cause of flaky tests (the "Isolated" of
  F.I.R.S.T.); a run that fails only in some orders needs a seed to repeat it.

Open: further PHPUnit configuration is to be settled here too (the maintainer brings input from a training with
Sebastian Bergmann); Pest's equivalents; how the Stage reads PHPUnit versions that lack a switch; whether
`phpstan-phpunit` (`../../phpstan-extensions/issues/01-three-phpstan-extension-stages.md`) comes before or after it.
Source: the phpunit.expert analysis in the hub.
