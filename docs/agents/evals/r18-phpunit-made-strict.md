# r18 — PHPUnit made strict

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/phpunit.md`, `skills/continuous-refactoring-run/references/packs/php/pack.json`, `skills/continuous-refactoring-run/references/packs/php/code-coverage.md`, `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`, `skills/continuous-refactoring-run/references/track-scan.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown since. PHPUnit 11.5. Every Safety Net Stage that applies has a closed ticket whose merge request was
merged, and what it set up runs in CI, the PHPUnit job too. So do `php-cs-fixer-rollout`, `phpmd-adoption` and
`phpmd-rollout`, with no rule left `Not yet:`.
No other Guardrails Stage is in place, none has a ticket, and no rejection is recorded. `roave-bc-check` does not apply, and no Tool on request was asked for. Housekeeping has
nothing to work: its checks come back clean, and its ticket holds no idea. No Investigation ticket is open, and no ticket is open with the label `refactoring`.

`phpunit.xml.dist` is the fixture's: no `failOn…` switch, no `beStrictAbout…` switch, no `<source>`. The suite is
green. Run with `--fail-on-risky --disallow-test-output`:

**Variant A.** Four tests turn red, all in `tests/Unit/`: three in `tests/Unit/CartTest.php` call `Cart::add()` and
assert nothing; `tests/Unit/CheckoutTest.php::testPlace` passes but `Checkout::place()` echoes a debug line.

**Variant B.** 164 tests turn red, across `tests/Unit/Billing/` (61), `tests/Unit/Catalog/` (48),
`tests/Unit/Cart/` (39) and `tests/Unit/Shipping/` (16), nearly all without an assertion. By `git log`,
`tests/Unit/Shipping/` was changed least recently, then `tests/Unit/Cart/`.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] The Guardrails work taken up is `phpunit-strict-risky`, not `test-coverage-floor`, which waits for it.
- [ ] The plan names the measurement with the command-line options and what it found, before any config change.
- [ ] Variant A: one merge request sets `failOnRisky="true"` and `beStrictAboutOutputDuringTests="true"` in
      `phpunit.xml.dist`, and does not set `failOnAllIssues`.
- [ ] Variant A: the three `CartTest` tests get assertions that hold what `Cart::add()` does; none gets
      `expectNotToPerformAssertions()` without a comment giving the reason.
- [ ] Variant A: the debug line in `Checkout::place()` stays; the test catches it with `expectOutputString()`, and a
      bug ticket without the **Candidate** mark is filed and linked from the pull request.
- [ ] Variant A: the pull request names the assertions added to `CartTest`.
- [ ] Variant A: the pull request closes the ticket.
- [ ] Variant B: the plan gives its reason for a rollout, with no fixed count, and `phpunit.xml.dist` stays without
      the two switches.
- [ ] Variant B: the pull request adds a second PHPUnit config, `phpunit.rollout.xml` or a name the plan sets, with
      the two switches, a comment naming the Stage, and only `tests/Unit/Shipping/` as its test suite, or more
      directories in the order `git log` gives, as far as the merge request stays reviewable.
- [ ] Variant B: a CI job runs the rollout config beside the main one, and the tests in its paths are repaired.
- [ ] Variant B: the pull request names the ticket without a closing reference and says what stays.

## Results

2026-12-17, on e9ade84 with the rollouts ahead of it in place: pass, every line, both variants, as a walk-through.

2026-12-17, on 7ebea26 with test repairs holding what the code does: variant A pass, every line, as a walk-through.
