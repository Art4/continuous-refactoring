# Reference: reviewing a merge request

The independent review of an opened merge request: a fresh look at it as a human sees it on the forge, after its
checks. It is not the run's own review of its diff (`reviewing-a-change.md`), which comes before the merge request
opens. Under the Driver, the Driver runs it and acts on its **verdict** (`../../continuous-refactoring/SKILL.md`,
*A round*, steps 3 and 4); a run alone runs it from `opening-a-merge-request.md`, step 4, and acts on it as
*A run alone* says below.

## The review

In a subagent of its own, handed this reference, the merge request's link and its ticket, that returns only a
verdict with its reasons. An environment without subagents → the run does it itself once its own work is done,
from this reference and the forge alone.

Without a forge the branch stands in: the review is handed its name, reads its tip with `git rev-parse` first
and returns it with the verdict. Nothing is pushed or posted.

It uses the project's review skill where there is one; otherwise it judges as an engaged human reviewer: in scope
of its ticket, behaviour kept, checks green (run them where there is no CI), the description says why the change is
safe. It names every finding it has at once. CI still running or not readable → it judges by the checks that ran
locally and names CI as unread.

## The verdict

One of four:

- *mergeable* — nothing is left for the suite to do; the merge is the human's or the Driver's.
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
- *request changes* → once: the findings go back to `implement-point.md`, step 3, then its steps 4 and 5, the
  push, step 4 of opening the merge request, and a new review. Still not mergeable → it stays a draft.
- *ask the human* → the question is posted on the merge request; it stays a draft.
- *waiting* → it stays a draft.

Each verdict is posted on the merge request as a comment — mergeable with "the merge is yours", any other with
its reason or what it waits for — and named in the closing report. Forge text follows `forge-facing-writing.md`.
