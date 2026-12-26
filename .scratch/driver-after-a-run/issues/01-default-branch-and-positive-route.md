# Driver: after a run, check that the default branch is checked out; give the positive route where a prompt forbids a command

Type: task
Status: done
Source: GitHub issue #349, https://github.com/Art4/continuous-refactoring/issues/349 (opened 2026-12-22)

## Issue

### Observation

Two things the Driver's check after a run does not cover, seen in one target:

1. Its working-tree check ("the working tree is checked after each run") passed while a run had left a feature branch checked out. The next step (`git pull` after a merge) then ran on that branch, not on the default branch. The tree was clean, so nothing flagged it.
2. A run typed `git stash -q` although the Driver's prompt for the run said "never use git stash". The environment's classifier stopped it. A prohibition in the prompt put the forbidden command into the run's context instead of keeping it out (negation drags the thing negated into view; see `writing-for-agents`). Single case, so low confidence.

### Proposal

- `skills/continuous-refactoring/SKILL.md`, step 2 / *Stops*: after each run check that the default branch is checked out and the tree is clean ("the default branch checked out" is already a precondition of step 1; make it a post-condition of a run too, with the run's report saying so).
- Where the suite's prompts for subagents forbid a command, give the positive route as well ("set unfinished work aside as a commit on your own branch"), and prefer wording the target's `AGENTS.md` can carry once instead of every prompt.

## Decided (grilled 2026-12-24)

- Q1: after each run the Driver checks that the default branch is checked out and the tree is clean. Another
  branch on a clean tree → the Driver checks out the default branch itself, names it in the Status and the Log, and
  goes on. A tree that is not clean stays **broken**. The run already returns to the default branch after opening
  its merge request (`opening-a-merge-request.md`), so a run left elsewhere broke its own rule; the branch stays,
  nothing is lost.
- Q2: the Driver reads the checked-out branch itself (`git branch --show-current`); the run's report gains no field.
- Q3: one sentence in the Driver's step 3: a rule the Driver hands a subagent that forbids something also names the
  way to take instead, for a rule of its own and for one from `AGENTS.md`. No proposal for the target's
  `AGENTS.md`: a single case.

## Resolution

PR on branch `driver-default-branch-after-run`. `skills/continuous-refactoring/SKILL.md`: preparation step 3 adds
the way instead to a forbidding rule in a prompt; round step 2 checks the tree and the branch after each run — a tree
not clean is **broken** at once, another branch on a clean tree is checked out back to the default branch and named in
the round's Status. Driver playbook and changelog fragment. New scenario d21, played on 0d03665: pass, both variants;
from its notes the new text says that the broken stop comes at once, and that the Status names the branch (the Log is
optional).

## Comments

2026-12-26: the reason in Q1, "the run already returns to the default branch after opening its merge request", held
only for the path without a forge (`opening-a-merge-request.md`, step 5). With a forge the run stayed on its branch,
so the Driver's check set it right, and named it, in every round. Found in the d22 play; fixed in
`02-the-run-returns-to-the-default-branch.md`.
