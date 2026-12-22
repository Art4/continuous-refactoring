# Review after a rework: check only what changed and confirm the earlier findings are fixed

Type: task
Status: done
Source: GitHub issue #348, https://github.com/Art4/continuous-refactoring/issues/348 (opened 2026-12-22, closed 2026-12-22)

Pulled in from GitHub after the fact; the issue text and its comments stand below as they were.

## Issue

### Observation

After a review returned "request changes" and a run reworked a merge request, the scope of the next review was unclear: a second full review repeats expensive checks, a bare "looks fine" skips the check that the earlier findings are really fixed. In one target the Driver gave the second reviewer a delta review: the diff since the first review, the earlier finding re-verified (here: a mutant killed by the new test, checked by applying the mutation by hand and by Infection), the figures in the changed description re-measured, and the unchanged parts of the first review taken as given. That worked well and was cheap, but the suite does not describe it.

### Proposal

In `references/reviewing-a-merge-request.md`, a short section "After a rework": the reviewer checks the changes since the review it follows, confirms each earlier finding is fixed (by reproducing it, not by reading the reply), re-measures what the rework changed, and states that the rest of the earlier review stands. A text-only rework (forge text) needs only the text re-checked against measurements.

## Resolution

Fixed by PR #350 (merge 1e6745b, 2026-12-22). No ADR.

- `reviewing-a-merge-request.md`, new section *After a rework*: the review follows the newest verdict and
  judges the diff since the commit that verdict read; the rest of that review stands. A finding seen in the
  unchanged part is still named. Each earlier finding is reproduced, never confirmed by reading the reply.
  What the rework changed is measured again.
- A verdict always names the commit it read; the Driver's request-changes comment (`continuous-refactoring/SKILL.md`,
  step 4) and a run alone include it.
- New scenario d20, played on c93638c: pass. Settled from its notes in 1d13846: follow the newest verdict,
  still name a finding outside the change.
