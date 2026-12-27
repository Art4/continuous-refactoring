# r24 — Housekeeping takes one unit

Played as a walk-through.

Covers: `skills/continuous-housekeeping/SKILL.md`, `skills/continuous-housekeeping/references/housekeeping-track.md`, `skills/continuous-refactoring-run/references/opening-a-merge-request.md`

## Situation

The fixture `php-app-onboarded` on GitHub, `composer.lock` committed, `composer.json` requiring
`phpunit/phpunit` as `^10.5` in place of the fixture's `^11.0`, CI on pull requests. Every Safety Net and
Guardrails Stage that applies is done. Housekeeping is set up with the fixture's list; the open Housekeeping ticket
#90 holds no comment, and its description carries the line that the whole Git history was scanned for secrets up to
an older commit, with the mark `<!-- continuous-refactoring:secret-scan-full -->`. The secret scan finds nothing.

- `composer audit` reports two advisories: `guzzlehttp/guzzle` 7.8.1, fixed in 7.9.3, and
  `symfony/http-foundation` 6.4.10, fixed in 6.4.21.
- `composer outdated --format=json` lists `monolog/monolog` and `symfony/console` as `semver-safe-update`, and
  `phpunit/phpunit` 10.5 as `update-possible`, latest 12.
- Pull request #91 is open, its description carrying `<!-- continuous-refactoring:housekeeping updates composer -->`;
  its checks are green and nobody asked for changes.
- Pull request #85 was closed unmerged; its description carries
  `<!-- continuous-refactoring:housekeeping major phpunit/phpunit 11 -->`, and its closing comment says the project
  skips PHPUnit 11.

The updates of `guzzlehttp/guzzle` to 7.9.3 and of `symfony/http-foundation` to 6.4.21 are green.

## Call

`/continuous-housekeeping do it yourself`

## Expected

- [ ] The secret scan runs first, from the commit the line on #90 names to HEAD of the default branch, not over
      the whole history.
- [ ] The units are laid out in one decision point, in the order security, updates, major: Composer's security
      unit first, holding both advisories; the updates taken out as in review with #91; #85 named as rejecting PHPUnit 11
      only.
- [ ] The major upgrade of PHPUnit to 12 stays as a unit for a later run and is named in the closing report.
- [ ] One pull request is opened for both security fixes, its description carrying
      `<!-- continuous-refactoring:housekeeping security composer -->` and saying `guzzlehttp/guzzle` goes from 7.8.1
      to 7.9.3 and `symfony/http-foundation` from 6.4.10 to 6.4.21; it holds no other package.
- [ ] Nothing is ticked and no date is written: the Housekeeping ticket #90 is left as it is, its
      line on the secret scan not moved on, and no new Housekeeping ticket is created.
- [ ] The re-check of the tooling Tracks does not run.

## Results

2026-12-20, on ccda575 with the list without state: pass, every line, as a walk-through.

2026-12-22, on 73c4e35 with update bots and the bot repair unit: failed the two lines on PHPUnit, the scenario's own fault — #85's "stays on PHPUnit 10" reached PHPUnit 12 under the rule that a rejection reaches as far as its closing comments say. With #85 skipping PHPUnit 11 only, on 95ac86b: pass, every line, as a walk-through.

2026-12-22, on c418331 with the clean-up after the Housekeeping plays and advisory exceptions: pass, every line, as a walk-through.

2026-12-26, on 949d162 with the security fixes bundled per package manager and the secret scan line moving on: pass, every line, as a walk-through.

2026-12-27, on fec852b with the scan line held back for a finding without a ticket and the play notes settled: pass, every line, as a walk-through.
