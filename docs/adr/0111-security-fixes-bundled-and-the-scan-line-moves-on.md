# The security fixes are bundled, and the secret scan's line moves on

> Amends [ADR-0106](0106-housekeeping-is-an-ideas-ticket-and-a-list-without-state.md): the security fixes are one
> merge request per package manager instead of one per package, and the secret scan reaches from the commit its line
> names to HEAD, the line moving on with each next Housekeeping ticket, instead of covering a window of recent commits.

Two parts of Housekeeping did not hold up.

- **One merge request per security fix.** In field tests several advisories at once became as many merge requests,
  one run each. The patch and minor updates and the ideas behind them waited for every one, and so did the next
  Housekeeping ticket, which only the ideas unit creates.
- **The scan's window.** Each run scanned the last N commits of the default branch, N from the list, at least 500.
  ADR-0106 accepted that commits are missed where more than N land between two calls. Housekeeping is meant to run
  several times a month, but a schedule that dies unnoticed, or a Driver that ended, is exactly the case nobody
  sees. The line on the Housekeeping ticket named the commit the whole-history scan reached, and was never moved on.

## Decision

**The security fixes are one unit per package manager**, like the patch and minor updates: every package the audit
reports, each to the newest version the constraint allows with every advisory fixed. Its mark is
`security <package manager>`; *in review* and *rejected* follow the updates unit, a rejection holding for the
packages and versions the closing comments name. A fix that breaks the tests, or has no fixed version within reach,
leaves the unit for a ticket of its own; the rest goes on. A fix that needs a new major version stays in the unit,
named in the description. A package an update bot's open pull request already fixes stays out. Advisory exceptions
are decided per advisory ID as before, inside the unit; one a human names for removal goes into the unit of its
package manager. A major upgrade stays one merge request per package and major version.

**The secret scan reaches from the line's commit to HEAD** of the default branch, from their merge base where the
commit is no longer an ancestor of HEAD. The line keeps its marker and its sense — the whole history is scanned up to
this commit — and each next Housekeeping ticket gets it moved on to the HEAD this run's scan reached, with the date
of the scan. Where no scanner ran, or the scan broke off, the old line is carried over unchanged. A finding that no
ticket names and the scanner's file of known findings does not hold holds the line back: it moves only to the first
parent of the oldest commit with such a finding, so the next run finds it again; one off the default branch after a
whole-history scan leaves the line unwritten, so the next run scans the whole history again. Better a human told
again than a secret overlooked. The **secret scan
window** goes, from the list, the setup and the glossary; a list that still has the line is not changed, the run
ignores it.

## Considered Options

- **One security merge request for every package manager.** Rejected: each package manager has its own audit, lock
  file and update command, and the updates unit is already cut that way.
- **The security fix that needs a new major version in a merge request of its own.** Rejected: a security fix should
  not wait for a second merge request; where it breaks the tests, it leaves the unit anyway.
- **Move the line on every run.** Rejected: a write to the tracker on every run, a scan-only run included, and two
  runs at once could move it back. Moving it when the next ticket is created costs no write of its own.
- **Move the line on with the window kept.** Rejected: the line would then claim commits the window may have skipped.
  Only a scan that starts at the line's commit can move it on truthfully.
- **Keep the window as a minimum range.** Rejected: it would only keep findings reported in the conversation alone
  coming up for longer, and holding the line back keeps them coming up anyway.
- **Move the line past a finding left without a ticket.** Rejected: where the tracker is public, the suite advises
  against a ticket, so a finding reported in the conversation alone would be forgotten after one run.

## Consequences

- No commit of the default branch is skipped, however long Housekeeping did not run. The runs between two new
  Housekeeping tickets scan the same commits again, a range that grows until the ideas unit is worked; a scanner
  takes seconds for some thousand commits.
- A finding reported in the conversation alone, where the tracker is public, comes up on every run until it has a
  ticket or stands in the scanner's file of known findings. Where the run brings its own scanner, which has no such
  file, only a ticket quiets it; a finding off the default branch keeps every run scanning the whole history.
- Fewer Housekeeping runs go to security fixes, so the ideas unit, and with it the next ticket, comes round sooner.
- A list written by an earlier setup keeps its window line and the security cut "one merge request per package"
  until its humans change them; the run follows the new cut regardless.
- Existing Housekeeping tickets need no change: the commit their line names is where the next scan starts.
