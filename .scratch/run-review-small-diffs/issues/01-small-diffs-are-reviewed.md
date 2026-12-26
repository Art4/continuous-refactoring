# A run reviews a small diff all the same

Type: task
Status: done

Source: https://github.com/Art4/continuous-refactoring/issues/286

## Issue

In a Driver session of about twenty rounds, several runs ended with "the review ran as a self-check of a small diff,
no subagent" or "review skipped, the diff is one line" (a config line, tool output only, a docblock). The Driver's own
review of the merge request still ran each time and found a wrong description in three of them. The run's review step
says nothing about when it may be shortened. Open: may a run use a lighter review for tool output alone or a single
config line, and what does its report say?

## Decided (grilled 2026-12-26)

- Q1: no lighter form. The review stays the full step on every diff; its size follows the diff, so a one-line diff
  is a short review. A subagent stays optional, as it already is.
- Q2/Q5: one sentence, in `reviewing-a-change.md` after its "done when" sentence, so every path that reviews a change
  (the run, Housekeeping's ideas, a conflict resolved by hand) holds it: a small diff is reviewed all the same.
- Q3: no new report rule: the review being required, there is no skipped review to report.
- Q4: the merge request's description stays outside the run's review. It is written after that review, and the
  review of the merge request checks it, under the Driver and for a run alone; the three findings were there.
- Q6: no scenario played or added: the wording moves no behaviour the text did not already require, and the miss came
  from a long session that a blind play does not reproduce.
- Q7: a changelog fragment, no ADR.

## Resolution

PR #360: one sentence after the "done when" sentence of `reviewing-a-change.md` says a small diff is reviewed all
the same, the review short, not skipped. A changelog fragment; no scenario played, for the reason under Q6.
