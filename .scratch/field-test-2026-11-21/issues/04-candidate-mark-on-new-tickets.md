# 04 — Tickets filed after the Candidate operation lack its mark

Type: task
Status: done
Blocked by: —

**What was seen**

- During the run the maintainer added a **Candidate** operation to the target's `## Refactoring operations` (a label)
  and labelled every existing suite ticket.
- About twenty minutes later two new suite-style tickets appeared without that label: one for the release-bound task
  of 02, one for an outdated "Known issues" section in the target's `AGENTS.md`. `filing-a-ticket.md` asks for
  "**Marks** — the **Candidate** mark, where the target has that operation".

**Open**

- The cause: the operations read before the change and not read again; or the tickets written by the Driver or its
  review outside `filing-a-ticket.md`. Not known from the forge.
- If the first: whether a run, or the Driver per round, must read the operations afresh. If the second: whether the
  Driver may file tickets at all, or must hand them to a run.
- A change the run wants in `AGENTS.md` is meant to go into the Driver's status as wording for the human
  (step 5); here it became a ticket instead. Part of the same question.

## Comments

**2026-12-12 — Decided with the maintainer, after d15 brought it back.** A ticket that matches no Stage (a blocker
filed for a check failing outside the branch, a goal's next step) was not found by a later worklist on a tracker with
other work and no Candidate operation. Decisions:

- **Candidate is a required operation.** A label, a field, a subject prefix, child tickets, or a place that holds the
  suite's tickets alone. GitHub and GitLab templates: the label `refactoring`. The worklist lists the open tickets
  by the mark; the per-Stage Search and the short listing go. Investigation's question for a mark goes.
- **Migration.** A section without Candidate is incomplete; the onboarding interview completes it from the template
  or by asking, creates the label, and marks the open tickets that match a Stage or a dropped Stage, with their open
  blockers. Closed tickets stay unmarked: the search by words stays for them.
- **Search before filing** stays by words; an open hit without the mark gets it.
- **Blockers come along.** An open blocker of a worklist ticket joins the worklist, marked or not.
- **The Driver files no ticket** and changes no file of the target; what it would file goes into its status. That
  answers this ticket's second cause.
- ADR-0099; the suite's own marker in the ticket text stays with `ticket-markers/01`.
