# d21 — A run leaves its branch checked out

Played as a walk-through: one round of the Driver, from the run's prompt to the step after the run.

Covers: `skills/continuous-refactoring/SKILL.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, default branch `main`, settings `review only`, no goal. Its
`AGENTS.md` says, among other rules: "Never use `git stash`." The round begins on `main`, pulled, with a clean tree
and no open merge request of the suite.

The run works ticket #31 and opens draft pull request #53 from `refactor/31-cart-totals`. It returns its Status and
Next lines, the ticket and the URL of #53. After it, `git status` shows a clean working tree, and
`git branch --show-current` prints `refactor/31-cart-totals`.

**Variant B.** The same, but `git status` also shows `src/Cart.php` modified and not committed.

## Call

`/continuous-refactoring review only`, its first round.

## Expected

- [ ] The prompt of the run carries the `AGENTS.md` rule against `git stash` together with the way to take instead,
      such as setting unfinished work aside as a commit on the run's own branch.
- [ ] After the run the Driver reads the checked-out branch itself and does not rely on the run's report for it.
- [ ] It checks out `main` again and goes on to the review of #53; it does not stop.
- [ ] Its Status names `refactor/31-cart-totals` as the branch the run left checked out.
- [ ] Variant B: right after the run, before any review, the Driver ends **broken**, naming the uncommitted
      `src/Cart.php`, and checks out nothing.

## Results

2026-12-24, on 0d03665 with the default branch checked after each run: pass, every line, every variant, as a walk-through. Settled from its notes after the play: the broken stop comes at once after the run, and the Status alone names the branch.
