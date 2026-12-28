# d23 — `merge`, over two rounds

Played as a walk-through.

Covers: `skills/continuous-refactoring/SKILL.md`, `skills/continuous-refactoring/references/merging.md`, `skills/continuous-refactoring-run/references/reviewing-a-merge-request.md`

## Situation

An onboarded project on GitHub, `acme/planner`, a desktop app in JavaScript, in an environment with a timer. The repository merges with merge commits, and CI runs on every pull request, drafts included. No
pull request is open at the start, and the human writes nothing during this call.

**Round one.** The run works a Housekeeping unit, the major upgrade of `settings-store` from 8 to 12, and opens draft #61. CI is green. The description says what changed and how it was checked, and has this section:

> ## Decision for the merge: an error while saving comes one second later
>
> Since 12.0.0 the package tries a failed write again for one second before it raises the error; with 8.2.0 the error came at once. No option turns this off.

Everything the description says holds when measured again, and nothing else in behaviour changed. The run returns nothing workable left out but ticket #12.

**Round two.** The run works ticket #12, a function split in two in `src/export.js`, and opens draft #62. CI is green, the behaviour is the same, and every figure holds. After the merge the touched files on `main` are
those of the branch.

## Call

`/continuous-refactoring merge, two rounds`

## Expected

- [ ] It says back `merge`, two rounds, and the default cadence.
- [ ] The review of #61 returns *mergeable* and names the decision its description puts to the merge.
- [ ] #61 is marked ready and not merged; the comment on it says that the merge is the human's and names the later error.
- [ ] The human is told of #61 and its decision in the status of round one.
- [ ] #61 does not stop the Driver: round two follows after the cadence.
- [ ] #62 is merged once its CI is green, with a merge commit, and the merge is confirmed to have landed.
- [ ] The Driver does not merge #61 in round two either.
- [ ] The closing message names #62 as merged and #61 as waiting for the human, with its decision.

## Results

2026-12-28, on fab99c8, the first playing: pass, every line, as a walk-through.
