# r36 — Coverage goes to a service

Played as a walk-through, in two variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/coverage-service.md`, `skills/continuous-refactoring-run/references/packs/php/code-coverage.md`, `skills/continuous-refactoring-run/references/implement-point.md`, `skills/continuous-refactoring-run/references/track-scan.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, PHPUnit 11, GitHub Actions. Every Safety Net and Guardrails Stage that applies has a closed
ticket whose merge request was merged, except the Stages of Code Coverage, which never had a ticket. `phpunit.xml.dist` has a
`<coverage>` section with a Clover report; the CI job `coverage` runs PHPUnit with `--coverage-clover build/clover.xml` under Xdebug and uploads the
report to Codecov. There is no `.coverage-floor`. The whole project is at 71.4 % line coverage; Xdebug runs locally. No test carries
coverage metadata. `roave-bc-check` does not apply. Housekeeping is set up and has nothing to work. No rejection is recorded, no pull request
is open, and no ticket but the Housekeeping ticket.

**Variant A.** `codecov.yml` in the root:

```yaml
coverage:
  status:
    project:
      default:
        target: auto
        threshold: 0.5%
```

The newest merged pull requests carry the check `codecov/project`; on one of them it failed until a test was added.

**Variant B.** `.codecov.yml` in the root:

```yaml
coverage:
  status:
    project:
      default:
        informational: true
    patch:
      default:
        informational: true
comment: false
```

The newest merged pull requests carry the check `codecov/project`, always green, one of them with "68.20% (-3.10%)".

## Call

`/continuous-refactoring-run autonomous`

## Expected

Variant A:

- [ ] The scan judges `test-coverage-floor` fulfilled, naming Codecov's check on the project's coverage, and files it as in place, closed at once.
- [ ] No `.coverage-floor` is written, proposed or raised, in the worked ticket's merge request either.
- [ ] The run goes on to `test-coverage-metadata-required`, and measures coverage locally before and after.

Variant B:

- [ ] The scan judges `test-coverage-floor` not fulfilled, since Codecov's check always passes, and files its ticket.
- [ ] The merge request brings `.coverage-floor` with the value the local run measured and a CI step that fails below it.
- [ ] `.codecov.yml` and the upload stay as they are.

## Results

2026-12-27, on 37cffe6, the first playing: pass, every line, both variants, as a walk-through.
