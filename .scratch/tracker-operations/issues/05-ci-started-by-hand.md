# Merging: a CI that only starts by hand should count as no CI (tracker file says when CI counts)

Type: task
Status: done
Source: GitHub issue #346, https://github.com/Art4/continuous-refactoring/issues/346 (opened 2026-12-22)

## Issue

### Observation

`references/merging.md`, step 1: "CI. Wait for it to go green. ... A project with no CI relies on the checks the review ran."

The target has a CI configuration, but its pipeline starts only by hand (too few free CI minutes; its `AGENTS.md` says agents never start it). Read literally, the Driver would wait for a pipeline that never starts. In practice the Driver had to treat the project as "no CI" every time, by its own judgement, and say so in the status.

### Proposal

Let the tracker file say when CI counts. For example an optional line in the `## Refactoring operations` section ("CI: manual" or "CI: automatic"), read by `merging.md` and by `references/reviewing-a-merge-request.md` ("CI still running or not readable → it judges by the checks that ran locally and names CI as unread"). `manual` means the same as no CI: the review's local checks are the gate, and the Driver does not wait.

The onboarding interview could ask for it when it finds a CI file.

## Decided (grilled 2026-12-26, together with #347)

- Q1: an optional operation **CI**: `started by hand` (a human starts it, the suite never does) or `none`; absent,
  CI runs by itself where the repository has a configuration. No command for the suite to start CI.
- Q2: `ci-runner` and the Stages that ask for a CI job stay as they are: they need the CI to exist, not to start by
  itself.
- Q5: `started by hand` acts as `none` everywhere: opening reads no CI and the description and report say it did
  not run; the review runs the checks itself; the Driver waits for nothing and, with `merge`, merges on the
  review's checks; the Status says CI did not run. `review only` is the way to have CI run first.
- Q7: the onboarding asks about **CI** only on a hint: merge-request jobs that start only by hand, or an instruction
  file saying agents never start CI; otherwise left out and named in "Left out".
- Q8: no bullet, no pipeline for the push and none on earlier merge requests → `none` for that merge request; the
  report, and the Driver's Status, propose the bullet with its wording; the suite does not edit the tracker file.
- Q9: one ADR for both operations, a new scenario d22, and p3 as the onboarding's counter-check.

## Resolution

PR on branch `ci-by-hand-and-check-a-ref`, together with #347, recorded in ADR-0109. `refactoring-operations.md`: the
optional operation **CI**; `opening-a-merge-request.md`, step 4: nothing read with `started by hand` or `none`, and
a merge request with no pipeline where none had one is read as `none` and the bullet proposed; the review runs the
checks itself; `merging.md` waits for nothing; the Driver's Status carries a change a run wants in the tracker file.
Onboarding asks only on a hint; templates; README, Driver playbook, known limitations, changelog. Scenario d22 (new)
and p3 (a counter-check line added), played on 9d6a346: pass; from d22's notes `merging.md` names a merge request
read as `none`.
