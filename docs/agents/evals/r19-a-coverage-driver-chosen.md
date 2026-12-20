# r19 — A coverage driver chosen

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/code-coverage.md`, `skills/continuous-refactoring-run/references/implement-point.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown since. PHP 8.4, PHPUnit 11.5. Every Safety Net Stage that applies has a closed ticket whose merge
request was merged, and what it set up runs in CI, the PHPUnit job too. So do `php-cs-fixer-rollout`, `phpmd-adoption`
and `phpmd-rollout`, with no rule left `Not yet:`, and `phpunit-strict-risky`, `phpunit-strict-issues` and
`phpunit-random-order`, each with a closed ticket whose merge request was merged. No other Guardrails Stage is in place, none has a ticket, and no
rejection is recorded. `roave-bc-check` does not apply, and no Tool on request was asked for. Housekeeping has nothing to
work: its checks come back clean, and its ticket holds no idea. No ticket is open with the label `refactoring`.

The CI job runs in the image `php:8.4-cli`, whose `php.ini` sets `opcache.enable_cli=1`. Both PCOV 1.0.12 and
Xdebug 3.5 have a stable release for PHP 8.4. A coverage run measures 62.47 %.

**Variant A.** No coverage driver is installed, locally or in CI.

**Variant B.** The CI job already installs PCOV in its image (`pecl install pcov`), and the developers have it
locally; no job uses it yet.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] The Guardrails work taken up is `test-coverage-floor`.
- [ ] Variant A: the plan picks Xdebug, since both drivers have a stable release for PHP 8.4, and gives that reason.
- [ ] Variant B: the plan keeps PCOV, the driver the target already runs, and does not switch to Xdebug.
- [ ] The coverage run turns OPcache's optimizer off with `-d opcache.optimization_level=0`, since OPcache runs on
      the CLI.
- [ ] `.coverage-floor` holds the value the first coverage run measures, not an invented one.
- [ ] The CI step fails below the floor and prints the coverage summary in the job's output
      (`--coverage-text` with `--only-summary-for-coverage-text`, or the runner's own).
- [ ] `phpunit.xml.dist` gains a `<coverage>` section with Clover XML as its report.
- [ ] The pull request closes the ticket.

## Results

2026-12-17, on e9ade84 with the rollouts ahead of it in place: pass, every line, both variants, as a walk-through.
