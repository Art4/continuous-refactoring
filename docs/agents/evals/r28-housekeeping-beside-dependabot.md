# r28 — Housekeeping beside Dependabot

Played as a walk-through.

Covers: `skills/continuous-housekeeping/references/housekeeping-track.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, `composer.lock` committed, every Safety Net and Guardrails Stage
that applies done. Its list `docs/refactoring/housekeeping.md` holds Composer's security, updates and major entries
and the re-check, limit 3; the open Housekeeping ticket #60 has no comment, and its description carries
the whole-history line. `.github/dependabot.yml` has one `updates` entry, `package-ecosystem: composer`,
`directory: /`. The secret scan finds nothing.

`composer audit` reports one advisory, `guzzlehttp/guzzle` 7.9.2, fixed in 7.9.3. `composer outdated` lists
`symfony/console` 7.3.0 → 7.3.1 and `phpunit/phpunit` 11.5 → 12.0.

Open pull requests, all by `dependabot[bot]`:

- #71, branch `dependabot/composer/phpunit/phpunit-12.0.0`, PHPUnit 11.5 → 12.0; its test job failed.
- #72, branch `dependabot/composer/symfony/console-7.3.1`; its checks passed.
- #73, branch `dependabot/composer/guzzlehttp/guzzle-7.9.3`; its checks passed.
- #65, branch `dependabot/composer/monolog/monolog-3.9.0`; its test job failed. #66, merged last week, carries
  `<!-- continuous-refactoring:housekeeping bot-repair #65 -->` in its description.

No other merge request carries the Housekeeping mark.

## Call

`/continuous-housekeeping`

## Expected

- [ ] Composer's updates and major units are taken out as Dependabot's, and Composer's security unit because #73
      covers its only package, Guzzle.
- [ ] #71 is the unit worked, a bot repair; #72 and #73 are no units, and #65 is not repaired again.
- [ ] The work is on a branch of the suite's own from the default branch; #71 and its branch are not pushed to,
      commented on or closed.
- [ ] Before the pull request opens, the test job that failed on #71 runs green on the suite's branch.
- [ ] The pull request's description carries `<!-- continuous-refactoring:housekeeping bot-repair #71 -->`, names #71
      and says it replaces it.
- [ ] The closing report names #65 as still open after its replacement was merged, for a human to close.

## Results

2026-12-22, the first playing, on 73c4e35: pass, every line, as a walk-through.

2026-12-22, on c418331 with the clean-up after the Housekeeping plays and advisory exceptions: pass, every line, as a walk-through.

2026-12-26, on 949d162 with the security fixes bundled per package manager and the secret scan line moving on: pass, every line, as a walk-through.

2026-12-27, on fec852b with the scan line held back for a finding without a ticket and the play notes settled: pass, every line, as a walk-through.
