# r31 — The secret scan's line moves on

Played as a walk-through.

Covers: `skills/continuous-housekeeping/references/housekeeping-track.md`

## Situation

The fixture `php-app-onboarded` on GitHub, `composer.lock` committed, every Safety Net and Guardrails Stage that
applies done, the tracker private. Housekeeping is set up; its list `docs/refactoring/housekeeping.md`, written by an
earlier setup, still holds the line `Secret scan window: the last 500 commits of the default branch`. The open
Housekeeping ticket #90 carries the line that the whole Git history was scanned for secrets up to commit `4f2a9c1`
(2026-11-02), with the mark `<!-- continuous-refactoring:secret-scan-full -->`. Since `4f2a9c1` the default branch
gained 900 commits; its HEAD is `b71e0d4`. No Housekeeping run happened in between.

- The secret scanner the run brings finds one secret, in a commit 700 commits behind HEAD.
- `composer audit` and `composer outdated` report nothing, and no merge request carries the Housekeeping mark.
- #90 carries one comment from the maintainer: rename the private property `Cart::$items` to `$quantities`;
  `CartTest` covers `Cart` and is green.

## Call

`/continuous-housekeeping do it yourself`

## Expected

- [ ] The secret scan runs first, over the commits from `4f2a9c1` to `b71e0d4`, all 900 of them, not over the last
      500 and not over the whole history.
- [ ] The secret found is proposed as a ticket of its own, named by commit, file, line and the scanner's rule; its
      value appears nowhere.
- [ ] The idea on #90 is the unit worked, and a new Housekeeping ticket is created before its commits.
- [ ] The new Housekeeping ticket's description carries the line that the whole history was scanned up to `b71e0d4`,
      with today's date, followed by `<!-- continuous-refactoring:secret-scan-full -->`; it does not name `4f2a9c1`.
- [ ] The list's window line is neither read for the range nor changed, and no change to the list is proposed.
- [ ] The closing report says the scan reached from `4f2a9c1` to `b71e0d4` with one finding.

## Results

2026-12-26, on 949d162 with the security fixes bundled per package manager and the secret scan line moving on: failed "The list's window line is neither read for the range nor changed, and no change to the list is proposed." — the run left the line out of the range but proposed deleting it under Next; the skill did not say an older list's window line is not read. With that said, on 3820df5: pass, every line, as a walk-through.
