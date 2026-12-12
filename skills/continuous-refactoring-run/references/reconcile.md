# Reference: reconcile

Brings tracker and forge into agreement before anything new starts. Reads the worklist (`worklist.md`);
Housekeeping tickets are left to the Housekeeping reference.

Where the call names a ticket, the worklist holds that ticket alone, and so do the findings: its merge
request and whether its Stage was dropped. Rejections and every other ticket are left to a run whose call
names none.

Decision points here are laid out as `../SKILL.md`, *Decision points*, says.

## 1. Collect the findings

**Merge requests that are no longer open.** For every open ticket whose merge request is merged or closed:

| The merge request | What follows | Recommendation |
| --- | --- | --- |
| merged, and it delivered the ticket's subject | close the ticket per **Done** | close it |
| closed, and its comments say the change is not wanted | record a rejection (`rejection.md`) | record it, with those comments as the reason |
| closed, and its comments name a defect of the attempt | the ticket stays open and is workable again | keep it open |
| closed, with no reason given | ask the human which of the two it is | ask; in an autonomous run the ticket is left as it is, its state becomes waiting, and the closing report carries the question |

**A merged part.** A ticket whose merge request is merged and delivered a part — it says so, or a baseline
ticket's list still has entries — stays open and is workable again. Nothing is written for it, so it is no finding:
it is named in the *In review* line, below, as a part merged.

**Rejections whose blocker is met.** Read the recorded rejections (`rejection.md`, *Finding rejections*),
hand them to the parser as `rejected` with their blockers (`tooling-parser.md`), and take each entry
of its `reversals`: what follows is reversing the rejection (`rejection.md`, *Reversing*), and that is the
recommendation.

**Tickets of a Stage the Packs no longer hold.** An open ticket whose title or text names a Stage that was
dropped when the tooling tree became Roles, Tools and Stages: "Test Runner (fallback)" is taken over by
the Stage PHPUnit of the Role Testing. What follows is closing it with a note that says, in plain words and
without the suite's terms, what covers it now (here: PHPUnit as the project's test runner); that is the recommendation. A dropped Stage that never had tickets (the gates and the
aggregation steps) needs nothing.

**In review.** The tickets whose merge request is still open are named in one line, with their merge
requests; nothing follows for them. One whose review asks for changes is named as such; it is worked when the call names
it. One that needs a base update is named as such; Track choice takes it first. A merged part is named with its merge
request. The line is information, never a
finding: it goes into step 2's sentence, or beside its decision point.

## 2. Lay them out

No finding → say so in one sentence, with the *In review* line, and go on; this is no decision point.

Otherwise one decision point for all of them: each finding with what follows. Options: **do all as
recommended** (the recommendation), **decide one by one**, **leave everything as it is**.

## 3. Act

Carry out what was decided, each write reported by itself, and update the worklist.

Reconcile is done when every finding is acted on or left as decided.
