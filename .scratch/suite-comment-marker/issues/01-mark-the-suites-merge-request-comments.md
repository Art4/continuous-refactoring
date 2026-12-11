# 01 — Mark the suite's comments on merge requests

Type: task
Status: done
Blocked by: —

**What was seen**

Agent and human often comment under the same account. On tickets the suite already tells its own comments apart by
content (`Plan`, `Open question`); on merge requests it has no such form, yet four rules depend on telling them
apart:

- `continuous-refactoring/references/ready.md`, *A draft left behind*: no comment of the Driver since the last commit.
- `ready.md`, *An answer or a request for changes*: the human wrote since the Driver's last comment.
- `implement-point.md`, a merge request's comments: a person's comment is never dismissed.
- `opening-a-merge-request.md`, *Whose draft*: the change to draft came with a comment of the suite.

Since the review after a run alone, runs post verdict comments too. Plays named the gap several times (d13, d15,
d16, r13): a Driver comment read as the human's answer, a draft counted as left behind, a verdict comment that a
later run may not dismiss.

**Direction** (analysis 2026-12-10)

- Every comment the suite posts on a merge request opens with a hidden marker, e.g.
  `<!-- continuous-refactoring:comment -->`. A comment with it is the suite's; any other is the human's, whatever
  account wrote it. The four rules read "the suite's comment" from it.
- Merge requests live on forges that hide HTML comments (GitHub, GitLab); a quoted reply copies the visible text, not
  the marker. Ticket comments keep their visible `Plan` / `Open question`.
- The form `continuous-refactoring:<kind>[:<name>]` is chosen so that `ticket-markers/01` can later add the kind
  `stage` and keep only its search questions open.

**Open** — to settle in a grilling.

## Comments

> **2026-12-11:** Decided with the maintainer in a grilling:
> - The mark `<!-- continuous-refactoring:comment -->` opens every text the suite posts where someone can reply:
>   comments on tickets and merge requests, review-thread replies, review bodies, `Plan` and `Open question`
>   included; not a merge request's description or a ticket's own text. One kind, no sub-kinds.
> - A **suite comment** is one with the mark, or one opening with `Plan` or `Open question` without it (older ones).
>   Any other is a person's, whatever account wrote it — older suite comments and other agents included; no
>   transition rule.
> - "The Driver's comment" becomes "the suite's comment" (`ready.md`); `opening-a-merge-request.md`, *Whose draft*;
>   `implement-point.md`: a suite comment is the suite's own earlier note, weighed like a review finding and
>   dismissible; `design-point.md` and the glossary: an answer is a newer comment that is no suite comment.
> - Defined in `forge-facing-writing.md`, *The suite's mark*; glossary **Suite comment**. The form
>   `continuous-refactoring:<kind>` leaves room for `ticket-markers/01`'s kind `stage`.
> - Scenarios: new d18; d15 and d16 replayed.
