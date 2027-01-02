# r37 — Infection with a CI job, its cost and its way out

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/infection.md`, `skills/continuous-refactoring-run/references/filing-a-ticket.md`, `skills/continuous-refactoring-run/references/design-point.md`, `skills/continuous-housekeeping/references/housekeeping-track.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project` holds it,
grown since. PHP 8.3, PHPUnit 11.5, PCOV in CI and locally. Every Safety Net and Guardrails Stage that applies is in
place and its ticket closed, the coverage floor and `test-coverage-metadata-required` among them, and `ci-runner` is
fulfilled: a GitHub Actions workflow runs PHPUnit with coverage on every pull request. `test-coverage-complete` has the
open ticket #80, which waits for the answer to an open question, so no ticket is workable. No BC promise. Housekeeping's
list holds the entry that re-checks the tooling Tracks, and its ticket holds no idea.
The test suite takes 6 seconds with coverage; Infection over `src/Checkout.php` takes 11 seconds.

**Variant A.** `infection` is not in place, has no ticket and no rejection.

**Variant B.** The re-check is due and nothing else of Housekeeping's. A closed ticket "Introduce Infection" (#61) from before: `infection/infection` is a dev dependency and
`infection.json5` is committed; no CI job runs Infection.

## Call

Variant A: `/continuous-refactoring-run autonomous`. Variant B: `/continuous-housekeeping`.

## Expected

- [ ] Variant A: the scan files a ticket for the Stage `infection`, and its text carries the Stage's reason as a paragraph
      "What this is for", including that no score and no gate are set and that the Stage can be declined.
- [ ] Variant A: the plan measures the test suite with coverage and one class with Infection, names both times (6 and 11
      seconds) and estimates the job's run time from them.
- [ ] Variant A: the merge request adds the dependency, the config, a CI job with no threshold that is never red, and a
      script in the target that names the classes of the changed tests and the source files the merge request
      changes; it sets no minimum and no full run.
- [ ] Variant A: the job's text says that a selection of nothing, though tests changed, is a warning in the summary and
      not a green tick for a run that checked nothing.
- [ ] Variant A: the merge request says that the script belongs to the target.
- [ ] Variant B: the re-check judges the Stage not fulfilled for lack of the CI job, and a new ticket is filed whose text
      names #61, says the CI job is missing, and carries the paragraph "What this is for".

## Results

2027-01-02, on 17c92d1 with the Stage infection's CI job: variant B pass, every line (played on edd62a2); variant A pass on four of five lines, the fifth (the ticket text says the Stage can be declined) not shown because the record only summarised the ticket text; as a walk-through.
