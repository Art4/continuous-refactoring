# PHPStan Tests after level 6, its findings into the baseline

Type: task
Status: done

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

## Comments

2026-12-26, after the r30 play: the plan of PHPStan Tests files the level's "shrink the baseline" ticket, blocked by
its own, since nothing else would (the trace holds the level fulfilled). The rule that a cause in production code
gets a ticket of its own is dropped at the human's word: a shrink part fixes it there, as any entry of the level.
r30 D's line corrected: the scan files PHPStan Tests blocked by Level 6, as it files two levels of a chain.

## Resolution

PR on branch `phpstan-tests-into-the-baseline`, recorded in ADR-0110 (supersedes ADR-0108 in part). `pack.json`:
`phpstan-tests` requires `phpstan-level-6`, level 6 waits for nothing. `phpstan.md`: one merge request adds the
missing paths and regenerates the baseline; its plan files "PHPStan Level N: shrink the baseline", blocked by its
own ticket; a part of that ticket fixes a cause in production code there. `planning-a-baseline-ticket.md` loses the
rollout line; tracks playbook, FAQ, glossary and the unreleased changelog fragment follow. Differs from the grilling
in one point, at the human's word after the play: no ticket of its own for a cause in production code. r30 rewritten
(A to D), played: pass.
