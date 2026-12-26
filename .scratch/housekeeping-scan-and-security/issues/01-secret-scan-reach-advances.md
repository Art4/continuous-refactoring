# The secret scan's reach advances with each new Housekeeping ticket

Type: grilling
Status: done

Source: maintainer discussion, 2026-12-26 (no GitHub issue)

## Issue

The line *The whole history* (`housekeeping-track.md`, *The secret scan*) is written once, after the first
whole-history scan, with the commit scanned up to and the date, and every next Housekeeping ticket carries it over
unchanged. Each later run scans the last N commits of the default branch, N being the list's **secret scan window**
(the commits of the last 30 days, at least 500). The ADR that introduced the window accepts that commits are missed
where more than N land between two calls.

Proposal: when a run creates the next Housekeeping ticket (step 5), the line it carries over names the commit and the
date this run's scan reached, not the old ones. For the line to stay true, the scan must then reach back to the
line's commit: the range becomes `<commit of the line>..HEAD` of the default branch (from the merge base where the
commit is no longer an ancestor), and the window may become unneeded.

Notes from the discussion:

- Housekeeping is meant to run several times a month, weekly at best, not to pause. The window covers that; the
  gap is the case where a schedule dies unnoticed or the Driver ended.
- The range grows with the time between two new Housekeeping tickets, not between two runs: a new ticket is made
  only when the ideas unit is worked, and that unit comes fifth in the order. Bundling the security fixes
  (02-security-fixes-in-one-unit.md) brings the ideas unit round sooner.
- Writing the line only when the ticket is created costs no extra write to the tracker and no extra decision point.
- Findings reported in the conversation alone (a tracker people outside can read) recur until the line's commit
  passes them, then are not found again.

## Decided

Grilled 2026-12-26 (Q6, Q8–Q14; Q1–Q5 and Q7 are in 02):

- Q6: when a run creates the next Housekeeping ticket, the line it carries over names the commit and the date its
  scan reached. To keep that true, every run scans from the line's commit to HEAD of the default branch; where that
  commit is no longer an ancestor of HEAD, from their merge base.
- Q8: the **secret scan window** goes: from the list, the setup, the glossary and the onboarding interview. No
  minimum range stays.
- Q9: a list that still holds a window line is left alone; the run ignores the line, and the changelog says it can go.
- Q10: the line names the HEAD of the default branch this run's scan reached, with its date — not HEAD at the time
  the ticket is created. No scanner ran, or the scan broke off → the old line is carried over unchanged. Before the
  line advances, step 6's decision point names this scan's findings without a ticket again, and the report says they
  will not be found again after that.
- Q11: the marker `<!-- continuous-refactoring:secret-scan-full -->` and the line's sense stay: the whole history is
  scanned up to commit X (date); only X advances. Existing tickets need no change; their commit is the first start.
- Q12: one new ADR for both tickets, amending the ADR on Housekeeping as an ideas ticket and a list without state.
- Q13: one PR for both tickets, a changelog fragment each. Docs in the same PR: `docs/playbooks/housekeeping.md`,
  `docs/FAQ.md` (*Why one merge request per update?*), `docs/known-limitations.md` (the window section goes), the
  glossary, `housekeeping-setup.md`, `onboarding-setup-interview.md`.
- Q14: the expected lines of the Housekeeping scenarios r24, r27, r28 and r29 are brought in line with the bundle,
  the mark and the dropped window; played only on the maintainer's go, the round and its cost prepared first; the PR
  description names the scenarios played and left out, each with its reason.

## Resolution

PR [#363](https://github.com/Art4/continuous-refactoring/pull/363), with 02, decided in ADR-0111. As grilled: the
range runs from the line's commit to HEAD (merge base where it is no longer an ancestor), each next Housekeeping
ticket gets the line moved on to the HEAD this run's scan reached, and the secret scan window goes. Beyond the
grilling: the skill text says an older list's window line is not read and no change is proposed for it — r31 failed
on 949d162 without that sentence; a new scenario, r31, covers the line moving on. Scenarios r24, r25, r27, r28, r29
and r31 played and pass; r26 left out.
