# Reference: reviewing a merge request

The independent review of an opened merge request: a fresh look at it as a human sees it on the forge, after its
checks. It is not the run's own review of its diff (`reviewing-a-change.md`), which comes before the merge request
opens. Under the Driver, the Driver runs it and acts on its **verdict** (`../../continuous-refactoring/SKILL.md`,
*A round*, steps 3 and 4); a run alone runs it from `opening-a-merge-request.md`, step 4, and acts on it as
*A run alone* says below.

## The review

In a subagent of its own, handed this reference, the merge request's link and its ticket, that returns only a
verdict with its reasons. For a Housekeeping unit without a ticket, its mark and the entry of the list it comes from stand in for the ticket. An environment without subagents → the run does it itself once its own work is done,
from this reference and the forge alone.

Without a forge the branch stands in: the review is handed its name, reads its tip with `git rev-parse` first
and returns it with the verdict. Nothing is pushed or posted.

It uses the project's review skill where there is one; otherwise it judges as an engaged human reviewer: in scope
of its ticket, behaviour kept (exception: `reviewing-a-change.md`, *Spec*), checks green (run them where there is no CI, or where **CI** is `started by hand`), the description says why the change is
safe. **Check a ref** in the tracker file → the checks run with it, on the merge request's tip, and its summary is
what ran locally. Without it, the review builds what the checks need beside the working tree — a worktree, the
services — and takes it down again: the worktree removed, what it started stopped, its copies deleted, the branch
checked out in the working tree as it found it. What it could not take down, its verdict names. It names every finding it has at once. CI still running or not readable → it judges by the checks that ran
locally and names CI as unread.

**Figures and tool behaviour are measured again.** Each figure the description or a suite comment rests on — a count,
a coverage value, a mutant killed or not — and each statement of how a tool behaves — an exit code, what a setting
changes — is checked by running it, before and after kept apart. One that does not hold is a finding for *request
changes*; one it could not check is named as unchecked.

## After a rework

Where the merge request's newest verdict, posted as a suite comment, is *request changes* and commits or corrected text followed
it, the review follows that verdict instead of starting over:

- **The diff since the commit the earlier verdict read** is judged as above; the rest of the earlier review stands,
  and the verdict says so; a finding seen there all the same is still named.
- **Each earlier finding is confirmed fixed by reproducing it** — the failing check run again, the mutant applied
  again —, never by reading the reply.
- **What the rework changed is measured again**: a rework of text alone, the description or a ticket, needs only that text checked
  against measurement.

A verdict always names the commit it read.

## The verdict

One of four:

- *mergeable* — nothing is left for the suite to do; the merge is the human's or the Driver's. A decision the
  description puts to the merge is named with the verdict.
- *request changes* — a finding the branch can fix, with the problem and its cause. A red check is one, unless
  the run left it waiting (`implement-point.md`, *A red check the branch did not cause*) and the review agrees.
- *ask the human* — a decision only the human can make, put as a question.
- *waiting* — a red check the run left waiting, as above; or a question on the merge request the human has not
  answered, however green its checks.

## A run alone

A run the Driver did not call reviews its merge request once a row of `opening-a-merge-request.md`, step 4, holds
and CI is not red. The verdict is a decision point (`../SKILL.md`, *Decision points*): the findings are the verdict
and its reasons; the options are to follow it (the recommendation), to mark it ready all the same, or to leave it
a draft. Following it:

- *mergeable* → mark it ready (*Draft and ready* there).
- *request changes*, and every finding is about text on the forge — the description, a comment, a ticket the run wrote → correct it there,
  with no commit and no push, and hand it back to the same subagent (*After a rework*). This does not use up the one rework
  below and may follow it; at most two such corrections in a run, then the merge request stays a draft.
- *request changes* otherwise → once: the findings go back to `implement-point.md`, step 3, then its steps 4 and 5, the
  push, step 4 of opening the merge request, and a new review. Still not mergeable → it stays a draft. Where the ticket's `details` file closes it instead (`packs/js/tsc.md`), no rework follows.
- *ask the human* → the question is posted on the merge request; it stays a draft.
- *waiting* → it stays a draft.

Each verdict is posted on the merge request as a comment — mergeable with "the merge is yours", any other with
its reason or what it waits for —, with the commit it read, and named in the closing report. Forge text follows `forge-facing-writing.md`.
