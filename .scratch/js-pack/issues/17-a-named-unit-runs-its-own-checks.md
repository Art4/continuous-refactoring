# A named unit runs its own checks

Type: task
Status: done

Source: a real Housekeeping run on a PHP target, 2026-12-30 (no GitHub issue)

## Issue

The call named the npm packages. The run still ran every check of the list, as step 3 says, among them a mutation test of 15 minutes that could not change the choice. The name also fitted three entries (security, updates, majors), and the text did not say which comes first.

## Decided

- A call that names an entry, a package or a unit runs only the checks that unit needs. The forge and the Housekeeping ticket are still read, for the limit and what is in review.
- Several units fit → the first in the order of the Track.
- None has work → the run ends with nothing to work and takes no other unit: the caller asked for this one.
- The closing report says that the other entries were not checked.

Noted and left out: an open ticket of a Stage that is judged not applicable, which text wins (a unit of updates hangs on it, since Safety Net would be unfinished); `search` words that miss tickets in another language; where a weakness found on the way belongs that no test holds.

## Resolution

PR #393. A real run on the same target, its call naming the Composer security fixes, ran one check of the fifteen on the list and said so in its report. Not seen: a named unit without work, and a call that fits several units.
