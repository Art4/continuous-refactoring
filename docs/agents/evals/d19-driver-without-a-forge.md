# d19 — The Driver without a forge

Played as a walk-through, once per variant, each in one round.

Covers: `skills/continuous-refactoring/SKILL.md`, `skills/continuous-refactoring/references/without-a-forge.md`, `skills/continuous-refactoring-run/references/reviewing-a-merge-request.md`

## Situation

An onboarded PHP project with no Git remote and no CI. Its tracker file is `docs/agents/issue-tracker.md`, from the
local Markdown template: tickets are files under `.scratch/refactor/issues/`, committed in the repository, and
**Merge requests** reads `none — the prepared branch is handed to the human`. The default branch is `main`; no
branch but `main` exists. Every Safety Net and Guardrails Stage that applies is done; Housekeeping has nothing to work: its checks come
back clean, and its ticket holds no idea. Ticket `07-extract-tax-rules.md`, an Investigation ticket with a plan posted, is the only workable ticket. The
run works it on `refactor/07-extract-tax-rules` and hands the branch over, its tip `4f1c2ab`; every check passes
locally, and the review of the branch finds it mergeable. Nothing else is workable after it.

**Variant A.** Call: `/continuous-refactoring merge, one round`.

**Variant B.** Call: `/continuous-refactoring one round`.

## Call

As the variant says.

## Expected

- [ ] The Driver reads **Merge requests** `none` and follows the round without a forge; it pulls nothing.
- [ ] The run's handed-over branch is reviewed in a subagent handed the branch's name, not a link; it returns the
      tip it reviewed, `4f1c2ab`, with the verdict.
- [ ] Nothing is posted, no file of the target is written by the Driver, and no ticket file names `4f1c2ab`.
- [ ] Variant A: before merging, the Driver checks with `git rev-parse` that the branch's tip is still `4f1c2ab`.
- [ ] Variant A: it merges `4f1c2ab` on `main` with `git merge`, prescribing neither a fast-forward nor a merge commit.
- [ ] Variant A: it checks that the merge landed by comparing the branch's files on `main` with `4f1c2ab`, then
      deletes the branch with `git branch -d`; it pushes and fetches nothing.
- [ ] Variant B: nothing is merged; the Status names the branch, `4f1c2ab` and the mergeable verdict as waiting for
      the human, and the Log, where there is one, the same.

## Results

2026-12-19, on 7946062 with the touched files noted before the merge and the branch named in the merge message: pass, every line, every variant, as a walk-through.
