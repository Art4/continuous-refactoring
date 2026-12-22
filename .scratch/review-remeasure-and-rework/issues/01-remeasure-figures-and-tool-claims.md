# Review of a merge request: re-measure the figures and tool-behaviour claims in the description

Type: task
Status: done
Source: GitHub issue #345, https://github.com/Art4/continuous-refactoring/issues/345 (opened 2026-12-22, closed 2026-12-22)

Pulled in from GitHub after the fact; the issue text and its comments stand below as they were.

## Issue

### Observation

In one target (a PHP project, Driver with `merge`, ten merge requests in a row), four of ten merge requests carried a wrong statement in their description that only the independent review found:

- a count of advisories fixed that was off by one,
- a claim about a tool's exit code ("exits 1 with and without the setting"; measured: 0 without, 1 with),
- a coverage figure given as the value *after* the change that was the value *before*,
- a mutant described as "not tried" that a one-line test killed.

The reviewer found them because the Driver's prompt for the review said explicitly: verify every figure and every claim about tool behaviour by running it, and keep before and after apart. The suite itself does not say so.

### Gap

`references/reviewing-a-merge-request.md` asks that "the description says why the change is safe". It does not ask the reviewer to re-measure the figures and the stated tool behaviour in the description. `references/forge-facing-writing.md` does not ask the author to give a figure with its method and its before/after pair.

### Proposal

- In the review reference: the reviewer re-measures each figure and each statement about how a tool behaves that the description or a comment rests on, and names the ones it could not check.
- In the forge-facing writing reference: a figure comes with what it counts (for example "Clover statements of `src`") and, where the change moves it, the value before and after as two values.

## Resolution

Fixed by PR #350 (merge 1e6745b, 2026-12-22). No ADR.

- `reviewing-a-merge-request.md`: the review runs again every figure and every tool-behaviour claim the
  description rests on, before and after kept apart. One that does not hold requests changes; one left
  unchecked is named.
- `forge-facing-writing.md`: a figure says what it counts, and gives before and after as two values where
  the change moves it.
- Docs: `docs/playbooks/driver.md`. Changelog: `review-remeasures-and-reworks.md`.
- Played on c93638c: d3 and r13 pass.
