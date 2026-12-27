---
name: continuous-housekeeping
description: Housekeeping run of the continuous-refactoring skill suite — works one item of the project's Housekeeping list (a security fix, dependency updates, a major upgrade, a recurring check, a red pull request of Renovate or Dependabot replaced) or the refactoring ideas left as comments on its Housekeeping ticket, in one merge request; or sets Housekeeping up where it is missing. Use when asked to run or set up housekeeping or recurring maintenance, to update dependencies or fix an advisory, or when a scheduled job calls for it.
---

# Continuous Housekeeping

One **run** that works the Housekeeping Track alone: no worklist, no Track choice, no other ticket. Look a term up
in `../continuous-refactoring-run/references/glossary.md` only where the text does not make its meaning clear.

The run is made of decision points, and it is interactive or autonomous. Both are defined in
`../continuous-refactoring-run/SKILL.md` — how the call states the mode in *The call*, the rules in *Decision
points* — and hold here as written; read those two sections before step 1.

## The call

Beside the mode, the call's free text may state any of these; say back in one sentence what was
understood.

| The call states | Effect |
| --- | --- |
| an **entry** of the Housekeeping list, a package, a bot's pull request, or the **ideas** | that unit is the one worked, whatever the order says; Safety Net and the limit still hold |
| the **line for `AGENTS.md`**, left out by a setup or wanted in another form | the run proposes it |

Nothing stated → the run works the first unit in the Track's order.

## The run

Read `../continuous-refactoring-run/references/reporting-progress.md` before the first sentence to the human.

1. **Ready.** Carry out step 1 of *The run* in `../continuous-refactoring-run/SKILL.md`; its `references/`
   folder is the one beside that file.
   *Done when* the target's `## Refactoring operations` section carries the four required operations,
   or the run has ended.

2. **Housekeeping.** Follow `references/housekeeping-track.md`.
   *Done when* that reference's last step is, or it has ended the run.

## The end of a run

Close as `../continuous-refactoring-run/SKILL.md`, *The end of a run*, says: the two lines **Status** and
**Next**. A run that found nothing to work names each unit it took out, with the reason.
