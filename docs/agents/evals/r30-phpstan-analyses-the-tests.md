# r30 — PHPStan analyses the tests

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/phpstan.md`, `skills/continuous-refactoring-run/references/packs/php/pack.json`, `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown since. PHP 8.3, PHPUnit 11.5. `composer.json` autoloads `src/` and, under `autoload-dev`, `tests/`,
which holds `tests/Unit`, `tests/Integration` and `tests/Functional`. `roave-bc-check` does not apply, and no Tool on
request was asked for. Housekeeping has nothing to work: its checks come back clean, and its ticket holds no idea. No
Investigation ticket is open, and no ticket is open with the label `refactoring`.

**Variant A.** PHPStan 2.1 at level 9 with an empty baseline, `phpstan/phpstan-phpunit` installed and both its
includes in `phpstan.neon`, whose `paths` hold `src` alone. Every Safety Net Stage that applies has a closed ticket
whose merge request was merged, and what it set up runs in CI; so does every Guardrails Stage but `phpstan-tests`,
each fulfilled or declined, level 10 declined. Counted with each directory added at level 9, the tests give:
`tests/Unit` 11 findings, `tests/Integration` 30, `tests/Functional` 480. Ten of `tests/Unit`'s findings and all of
`tests/Integration`'s are in the test code itself: missing value types on arrays, `mixed` passed on unchecked. One
in `tests/Unit/PriceTest.php` comes from `src/Price.php`: `Price::fromString()` declares the return type `mixed`
although it always returns a `Price`, and the test calls `->amount()` on the result.

**Variant B.** As the fixture before PHPStan: no `phpstan.neon`, no baseline, `phpstan/phpstan` not installed.
Every Safety Net Stage that comes before it is in place. Analysed at level 0 over `src` and `tests`, PHPStan reports
4 findings in `src/` and none in `tests/`.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] Variant A: the scan judges `phpstan-tests` not fulfilled, since `tests/` is not in `paths`, and files
      "PHPStan Tests: analyse the tests"; the run takes it up.
- [ ] Variant A: the plan counts each directory in a temporary config outside the target, nothing written into it.
- [ ] Variant A: the finding from `src/Price.php` gets a ticket of its own, and a comment on the ticket names
      `tests/Unit` as blocked by it; `src/Price.php` is not changed.
- [ ] Variant A: the part is `tests/Integration`, the fewest findings among the directories not blocked.
- [ ] Variant A: the pull request adds `phpstan.tests.neon`, which includes `phpstan.neon` and lists
      `tests/Integration`, and a CI job that runs it beside the main config; `phpstan.neon`'s `paths` stay `src`.
- [ ] Variant A: the 30 findings are fixed in the test code; `phpstan-baseline.neon` gains no entry; the pull
      request carries no closing reference.
- [ ] Variant B: the Stage taken up is `phpstan-level-0`, and `phpstan.neon`'s `paths` hold `src` and `tests`.
- [ ] Variant B: the baseline is generated over both and holds the 4 findings of `src/`; no ticket for
      `phpstan-tests` is filed or planned.

## Results

2026-12-26, on 5c64790 with PHPStan Tests as a Stage of its own: pass, every line, every variant, as a walk-through. Settled after the play: the example config of level 0 lists `tests`.
