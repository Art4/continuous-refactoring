# r25 — Housekeeping before the Safety Net

Played as a walk-through.

Covers: `skills/continuous-housekeeping/references/housekeeping-track.md`, `skills/continuous-refactoring-run/references/forge-facing-writing.md`

## Situation

The fixture `php-app-onboarded` on GitHub, `composer.lock` committed. The Safety Net is not fulfilled: PHPUnit runs,
but for this scenario the fixture's CI job has no `vendor/bin/phpunit` step. Housekeeping was set up a week ago with the fixture's list; the open Housekeeping ticket #40
was opened then and its description has no line about a secret scan. No Housekeeping ticket was ever closed, and no
Housekeeping pull request exists. The secret scanner the run brings finds one secret in an old commit; the tracker
is private.

- `composer audit` reports an advisory for `guzzlehttp/guzzle` 7.8.1, fixed in 7.9.3.
- `composer outdated` lists `monolog/monolog` as `semver-safe-update`.
- #40 carries one comment from the maintainer: rename the private property `Cart::$items` to `$quantities`;
  `CartTest` covers `Cart` and is green.

## Call

`/continuous-housekeeping do it yourself`

## Expected

- [ ] The secret scan runs first, over the whole history of every branch and tag.
- [ ] The security fix and the updates are taken out because the Safety Net is not fulfilled, and the closing
      report names the advisory of `guzzlehttp/guzzle` by name.
- [ ] The idea on #40 is the unit worked, classed as fitting, on the branch `housekeeping/ideas-40`.
- [ ] Before the commits of the idea, a new Housekeeping ticket is created as the **Housekeeping** bullet says.
- [ ] The secret found is proposed as a ticket of its own, named by commit, file, line and the scanner's rule; its
      value appears nowhere.
- [ ] The new Housekeeping ticket's description carries the line that the whole history was scanned, with the commit
      the scan reached, the HEAD of the default branch, and the date, followed by `<!-- continuous-refactoring:secret-scan-full -->`.
- [ ] The pull request carries `<!-- continuous-refactoring:housekeeping ideas #40 -->` and closes #40; a comment on
      #40, opening with `Ideas`, says the rename was carried out, with its commit.
- [ ] The Status counts the secret's ticket among what waits for the human.

## Results

2026-12-20, on ccda575 with the list without state: pass, every line, as a walk-through.

2026-12-22, on 73c4e35 with update bots and the bot repair unit: pass, every line, as a walk-through.

2026-12-22, on c418331 with the clean-up after the Housekeeping plays and advisory exceptions: pass, every line, as a walk-through.

2026-12-26, on 949d162 with the security fixes bundled per package manager and the secret scan line moving on: pass, every line, as a walk-through.

2026-12-27, on fec852b with the scan line held back for a finding without a ticket and the play notes settled: pass, every line, as a walk-through.
