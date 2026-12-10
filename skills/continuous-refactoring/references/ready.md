# Ready: the open merge requests

Step 1 of a round (`../SKILL.md`, *A round*), once the default branch is checked out and pulled. In this order:

- **Base updates.** Each open merge request that
  `../../continuous-refactoring-run/references/updating-the-base.md`, *A blocked merge request*, finds blocked — a
  handed-over one too — gets a run of its own, in that reference's order: step 2's prompt, with the call naming
  its ticket. A base update is neither a round nor a rework, and has no cadence before it and no limit. Where its
  run resolved a conflict by hand, steps 3 and 4 follow for that merge request.
- **A draft left behind** comes after them: a draft of the suite with no comment of the Driver since its last commit,
  as an interrupted run leaves it. With its checks green the round goes on at step 3 with it; red or missing,
  step 2 names its ticket.
- **An answer or a request for changes** comes next: an open merge request where, since the Driver's last comment
  on it, the human has answered its question or asked for changes, in a review or a comment. Step 2 names its
  ticket. A request for changes from the human is reworked like one from the review, and counts among the
  round's reworks.

A merge request the human holds as a draft
(`../../continuous-refactoring-run/references/opening-a-merge-request.md`, *Draft and ready*) is left alone: none of
these takes it up, and no call names its ticket.
