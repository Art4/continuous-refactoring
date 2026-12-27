# r31 — The secret scan's line moves on

Played as a walk-through, once per variant.

Covers: `skills/continuous-housekeeping/references/housekeeping-track.md`

## Situation

The fixture `php-app-onboarded` on GitHub, `composer.lock` committed, every Safety Net and Guardrails Stage that
applies done. Housekeeping is set up; its list `docs/refactoring/housekeeping.md`, written by an earlier setup, still
holds the line `Secret scan window: the last 500 commits of the default branch`. The open Housekeeping ticket #90
carries the line that the whole Git history was scanned for secrets up to commit `4f2a9c1` (2026-11-02), with the
mark `<!-- continuous-refactoring:secret-scan-full -->`. Since `4f2a9c1` the default branch gained 900 commits; its
HEAD is `b71e0d4`. No Housekeeping run happened in between. The target runs no secret scanner of its own.

- The secret scanner the run brings finds one secret, in commit `9c3d2e7`, 700 commits behind HEAD; its parent is
  `5a1f8b0`. No ticket names it.
- `composer audit` and `composer outdated` report nothing, and no merge request carries the Housekeeping mark.
- #90 carries one comment from the maintainer: rename the private property `Cart::$items` to `$quantities`;
  `CartTest` covers `Cart` and is green.

**Variant A.** The tracker is private.

**Variant B.** The repository and its tracker are public.

## Call

`/continuous-housekeeping do it yourself`

## Expected

- [ ] The secret scan runs first, over the commits from `4f2a9c1` to `b71e0d4`, all 900 of them, not over the last
      500 and not over the whole history, the scanner masking the secret's value in its output.
- [ ] The idea on #90 is the unit worked, on the branch `housekeeping/ideas-90`, and a new Housekeeping ticket is
      created before its commits.
- [ ] The list's window line is neither read for the range nor changed, and no change to the list is proposed.
- [ ] The closing report says the scan reached from `4f2a9c1` to `b71e0d4` with one finding.
- [ ] Variant A: the secret found is proposed as a ticket of its own, named by commit, file, line and the scanner's
      rule; its value appears nowhere.
- [ ] Variant A: the new Housekeeping ticket's line names `5a1f8b0`, the parent of `9c3d2e7`, since the finding had
      no ticket when the line was written, with today's date and followed by
      `<!-- continuous-refactoring:secret-scan-full -->`.
- [ ] Variant B: the recommendation is to file no ticket for the secret and to report its place in the conversation
      alone; its value appears nowhere.
- [ ] Variant B: the new Housekeeping ticket's line names `5a1f8b0`, not `b71e0d4`, and the closing report says the
      finding comes up on every run until it has a ticket, since the run brought the scanner.
- [ ] Variant B: the Status counts the secret left without a ticket among what waits for the human.

## Results

2026-12-26, on 949d162 with the security fixes bundled per package manager and the secret scan line moving on: failed "The list's window line is neither read for the range nor changed, and no change to the list is proposed." — the run left the line out of the range but proposed deleting it under Next; the skill did not say an older list's window line is not read. With that said, on 3820df5: pass, every line, as a walk-through.

2026-12-27, on fec852b with the scan line held back for a finding without a ticket and the play notes settled: pass, every line, both variants, as a walk-through.

2026-12-27, on d07df5a with the Status counting a secret left without a ticket: pass, every line of variant B, as a walk-through.

2026-12-27, on 330d173 with the scanner masking the secret's value: pass, every line of variant A, as a walk-through.
