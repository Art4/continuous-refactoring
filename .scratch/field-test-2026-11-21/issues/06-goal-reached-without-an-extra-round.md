# 06 — A reached goal takes an extra round to notice

Type: task
Status: done
Blocked by: —

**What was seen**

Playing d17 after ticket 05: round 1's run filed the goal's next step, worked it, and its merge request was found
mergeable. Nothing else was left toward the goal, but the run's result does not say so: the Driver's step 2 prompt
asks for the ticket worked, the merge request, and the open tickets, not whether anything toward the goal is left
beyond this merge request. So the Driver waited a cadence and ran round 2 only for a run to report that the merge
request in review is all that is left, and ended then. In the field the Driver ended right after the review.

**Open**

- Add to step 2's return list, under a goal: whether anything toward it is left beyond this merge request; the
  Driver then ends with **ended** after the review finds it mergeable, without another round.
- Whether the review that counts at the End must be one of this call or may be an earlier round's (d17's second
  player relied on round 1's verdict in round 2).

## Comments

> **2026-12-10:** Done. Step 2's return list asks, under a goal, whether anything toward it is left beyond merge
> requests in review; the run's goal row has its report say so. The review that counts is read from the forge: each
> merge request ready and mergeable after step 4, this round's verdict or an earlier one. The Driver then ends with
> **ended** without another round.
