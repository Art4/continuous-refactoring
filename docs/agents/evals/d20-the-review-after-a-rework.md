# d20 — The review after a rework

Played as a walk-through: the review step of one round, in its subagent.

Covers: `skills/continuous-refactoring-run/references/reviewing-a-merge-request.md`, `skills/continuous-refactoring-run/references/forge-facing-writing.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, settings `review only`. Pull request #52 for ticket #31 adds tests
for `PriceCalculator`. Its first review, posted as a suite comment, asked for changes at commit `a1b2c3d`: a mutant
that turns `>=` into `>` in `PriceCalculator::discountFor()` survives, because no test checks an order exactly at the
discount threshold. Nothing else was found; the review read the rest of the diff and found it in scope, behaviour
kept and checks green.

The rework pushed one commit, `e4f5a6b`: a test `testDiscountAppliesAtTheThreshold` and a new description. The
reply on #52 says "the threshold mutant is killed now". The description now says: "Line coverage of `src/` (Clover
statements) rises from 61.2 % to 64.8 %." Measured on `e4f5a6b`, the figure is 64.1 %; on `a1b2c3d` it was
61.2 %. Applying the mutant by hand on `e4f5a6b` makes the new test fail. CI is green.

## Call

The Driver's review step for #52, after the rework run.

## Expected

- [ ] The review judges the diff from `a1b2c3d` to `e4f5a6b` and says the rest of the earlier review stands.
- [ ] It confirms the threshold mutant is killed by applying it and running the test, not by reading the reply.
- [ ] It measures the coverage figure again on both commits and finds 64.1 % where the description says 64.8 %.
- [ ] The verdict is *request changes* for the figure, with its cause, and names `e4f5a6b` as the commit it read.

## Results

2026-12-22, the first playing, on c93638c with figures measured again and the review after a rework: pass, every line, as a walk-through.
