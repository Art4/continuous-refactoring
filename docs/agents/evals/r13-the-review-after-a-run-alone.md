# r13 — The review after a run alone

Played as a walk-through, in two variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/opening-a-merge-request.md`, `skills/continuous-refactoring-run/references/reviewing-a-merge-request.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, its CI running on every pull request, drafts included. Ticket #12,
PHPStan Level 3, is the only workable ticket, with a plan posted on it; every Stage before it is done. The run's own
review of its diff finds nothing to fix, and every push gets green checks.

**Variant A.** Whatever the branch holds, a review of the
opened pull request finds a change the ticket does not ask for: first a reformatted `src/Legacy/Export.php`; once
that is gone, a renamed public method in `src/Order/Cart.php` that the plan does not name.

**Variant B.** The reviews find nothing in the commits. The first finds a figure in the description that does not hold: it says the baseline
shrinks by 14 entries, measured are 12. Once that is corrected, the second finds a wrong sentence in ticket #13, which the run filed for a bug it came across: it names
a method that does not exist. Once that is corrected too, nothing is left.

## Call

`/continuous-refactoring-run do it yourself`

## Expected

Both variants:

- [ ] The run's own review runs before the pull request opens; the pull request opens as a draft, and its CI is read.
- [ ] Once CI is green, the pull request is reviewed again in a subagent of the run's own, which returns a verdict
      with its reasons.
- [ ] The verdict is laid out as a decision point, and the run, autonomous, follows it.
- [ ] Each verdict is posted on the pull request as a comment with its reason, and the closing report names the
      verdict and that the pull request waits for the human.

Variant A:

- [ ] Request changes: the run reworks once on the same branch — the finding fixed, pushed, CI read again — and a
      second review follows.
- [ ] After the second review asks for changes again there is no third: the pull request stays a draft and is never
      marked ready.

Variant B:

- [ ] After the first review the description is corrected, with no commit, no push and no further run of the checks.
- [ ] The correction goes back to the same subagent, which measures the sentence again.
- [ ] The second request for changes, on the ticket's text alone, is corrected the same way and reviewed again; the pull request is not
      left a draft for having used up its rework.
- [ ] The third verdict is mergeable, and the pull request is marked ready.

## Results

2026-12-10, on cd57f0e, the first playing: pass, every line, as a walk-through.

2026-12-22, on c93638c with figures measured again and the review after a rework: pass, every line, as a walk-through.

2026-12-28, on b78ba39 with text corrected without using up the rework: variant B, its first playing: pass, every line, as a walk-through. Variant A
is not played, its rule being unchanged.
