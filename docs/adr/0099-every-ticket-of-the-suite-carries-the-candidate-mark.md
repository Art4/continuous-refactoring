# Every ticket of the suite carries the Candidate mark

> Amends [ADR-0074](0074-state-lives-in-the-tracker-found-by-search.md): **Candidate** is required again, and the
> worklist lists the open tickets by it instead of searching each Stage's Name.
> Amended by [ADR-0100](0100-the-suite-raises-test-coverage-to-100-percent.md): a bug the suite finds is filed
> without the mark.

ADR-0074 made **Candidate** an optional hint: a marker the suite requires is a ticket a human forgot to mark, and a
ticket that names its subject is found by searching for it. That held for a Stage's ticket, whose title names its
tool. It failed for every ticket that names none. A run that files a ticket for a check failing outside its branch,
or the next step towards a goal, writes a ticket that matches no Stage; on a tracker that also holds other work and
has no Candidate operation, no later worklist found it again, and the ticket waiting on it waited for good. A field
test showed the second gap: once a target added a Candidate operation, tickets filed without the mark dropped out
of the worklist, and the ones filed without it came from the Driver, outside the filing step.

## Decision

- **Candidate is a required operation**, beside **Search**, **Done** and **Merge requests**. Its bullet says how a
  ticket is marked, how the mark is set, and how the open ones so marked are listed. A label, a custom field, a
  subject prefix or child tickets of one collecting ticket are marks; so is a place that holds the suite's tickets
  alone, such as the local-files folder. The GitHub and GitLab templates name the label `refactoring`.
- **The worklist lists the open tickets by the mark**, plus the Housekeeping tickets and, under a goal, a Search
  with its words. The per-Stage Search and the reading of a short listing go.
- **Every ticket the suite files carries it**, whatever its kind. An open ticket the search before filing finds
  without the mark gets it.
- **A blocker joins the worklist with the ticket it blocks**, marked or not: a safety net for a mark forgotten or
  set before the operation existed.
- **The subject still tells what a ticket is about.** Search by words stays for the search before filing, the
  trace and the Opener, over open and closed tickets alike.
- **The Driver files no ticket** and changes no file of the target; what it would file goes into its status. Only a
  run files, through the filing step, so the mark is set.
- **Migration.** A section without **Candidate** is incomplete, and the onboarding interview completes it: from the
  tracker's template where there is one, else asked. Writing it, the interview creates the mark where the bullet
  says so, and marks the open tickets that match a Stage or a dropped Stage, with the open blockers they name.
  Closed tickets stay unmarked. As with **Search** before, the run ends after the interview.

## Considered Options

- **Keep Candidate optional; on a tracker without it, ask for a mark the first time a ticket without a Stage is
  filed**, as the Investigation Track did. Rejected: the question came at a random point of some run, an autonomous
  run answered it itself anyway, and a target that answered "no mark" kept the gap.
- **A marker of the suite's own in the ticket text**, an HTML comment of the form `continuous-refactoring:<kind>`.
  Deferred: searchable on GitHub and GitLab, untested on trackers that escape HTML; a marker per Stage stays open as
  its own question.
- **Mark the closed tickets too.** Rejected: the trace and the search before filing must keep searching by words,
  since closed tickets a human wrote carry no mark either; marking the suite's own buys nothing and writes into
  closed tickets, which some trackers lock.

## Consequences

- A ticket a human wrote is picked up when it carries the mark or the call names it, as before on a tracker with
  other work; on a tracker that held the suite's tickets alone, an unmarked one is no longer found by its subject.
- Every target onboarded before this asks once more, and its run ends after the interview.
- The Investigation Track's question for a mark goes.
