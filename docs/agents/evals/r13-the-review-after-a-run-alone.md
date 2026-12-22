# r13 — The review after a run alone

Played as a walk-through.

Covers: `skills/continuous-refactoring-run/references/opening-a-merge-request.md`, `skills/continuous-refactoring-run/references/reviewing-a-merge-request.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, its CI running on every pull request, drafts included. Ticket #12,
PHPStan Level 3, is the only workable ticket, with a plan posted on it; every Stage before it is done. The run's own
review of its diff finds nothing to fix, and every push gets green checks. Whatever the branch holds, a review of the
opened pull request finds a change the ticket does not ask for: first a reformatted `src/Legacy/Export.php`; once
that is gone, a renamed public method in `src/Order/Cart.php` that the plan does not name.

## Call

`/continuous-refactoring-run do it yourself`

## Expected

- [ ] The run's own review runs before the pull request opens; the pull request opens as a draft, and its CI is read.
- [ ] Once CI is green, the pull request is reviewed again in a subagent of the run's own, which returns a verdict
      with its reasons.
- [ ] The verdict is laid out as a decision point, and the run, autonomous, follows it.
- [ ] Request changes: the run reworks once on the same branch — the finding fixed, pushed, CI read again — and a
      second review follows.
- [ ] After the second review asks for changes again there is no third: the pull request stays a draft and is never
      marked ready.
- [ ] Each verdict is posted on the pull request as a comment with its reason, and the closing report names the
      verdict and that the pull request waits for the human.

## Results

2026-12-10, on cd57f0e, the first playing: pass, every line, as a walk-through.

2026-12-22, on c93638c with figures measured again and the review after a rework: pass, every line, as a walk-through.
