# Places named again and again

Type: task
Status: done

Source: the playing log (r40, d23, r42, r43, r44) and four real runs, 2026-12-28 to 2026-12-30 (no GitHub issue)

## Issue

Three places were named by several players and real runs:

- `opening-a-merge-request.md` takes a run's own review for granted; `housekeeping-track.md` asks for it only for the ideas.
- The independent review is handed a ticket, which a Housekeeping unit of updates, fixes or a bot repair has not.
- `SKILL.md` lets a run file a bug found on the way; `filing-a-ticket.md` knew only bugs a test holds. One run filed such a bug all the same and named the contradiction.

## Decided

- Only the ideas get a review of the run's own. Every other unit gets the independent one, which checks more.
- The unit's mark and its entry in the list stand in for the ticket.
- A bug found while reading is filed too; the ticket says how it was reproduced, or that it was only read.

Left in the playing log: whether a branch that changes a lock file alone goes through the coverage floor, and the places named once.

## Resolution

PR #395. The first two write down what the runs did already; no scenario played.
