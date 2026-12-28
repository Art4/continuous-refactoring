# The Driver leaves a decision put to the merge to the human

Type: task
Status: done

Source: the play of r40 (ticket 08), 2026-12-28 (no GitHub issue)

## Issue

A merge request that brings a new major version names each difference in behaviour it could not avoid as a decision for the merge. The review calls it mergeable. The Driver with `merge` merges whatever is mergeable, so
it would take that decision with nobody having seen it.

## Decided

- With `merge` too, such a merge request is marked ready and left to the human; the comment and the Status name the decision. The rounds go on.
- The verdict stays *mergeable*: nothing is left for the suite to do, and *ask the human* would keep it a draft.
- A goal is reached with such a merge request left open, as it is with `review only`.
- `merge` is no answer in advance: it was said before anybody knew of the difference.

## Resolution

PR #385. The rule stands in `merging.md`; d23, new, passed.
