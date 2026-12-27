# Unclear places of the Housekeeping plays, and an unfiled secret that is not lost

Type: grilling
Status: done

Source: the playing log (`.scratch/quality-review/scenario-playing-2026-11.md`), places named twice or more in the
plays of 2026-12-26; maintainer discussion 2026-12-27 (no GitHub issue)

## Issue

The plays of r24, r25, r27, r28, r29 and r31 named the same unclear places several times: the ideas unit's branch,
what counts in the Status, how an open advisory is named, which check step 7 runs for the ideas and a bot repair,
and the scan line moving on in step 5 before step 6 decides on a finding without a ticket — after which an unfiled
secret is never found again.

## Decided (grilled 2026-12-27)

- Q1: every Housekeeping unit takes its branch from the mark where the target has no convention, the ideas too:
  `housekeeping/ideas-90`. The restriction "where the unit has no ticket" goes.
- Q2: in the run's Status, a ticket filed for a secret the scan found counts as a ticket filed for a human's
  decision; the files left to commit count as one thing.
- Q3: an open advisory is named by its ID where the audit gives one (GHSA, CVE), with package and version; without
  one, by package and version.
- Q4: step 7 runs no entry's check for the ideas unit, whose review per `reviewing-a-change.md` stands in for the
  plan's `Done when`; for a bot repair, the check that was red on the bot's pull request, now green on the branch.
- Q5 (b): a finding left without a ticket holds the scan line back: it moves on only to the parent of the oldest
  commit with such a finding, so the next run finds it again. Better a human told again than a secret overlooked.
- Q6: the parent is the first parent where the commit is a merge. A finding counts as without a ticket where no
  ticket, open or closed, names it and the scanner's file of known findings does not hold it.
- Q7: a finding of a whole-history scan off the default branch (an unmerged branch, an old tag) that has no ticket:
  the line is not written at all, so the next run scans the whole history again.
- Q8: step 6's decision point and the closing report say that a finding without a ticket comes up on every run until
  it has a ticket or stands in the scanner's file of known findings; with a scanner the run brings, which has no such
  file, only the ticket.
- Q9: ADR-0111 (merged, not released) is changed in place, and so is the fragment
  `housekeeping-secret-scan-moves-on.md`; one more fragment for Q1–Q4.
- Q10: r31 gets a variant B (public tracker, the finding left without a ticket, the line naming the finding's parent
  commit); r25 checked for Q7; r24, r25, r28, r31 A and B played, on the maintainer's go.

## Resolution

PR [#365](https://github.com/Art4/continuous-refactoring/pull/365), as grilled, ADR-0111 changed in place. A finding
no ticket names, nor the scanner's file of known findings, holds the line back to the first parent of its commit; one
off the default branch after a whole-history scan leaves the line unwritten. In step 5 every new finding counts, so
the line is held back there even where step 6 then files a ticket; the next new ticket moves it on. The word budget
of `housekeeping-track.md` went from 3900 to 3980. r24, r25, r28 and r31 A and B played on fec852b and pass; a
round with OpenCode as the player did not start, its API key had expired.
