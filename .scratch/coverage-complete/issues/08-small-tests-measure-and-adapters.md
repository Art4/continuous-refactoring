# Test Coverage: Small: the ticket and the parts measure --group small, the Stage is fulfilled with small,adapter,intent-unclear

Type: task
Status: done
Source: GitHub issue #351, https://github.com/Art4/continuous-refactoring/issues/351 (opened 2026-12-22)

## Issue

### Observation

In one target the coverage ticket "Test Coverage: Small: a small test for every class" (Stage `test-coverage-small`) was worked in four parts. The ticket text says the list of parts is "the classes that the run `--group small` does not yet bring to 100 %". The Stage text (`packs/php/code-coverage.md`) says the Stage is fulfilled when the run with `--group small,adapter,intent-unclear` shows 100 %, so a medium test of an adapter with the group `adapter` counts. The ticket measured the stricter number, `--group small` alone, and every part and a helper script followed the ticket. The distance to the Stage's goal was therefore overstated: after four parts, 59.5 % under `--group small`, 58 of 63 files at 0 %, most of them adapters (files, processes, HTTP) for which the Stage has the group `adapter` and an extraction ticket. The group `adapter` was not used by any part.

### Gap

- The Stage text says "its list is the classes under 100 % in that run", where "that run" refers to the fulfilment check two lines up; a ticket author compresses it to `--group small`.
- The sorting part sets sizes only. Nothing in the suite makes a run tag the adapters at the start, so the first parts take every class that a split of a test class can bring to small, and the remaining list is dominated by adapters that need a seam in production code or tests of doubles.
- A part reports the figure for `--group small` only, so a reviewer cannot tell how far the Stage is from fulfilled.

### Proposal

- The ticket template for the coverage ticket names the metric explicitly: "the run `--group small,adapter,intent-unclear`", and says that the figure for `--group small` alone is a secondary number.
- After the sorting, a second early part tags the adapters (the group `adapter` with one sentence each, an extraction ticket where an adapter holds logic), before the one-class parts. The list of parts is read again after it.
- A merge request of a part states both figures, before and after, with the method (what is counted, which groups).

## Decided (grilled 2026-12-25)

- Q1: the list, the fulfilment check and the ticket's text name one run, `--group small,adapter,intent-unclear`;
  `planning-a-baseline-ticket.md` drops "measured over the small tests alone". No second figure for `--group small`.
- Q2: a second part with no class after the sorting, the adapters: it gives the group `adapter` with a reason and the
  comment beside it, files the extraction tickets, is cut by folder where needed; the list is read again after it.
- Q3: a part's merge request gives the Stage's figure before and after, with what it counts, and how many classes
  are left; no figure for `--group small` alone.
- Q4: a ticket whose text names another run gets one comment naming the Stage's run and why; the run follows the
  Stage; the description stays.
- Q5: the adapters part is done once its merge request has merged, or by a comment "Adapters: none found" where the
  plan finds none. With the sorting already merged, it is the next part. An adapter that comes later gets its group
  in its own part.
- Q6: it tags only adapters that have a medium or large test and writes no test; an adapter without one stays on the
  list for its own part.
- Q7: a short ADR amending ADR-0105.
- Q8: r21 covers it: variant C becomes the adapters part (with the ticket's narrower wording and the figures),
  variant B starts after the sorting and the adapters.

## Resolution

PR on branch `coverage-small-measure-and-adapters`, recorded in ADR-0107 (amends ADR-0105).
`packs/php/code-coverage.md`: the ticket and its list name the run `--group small,adapter,intent-unclear`; a part
gives that figure before and after and the classes left; a ticket naming another run gets one comment; a new
*The adapters* part after the sorting. `planning-a-baseline-ticket.md` drops "measured over the small tests alone";
`implement-point.md` names the branch `adapters` and what the part writes. Tracks playbook, FAQ, changelog. Differs
from the issue's proposal in one point: no secondary figure for `--group small` alone. r21 variant C reworked into the
adapters part and B moved after it; played on 0ec3360: pass, B and C.
