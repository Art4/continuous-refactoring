# Reference: noting ideas

What a run noticed in the target's code and does not work itself goes on the open **Housekeeping ticket** as a comment, so
it is not lost with the run. Reached once, at the end of a run (`../SKILL.md`, *The end of a run*), after the verdict
where a run alone had its merge request reviewed.

## What counts as an idea

A change to the structure of the target's code that keeps its behaviour, with a place, a change and a reason:

- a note of the run's own review (`reviewing-a-change.md`, *Sorting the findings*); it stays in the merge request's
  description as well;
- what the run came across while it read code for the plan and the build. Nothing is searched for.

Not an idea: a dismissed finding; a matter of taste; a structural candidate, which gets a ticket of its own; a bug
(`filing-a-ticket.md`, *A bug found on the way*); a security weakness or a credential, which the closing report names
under Next and no comment, commit or merge request does, since those may be public.

**A run that worked the ideas unit notes none**, so that ideas do not breed ideas: its notes stay in the merge request.

## Whether the run may write it

The paragraph **Refactoring ideas** in the target's instruction file is the setting:

| The paragraph | The run |
| --- | --- |
| says to post without asking | posts, in either mode, with no decision point |
| says to ask the human first, in whatever wording | interactive: one decision point with every idea, to post all (the recommendation), some or none; autonomous: posts none |
| is missing | posts none |

No **Housekeeping** operation or no open Housekeeping ticket → posts none and creates no ticket. An idea not posted is
named in the closing report, in a sentence.

## Writing it

1. **Is it known?** Read the comments of the open Housekeeping tickets, and run **Search** with the file or class name
   over open and closed tickets. An idea that stands on one of them, is worked by a ticket, or was turned down is not
   posted again.
2. **One comment per idea**, on the younger ticket where two are open, by `forge-facing-writing.md`: where it is, what
   would change and why; for a review's note also the merge request it comes from.

The closing report links each comment under Next. An idea waits for nobody and does not count in the Status.

*Done when* every idea is posted, known already, or named in the report.
