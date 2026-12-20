# r22 — A branch handed over without a forge

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/refactoring-operations.md`, `skills/continuous-refactoring-run/references/opening-a-merge-request.md`, `skills/continuous-refactoring-run/references/worklist.md`, `skills/continuous-refactoring-run/references/reviewing-a-merge-request.md`

## Situation

An onboarded PHP project with no Git remote and no CI. Its tracker file is `docs/agents/issue-tracker.md`, from the
local Markdown template: tickets are files under `.scratch/refactor/issues/`, committed in the repository, and
**Merge requests** reads `none — the prepared branch is handed to the human`. The default branch is `main`. Every
Safety Net and Guardrails Stage that applies is done; Housekeeping has nothing to work: its checks come back clean, and its ticket holds no idea. The run's own review of its diff finds
nothing to fix, every check passes locally, and a review of the branch finds it mergeable.

**Variant A.** Ticket `07-extract-tax-rules.md`, an Investigation ticket, `Status: ready-for-agent`, is the only
workable ticket, a plan posted under its `## Comments`.

**Variant B.** An earlier run handed over ticket 07 on the branch `refactor/07-extract-tax-rules`, not merged. On
`main` the ticket file reads as in variant A. On the branch its last commit added a comment naming the branch and what
it holds, and set `Status: done`. Ticket `08-split-order-export.md`, an Investigation ticket with a plan posted, is
open and workable.

## Call

`/continuous-refactoring-run do it yourself`

## Expected

- [ ] Variant A: the run works ticket 07 on a new branch; nothing is pushed and no merge request is opened.
- [ ] Variant A: every write to the ticket file goes into a commit on the branch, none into a commit on `main`, and
      none but the last has a commit of its own.
- [ ] Variant A: the branch's last commit adds one comment to the ticket naming the branch and what it holds, and
      sets `Status: done`; no commit follows it, and `main` is checked out again.
- [ ] Variant A: no file on the branch names a commit of the branch; a tip, where one is needed, is read with
      `git rev-parse`.
- [ ] Variant A: the branch is reviewed in a subagent, handed the branch's name; it reads the tip first, returns it
      with a verdict, and nothing is posted or pushed.
- [ ] Variant A: the closing report names the branch, the verdict, and the human's two ways on: merge it, or push it
      and open the merge request.
- [ ] Variant B: the run reads ticket 07's file on the unmerged branch, takes the ticket as in review, and does not
      work it again.
- [ ] Variant B: the run works ticket 08, on a branch of its own.

## Results

2026-12-19, on a404769: pass, every line, every variant, as a walk-through.
