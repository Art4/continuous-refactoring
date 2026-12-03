# 03 — A red check the merge request did not cause

Type: task
Status: done
Blocked by: —

**What was seen**

The Driver's step 3 says "A red check is a request for changes". Twice in one run the red check came from outside the
merge request's scope, so no rework of that merge request could fix it:

1. A CI matrix extended to PHP 8.4/8.5 failed in PHPStan on an implicit nullable type in code the ticket kept out of
   scope.
2. A new workflow's merge request failed in a coverage upload shared by all matrix jobs (a closed build on the
   coverage service).

Both times the review improvised the same verdict: "ask the human" — should the cause be fixed in a separate merge
request this one is rebased onto? The question was posted on the merge request, as the skill wants. Then, with no
answer on the forge:

- in case 1 a ticket and a merge request for the cause appeared and were merged, and the first merge request was
  updated from the default branch and judged mergeable;
- in case 2 the merge request was updated from the default branch, the upload happened to pass, and it was judged
  mergeable while the cause stayed (later removed by the maintainer).

"An open question stays the human's" was not kept, or the question was answered in the Driver's session; not
known.

**Open**

- A rule for this case: e.g. file a ticket for the cause, keep the merge request a draft, blocked by it; ask only
  where the fix is no refactoring.
- When an open question on a merge request counts as settled: by the human only, or also when its cause is gone.

## Comments

> **2026-12-03:** Decided with the maintainer:
> - **Who acts:** the run. At *The forge's checks* it files a ticket for the cause, adds it to its own ticket's
>   blockers, and leaves the merge request a draft with a comment. The Driver's review returns the new verdict
>   **waiting**, no rework. Once the blocker is merged, the existing stale-base rule brings the merge request back
>   through a base update.
> - **Ticket or question:** a cause in the repository that refactoring or tooling work can change (code, analyser
>   findings, CI configuration) → ticket; a cause outside it (external service, secret, runner, account) → open
>   question on the merge request; a timing- or service-dependent failure is re-run once first.
> - **When a question is settled:** by the human only. A merge request with an unanswered question is never
>   mergeable, even when its checks turn green.
