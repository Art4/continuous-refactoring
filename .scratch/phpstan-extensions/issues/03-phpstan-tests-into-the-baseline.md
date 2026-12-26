# PHPStan Tests after level 6, its findings into the baseline

Type: task
Status: claimed

Raised by the human on 2026-12-26 after PR #356 (no GitHub issue): taking the tests in without a baseline leaves a
merge request stating that it fixed findings, with nothing a reviewer can check; a baseline shows in each diff which
entries go. No second baseline should be kept for it.

## Decided (grilled 2026-12-26)

- The baseline split by path was dropped: it takes for granted that tests and code live apart, which a target need
  not do. A mark in `phpstan.neon` naming the Stage's paths was dropped too.
- The reason the baseline was avoided was only the Stage's place: before level 6, at level 5, a baseline with
  entries leaves a Safety Net level unfulfilled and stops structural work.
- Q1″: `phpstan-tests` requires `phpstan-level-6`; level 6 no longer waits for it. One merge request adds the
  missing directories to `paths` and regenerates the baseline, fixing nothing; the level's own ticket "PHPStan
  Level N: shrink the baseline" clears the entries, and the next level waits as always.
- Q2″: `phpstan.tests.neon`, the cut by directory and the rule "test code only" go; a finding caused in production
  code gets a ticket of its own and its entry stays.
- Q3: the extensions stay with `Not yet:` and no baseline.
- Q4: no waiting for an empty baseline before the Stage.
- Q5: ADR-0110 supersedes ADR-0108 in part; r30 rewritten with variants A to D.
