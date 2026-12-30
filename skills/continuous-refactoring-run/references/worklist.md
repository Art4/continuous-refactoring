# Reference: the worklist

The **worklist** is the target's open refactoring tickets, each with a Track and a state. It is built once
per run, read-only, and every later step reads it; a step that files, closes or reopens a ticket updates it
in place. Every command comes from the target's `## Refactoring operations` section.

## 1. Find the open tickets

Run the parser without a seed (`tooling-parser.md`) and take every Stage of `tracks`.

**The call names a ticket** → the worklist is that ticket alone, whatever it carries: read it and go on
with step 2. A ticket it names as its blocker is read for the state, not added. Otherwise:

- **The marked tickets** → list the open tickets the **Candidate** operation marks. Every ticket the suite files
  is among them: filing sets the mark.
- **Their blockers** → an open ticket a ticket of the worklist names as its blocker joins it, marked or not; a bug the suite filed without the mark does not: it is the human's.
- **Housekeeping tickets.** With a **Housekeeping** operation, find the open ones the way it says.
- **A goal in the call** → also run **Search** with the words that name the goal, narrowed to the open tickets.

A ticket *matches a Stage* when its title or text names that Stage's subject as the thing to be set up or
raised. The Name tells siblings apart: "PHPStan" alone is in every level's ticket, "PHPStan Level 3" in
one. A ticket about shrinking a PHPStan level's baseline matches that level's Stage.

## 2. Assign each to a Track

| The ticket | Track |
| --- | --- |
| matches a Stage | the Track whose `nodes` list holds that Stage |
| matches a dropped Stage (below) | none: one decision point per ticket — close it with the note the table gives (the recommendation), or keep it as an Investigation ticket |
| is a Housekeeping ticket | Housekeeping |
| anything else | Investigation |

## 3. Give each a state

The first row that applies:

| State | The ticket |
| --- | --- |
| **needs base update** | has an open merge request (below) that is blocked (`updating-the-base.md`, *A blocked merge request*) |
| **in review** | has an open merge request |
| **blocked** | names a blocker that is not done (one marked `(waits for its decision)`: neither done nor declined), or one that has no ticket yet: per **Blocked by**, or, without that operation, in the sentence `Blocked by: …` in its text. For a baseline ticket, coverage and type check too, a blocker a comment names blocks only its part; the ticket itself only through its `Blocked by` line, whose blockers block it only together: one of them done frees its part, whatever the tracker file says of when a ticket is unblocked, and the ticket's `Blocked by` line stays as it is |
| **waiting** | its newest open question has no answer after it (`design-point.md`, *Open questions*); or, for this run, reconcile's question about its closed merge request went unanswered |
| **workable** | none of the above |

## 4. Apply the restriction

A restriction in the call removes every ticket and every Stage it does not cover, before any later step
counts them.

## 5. Judge what applies

Once per run, before any Track's trace is asked. Skipped where the call names a ticket: there is no Track choice
and no trace.

- **The Packs.** Each Pack's *Applies when*, against the target; the generic Pack always applies → `packs`.
- **The Stages.** The own *Applies when* of each Stage in both tooling Tracks' `nodes` whose Pack applies; each
  that does not hold → `not_applicable`, and with it every Stage that `requires` it. An open ticket on such a Stage, whoever filed it, does
  not make it apply: the ticket stays open, is workable only where a call names it, and holds back neither its Track nor Safety Net.
- **The runtime.** As `track-scan.md`, *Judging*, says → `runtime`.

This may run in a subagent handed this step, `track-scan.md`, *Judging*, and the Packs; it returns the three.
Every later step of this run takes them as they are: the trace below, the seed from the trace
(`tooling-parser.md`), the scan, and the pick-up check (`selection.md`).

## A Track's trace

A Stage is **known** once the tracker shows it was dealt with before: a ticket of it in any state, or a
recorded rejection of it, of its Tool or of its Role (`rejection.md`, *Finding rejections*). A tooling
Track has a **trace** when every Stage of it that applies is known. Asked of a Track with no workable
ticket, and of one whose only workable tickets have each delivered a part already. A ticket in review, blocked
or waiting does not hold the trace back. Asked over the Stages of the Track's `nodes` whose Pack applies (step 5), without those step 5 found
not applicable and without those marked
`on_request`, except the first Stage of a Tool whose Opener was found and not used up: a Stage nobody asked for is never
due otherwise. An Opener is found with **Search** for `Opener: <tool>` over open and closed tickets, and over
the merge requests with the tool **Merge requests** names, and on a tracker whose search misses comments in the
comments `tooling-model.md`, *An Opener*, names. Where one listing of all
tickets, open and closed, is short enough, read it once; otherwise run **Search** with each Stage's
`search` words over open and closed tickets, keeping the hits that match the Stage (step 1), and stop at the first Stage that is not known
and not **beyond the horizon**: called with the seed from the trace of the Stages known so far, the parser puts it in
the Track's `beyond_horizon`. Such a Stage is accounted for: its ticket is filed once what blocks it comes within two
levels (`track-scan.md`, *4. Proposals*).

- **A Stage is not known, within the horizon** → the Track's scan is due, and it judges the Stages that are not known.
- **Every Stage is known or beyond the horizon** → the Track is not scanned again by itself. A Stage of it without an open
  ticket counts as done; a tool that went missing since is found by a scan the call asks for or by the
  Housekeeping entry that re-checks the tooling Tracks.

## Dropped Stages

A Stage the suite no longer has may still have an open ticket on the target. It belongs to no Track. The note
closing it says what took its place, in the target's words:

| Name | Note |
| --- | --- |
| PHP Version Floor | Not needed any more: the automated PHP rewrites now stop at the PHP version the project declares, so the declared version never falls behind the code. Raising it stays the project's own decision. |
| Composer Audit | Taken over by Housekeeping, which audits the dependencies on every run and opens a fix for each advisory with a patched version. A CI job that already runs `composer audit` stays as it is. |

## A ticket's merge request

Where a ticket has several, the newest counts.

- With **Linked merge request** → the way it says.
- Without it, and always for a baseline ticket, whose merge requests deliver a part and carry no closing
  reference → search the forge's merge requests, in every state, for the ticket's reference or title,
  with the tool **Merge requests** names.
- **Merge requests** says `none` → the branch the ticket's comments name stands in — where tickets are
  files, as the file reads on each unmerged branch (`git branch --no-merged`, `git show <branch>:<file>`): merged when
  `git merge-base --is-ancestor <branch> <default branch>` succeeds or the branch is gone, open
  otherwise. Of several branches named, the newest comment's counts.
