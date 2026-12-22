# Optional operation: set board/status after posting a plan

Type: task
Status: done
Source: GitHub issue #172, https://github.com/Art4/continuous-refactoring/issues/172 (opened 2026-10-19, closed 2026-10-20)

Pulled in from GitHub after the fact; the issue text and its comments stand below as they were.

## Issue

#### Context

After the design point posts an implementable plan on a ticket (the comment that opens with `Plan`), some targets want a tracker-side status update at that moment — for example clearing a “blocked” / dependency column and marking the ticket ready for implementation.

That update is target-specific (labels, board columns, commands). The suite already reaches the tracker through **Refactoring operations** in the target’s issue-tracker doc, not through hard-coded forge or board details.

#### Proposal

1. **Optional operation** (name TBD, e.g. **Ready after plan**): document it in the optional-operations table and in the onboarding/templates where other optional bullets live. The bullet states *how* the target marks a ticket ready once it has an implementable plan (commands in that tracker’s own language). Absent → no status write; same fallback pattern as other optional ops (e.g. Claim).

2. **Design point, step “Put the plan on the ticket”:** after the plan comment is posted successfully, if the target defines that operation, run it. Do **not** run it at Claim alone — only when the plan is on the ticket.

#### Out of scope

- Choosing particular label names or board products for every target  
- Changing Claim, selection, or implement-point behaviour  
- Post-merge git cleanup (outside the suite; the run already ends when the merge request is open)

#### Acceptance

- [ ] Optional operation documented (purpose, fallback when missing)  
- [ ] Design point runs it only after a successful plan post, when the operation exists  
- [ ] Targets without the bullet behave as today

## Resolution

Fixed by PR #182 (merge 013f5e8, 2026-10-20), recorded in ADR-0083, which amends ADR-0071's rejection of
status workflows for this one trigger.

- The design point runs the target's optional **Ready after plan** operation right after it posts a `Plan`
  comment itself (step 5).
- Not for plans the target's own skill wrote, plans that already stood, Housekeeping, or while an open
  question follows.
- The operation must be idempotent; a failure is reported, not fatal.
- Templates and onboarding do not ask for it.
