# Housekeeping: let the target choose where task results are recorded (description or comment)

Type: task
Status: done
Source: GitHub issue #309, https://github.com/Art4/continuous-refactoring/issues/309 (opened 2026-12-13, closed 2026-12-20)

Pulled in from GitHub after the fact; the issue text and its comments stand below as they were.

## Issue

### Problem

The Housekeeping Track ticks tasks by editing the ticket's description (`housekeeping-track.md`, step 5: "tick it in the ticket with its result in one line"). Step 4 also rewrites the task list, but that happens before the first commit and is harmless.

A target can require that the plan (here: the ticket description) stands before the first commit and stays unchanged afterwards, so that a reviewer can compare the change against it. For Housekeeping the description is both the plan and the result list, so ticking after the first commit edits the plan. A target-side check that treats a later description edit as "plan came too late" then fails, and the reviewer reports a blocking finding even though the code is fine.

### Suggested change

Let the target say where results go, as part of its `## Refactoring operations` section, for example a bullet **Ticking** with two values:

- `description` (today's behaviour): tick the checklist in the description.
- `comment`: leave the description untouched after the first commit and post each result, or one summary comment per cycle, on the ticket.

Default stays `description`. In `housekeeping-track.md`, steps 5 and 7 and the "Done when" lines would read the value instead of assuming the description.

A lighter alternative is to state in the reference that the description is edited only to tick boxes and let targets whose checks object choose `comment`. The bullet is cleaner because the agent needs no judgement.

### Why not only a target-side fix

A target can relax its own check, but then it can no longer tell a ticked checklist from a silently rewritten plan. The suite is the one that decides to edit the plan mid-cycle, so the choice belongs in its operations.

## Comments

**Art4, 2026-12-20:**

Resolved by #341, which reworks Housekeeping so this question no longer comes up.

The Housekeeping list in the repo has no ticks and no dates: a run asks the list's checks what is due and works one unit per merge request. There are no task results left to record, either in the ticket's description or in a comment. The Housekeeping ticket now only collects ideas, and the ideas merge request says in one `Ideas` comment what became of each.

## Resolution

Overtaken by PR #341 (merge 76d1c43, 2026-12-20), which implements ADR-0106. Closed without a change of its
own.

Housekeeping no longer ticks tasks in a ticket. The Housekeeping list in the repo carries no ticks and no
dates: each run asks the list's checks what is due and works one unit per merge request. Results stand in
that merge request's description, so the question where to record them no longer arises. The Housekeeping
ticket holds only the refactoring ideas left as comments. The grilling behind the redesign is in the hub's
idea file for the Housekeeping redesign; the decision itself is ADR-0106.
