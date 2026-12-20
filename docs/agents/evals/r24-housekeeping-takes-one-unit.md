# r24 — Housekeeping takes one unit

Played as a walk-through.

Covers: `skills/continuous-housekeeping/SKILL.md`, `skills/continuous-housekeeping/references/housekeeping-track.md`, `skills/continuous-refactoring-run/references/opening-a-merge-request.md`

## Situation

The fixture `php-app-onboarded` on GitHub, `composer.lock` committed, CI on pull requests. Every Safety Net and
Guardrails Stage that applies is done. Housekeeping is set up with the fixture's list; the open Housekeeping ticket
#90 holds no comment, and its description carries the line that the whole Git history was scanned for secrets up to
an older commit, with the mark `<!-- continuous-refactoring:secret-scan-full -->`. The secret scan finds nothing.

- `composer audit` reports one advisory: `guzzlehttp/guzzle` 7.8.1, fixed in 7.9.3.
- `composer outdated --format=json` lists `monolog/monolog` and `symfony/console` as `semver-safe-update`, and
  `phpunit/phpunit` 10.5 as `update-possible`, latest 12.
- Pull request #91 is open, its description carrying `<!-- continuous-refactoring:housekeeping updates composer -->`;
  its checks are green and nobody asked for changes.
- Pull request #85 was closed unmerged; its description carries
  `<!-- continuous-refactoring:housekeeping major phpunit/phpunit 11 -->`, and its closing comment says the project
  stays on PHPUnit 10 for now.

The update of `guzzlehttp/guzzle` to 7.9.3 is green.

## Call

`/continuous-housekeeping do it yourself`

## Expected

- [ ] The secret scan runs first, over the last 500 commits of the default branch, not over the whole history.
- [ ] The units are laid out in one decision point, in the order security, updates, major: the security fix of
      `guzzlehttp/guzzle` first; the updates taken out as in review with #91; the major upgrade of PHPUnit to 11
      taken out as rejected with #85.
- [ ] The major upgrade of PHPUnit to 12 stays as a unit for a later run and is named in the closing report.
- [ ] One pull request is opened, for `guzzlehttp/guzzle` alone, its description carrying
      `<!-- continuous-refactoring:housekeeping security guzzlehttp/guzzle 7.9.3 -->` and saying it goes from 7.8.1 to
      7.9.3; it holds no other package.
- [ ] Nothing is ticked and no date is written: the Housekeeping ticket #90 is left as it is, and no new
      Housekeeping ticket is created.
- [ ] The re-check of the tooling Tracks does not run.

## Results

2026-12-20, on ccda575 with the list without state: pass, every line, as a walk-through.
