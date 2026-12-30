# A named unit runs its own checks

Type: task
Status: in-progress

Source: a real Housekeeping run on a PHP target, 2026-12-30 (no GitHub issue)

## Issue

The call named the npm packages. The run still ran every check of the list, as step 3 says, among them a mutation test of 15 minutes that could not change the choice. The name also fitted three entries (security, updates, majors), and the text did not say which comes first.

## Decided

- A call that names an entry, a package or a unit runs only the checks that unit needs. The forge and the Housekeeping ticket are still read, for the limit and what is in review.
- Several units fit → the first in the order of the Track.
- None has work → the run ends with nothing to work and takes no other unit: the caller asked for this one.
- The closing report says that the other entries were not checked.
