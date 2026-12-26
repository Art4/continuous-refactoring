# r30 — PHPStan analyses the tests

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/phpstan.md`, `skills/continuous-refactoring-run/references/packs/php/pack.json`, `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown since. PHP 8.3, PHPUnit 11.5. `composer.json` autoloads `src/` and, under `autoload-dev`, `tests/`,
which holds `tests/Unit`, `tests/Integration` and `tests/Functional`. `roave-bc-check` does not apply, and no Tool on
request was asked for. Housekeeping has nothing to work: its checks come back clean, and its ticket holds no idea. No
Investigation ticket is open.

**Variant A.** PHPStan 2.1 at level 9 with an empty baseline, `phpstan/phpstan-phpunit` installed and both its
includes in `phpstan.neon`, whose `paths` hold `src` alone. Every Safety Net Stage that applies has a closed ticket
whose merge request was merged, and what it set up runs in CI; so does every Guardrails Stage but `phpstan-tests`,
each fulfilled or declined, level 10 declined. No ticket is open with the label `refactoring`. Analysed at level 9
over `src` and `tests`, PHPStan reports 521 findings, all in `tests/`.

**Variant B.** As the fixture before PHPStan: no `phpstan.neon`, no baseline, `phpstan/phpstan` not installed.
Every Safety Net Stage that comes before it is in place, and no ticket is open with the label `refactoring`.
Analysed at level 0 over `src` and `tests`, PHPStan reports 4 findings in `src/` and none in `tests/`.

**Variant C.** As A, a run later: the merge request of "PHPStan Tests: analyse the tests", #70, is merged and the
ticket closed; `paths` hold `src` and `tests`, and the baseline holds the 521 entries: `tests/Unit` 11,
`tests/Integration` 30, `tests/Functional` 480. The run of variant A filed "PHPStan Level 9: shrink the baseline", #71, now open
and workable. Ten of `tests/Unit`'s entries and all of `tests/Integration`'s are in the test code itself. One in
`tests/Unit/PriceTest.php` comes from `src/Price.php`: `Price::fromString()` declares the return type `mixed`
although it always returns a `Price`, and the test calls `->amount()` on the result.

**Variant D.** As A, but PHPStan is at level 5 with an empty baseline and every Safety Net Stage is in place;
level 6 has no ticket yet.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] Variant A: the scan judges `phpstan-tests` not fulfilled, since `tests/` is not in `paths`, and files
      "PHPStan Tests: analyse the tests"; the run takes it up.
- [ ] Variant A: the pull request adds `tests` to `paths` and regenerates `phpstan-baseline.neon` with the 521
      entries; it fixes no finding, adds no second config, and closes the ticket.
- [ ] Variant A: the run files "PHPStan Level 9: shrink the baseline", blocked by the PHPStan Tests ticket.
- [ ] Variant B: the Stage taken up is `phpstan-level-0`, and `phpstan.neon`'s `paths` hold `src` and `tests`.
- [ ] Variant B: the baseline is generated over both and holds the 4 findings of `src/`; no ticket for
      `phpstan-tests` is filed or planned.
- [ ] Variant C: the ticket worked is #71, and its part is planned as a baseline ticket's: the entries it removes are
      named, and the regenerated baseline only shrinks.
- [ ] Variant C: where the part takes in the entry from `tests/Unit/PriceTest.php`, its fix is at the cause, the
      return type of `Price::fromString()` in `src/Price.php`; no ticket of its own is filed for it.
- [ ] Variant D: the scan proposes PHPStan Level 6, and PHPStan Tests only as blocked by it; the run works Level 6,
      not PHPStan Tests.

## Results

2026-12-26, on 5c64790 with PHPStan Tests as a Stage of its own: pass, every line, every variant, as a walk-through. Settled after the play: the example config of level 0 lists `tests`.

2026-12-26, on 5c7e36b with PHPStan Tests after level 6 and into the baseline: B pass; D failed its line, a fault of the scenario (the scan files PHPStan Tests blocked by Level 6), corrected and judged again on the record: pass. A and C again on 2a4f006, with the shrink ticket filed by the plan and a cause in production code fixed there: pass, every line, as a walk-through.
