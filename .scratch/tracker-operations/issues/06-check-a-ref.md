# Optional operation: check a ref in isolation (worktree, services, checks, cleanup) for reviews

Type: task
Status: done
Source: GitHub issue #347, https://github.com/Art4/continuous-refactoring/issues/347 (opened 2026-12-22)

## Issue

### Observation

Each independent review of a merge request needs the branch checked out in an environment that can run the project's checks: a worktree outside the working tree, the vendor directory, the test services up, the checks run, everything cleaned up. In one target, ten reviewers in a row each worked this out again, and several left something behind (a service started and not stopped, a checked-out branch, a copy in a limited temp directory). The target later added one script for it (`check-branch.sh <ref>`: worktree, services, the project's three checks, cleanup, one summary).

### Gap

The tracker file has operations for search, done, merge requests and candidates, but none for "run the checks on a ref in isolation". `references/reviewing-a-merge-request.md` leaves the setup to the reviewer ("run them where there is no CI").

### Proposal

- An optional operation in `## Refactoring operations`, for example **Check a ref**: one command that takes a ref and returns a summary of the checks, leaving the working tree and the services as it found them.
- `reviewing-a-merge-request.md`: if the operation exists, use it; otherwise build an environment, and leave its state (services, branch, copies) as found.
- The onboarding interview could offer to record the command when the target has one.

## Decided (grilled 2026-12-26, together with #346)

- Q3: an optional operation **Check a ref**: one command that takes a ref, runs the project's checks in isolation,
  returns a summary and leaves working tree, branch and services as it found them. Without it the review builds the
  environment itself and takes it down again, naming what it could not.
- Q4: the suite writes no such script and files no ticket for one; the target owns it.
- Q6: only the review of a merge request uses it, on the merge request's tip; its summary is what ran locally.
- Q7: the onboarding asks about it only where a command that takes a ref and runs the checks is found.
- Q9: one ADR for both operations, a new scenario d22, and p3 as the onboarding's counter-check.

## Resolution

PR on branch `ci-by-hand-and-check-a-ref`, together with #346, recorded in ADR-0109. `refactoring-operations.md`: the
optional operation **Check a ref**; `reviewing-a-merge-request.md`: the command runs on the tip, and without it the
review takes down what it set up and names what it could not. Onboarding asks only where such a command is found;
templates; README, Driver playbook, changelog. Scenario d22, played on 9d6a346: pass.
