# A part that waits for a bug

Type: task
Status: done

Source: a real run on a JavaScript target, 2026-12-28 (no GitHub issue)

## Issue

The run took one file into the type check. The independent review found that the type hid a real defect, older than the change. Three places in the text did not fit:

- *Request changes* knows only a rework, and there was nothing to rework: the whole part had to wait for the bug. The draft stayed open, so the ticket counted as in review and its 14 other files were held up.
- A blocker named in a comment blocks only its part for coverage tickets, not for a type check's.
- "A check is never weakened … no lowered threshold … Only the human may allow it" against *The Ratchet*, which lets the floor go down where only comments change.

## Decided

- The merge request of a part with nothing left is closed with a comment that names the bug. Reconcile already takes that as "a defect of the attempt": the ticket stays workable. No new state in the worklist.
- A part with files left goes on with those.
- A blocker in a comment blocks only its part for every baseline ticket.
- The rule on checks names the one exception and leaves the cases to the Tools' `details` files.

Noted and left out: how to show that a `null` cannot occur (trying it is not enough with timers), a bug no test holds, and how to withdraw a posted plan.

## Resolution

PR #NNN. r42 passed five of six lines; the sixth and two more places the player named are fixed in the text and were not played again: a floor that goes down is rounded like one that goes up, a plan for a
blocked part does not stand, and an unmarked bug does not join the worklist.
