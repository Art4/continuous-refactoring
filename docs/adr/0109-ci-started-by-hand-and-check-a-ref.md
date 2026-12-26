# CI started by hand, and a ref checked in isolation, as optional operations

A target's CI ran on merge requests only when a human started it, because its CI minutes were few, and its
`AGENTS.md` said agents never start it. Read literally, the Driver would have waited for a pipeline that never
starts; in practice it judged each time that there was no CI. In the same target ten reviewers in a row each built
an environment to run the checks on the branch — a worktree, the vendor directory, the test services — and several
left something behind: a service running, a branch checked out, a copy in a temporary directory. The target later
added one script for it.

## Decision

- **An optional operation CI**: `started by hand` — a human starts it, the suite never does — or `none`. Absent,
  CI runs by itself where the repository has a configuration. Either value means the suite reads no CI and waits for
  none: the run's description and report say that CI did not run, the review runs the checks itself, and with
  `merge` the Driver merges on them; the Status says that CI did not run. `review only` is the way to have CI run
  first. The suite never starts CI: there is no command for it.
- **`ci-runner` stays as it is.** Its Stages ask for CI to exist and to run the gates, not to start by itself.
- **No bullet and never a pipeline**: a merge request with no pipeline, where none had one before, is read as `none`
  for it, and the report proposes the bullet with its wording; the suite does not edit the tracker file.
- **An optional operation Check a ref**: one command that takes a ref, runs the project's checks in isolation and
  returns a summary, leaving the working tree, the branch checked out and the services as it found them. Only the
  review of a merge request uses it, on the tip. Without it the review builds the environment itself and takes it
  down again, and its verdict names what it could not. The suite writes no such command.
- **The onboarding asks only on a hint**: **CI** where merge-request jobs start only by hand or an instruction file
  says agents never start CI; **Check a ref** where a command that takes a ref and runs the checks is found.
  Otherwise both are left out and named in "Left out".

## Considered Options

- **A command for the suite to start CI.** Rejected: the case that raised it forbids exactly that.
- **`started by hand` unfulfilling `ci-runner`.** Rejected: the CI exists and runs the gates; only the waiting changes.
- **Waiting for CI before a merge where it starts by hand.** Rejected: it never starts; `review only` leaves the
  merge to the human, who can start CI first.
- **The suite writes a check script for the target.** Rejected: the target owns its CI and its environment.

## Consequences

- A Driver with `merge` on such a target merges without CI; the Status says so for every merge request.
- A review without **Check a ref** costs more steps, and is answerable for what it leaves behind.
