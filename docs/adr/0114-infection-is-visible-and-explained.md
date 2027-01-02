# Infection is visible and explained; its minimum stays an open goal

> Amends [ADR-0101](0101-infection-helps-reach-full-coverage.md): the Stage gets a CI job with no threshold, a coverage
> part's merge request names the command and its counts, and the ticket states the cost and the way out. Infection
> stays recommended, and the minimum stays on request, as a goal to be decided again.

ADR-0101 made Infection recommended and gave its Stage no CI job, so that the tests written towards full coverage could
be judged with it from the start. Used that way, Infection is a tool that only an agent runs. A maintainer of a target
cannot see whether it ran or what it brought, and learns of it by longer runs and a growing CI. Mutation testing is
still new in the PHP scene, so the way it comes in has to let a maintainer understand what it is for, what it costs, and
when to do without it.

## Decision

- **The Stage `infection` brings a CI job with no threshold.** On a merge request it mutates the classes the changed
  tests cover (`#[CoversClass]`) and the source files the merge request changes, writes the selection and the counts
  (generated, killed, escaped) to the job's log and summary, and uses the forge's own output where Infection has it
  (`--logger-github`). It is never red. A selection of nothing, though tests changed, is a warning in the summary: Infection
  itself passes on an empty selection unless a minimum is set, and a green tick must not stand for a run that checked
  nothing. The classes are derived from the changed tests by a small script the Stage's merge request writes into the
  target; the target owns it, the Pack holds a template.
- **A coverage part's merge request names the Infection command and the counts** next to the escaped faults with their
  reasons. They are a statement and no threshold: a part is done at 100 % coverage, and no minimum is set.
- **The ticket states the cost and the way out.** The plan measures in the target the test suite with coverage and one
  class with Infection, and estimates the job's run time. The ticket says the Stage can be declined, and that the
  coverage work then goes on without mutation.
- **Infection stays recommended**, proposed without a question, with the Stage's **Why it matters** in its ticket.
- **A target with the Stage fulfilled and no job** has the Stage unfulfilled by the changed check. Housekeeping's
  re-check of the tooling Tracks, or a scan the call asks for, finds it as a Stage gone missing and proposes a new
  ticket that names the earlier one and says the job is missing; an ordinary run does not look again at a known Stage.
- **The minimum stays a Tool on request**, and the Stage is not rebuilt now. It is a goal to decide again, after the
  maintainer's experience with the minimum as a Ratchet.

## Open

- Whether the minimum becomes the default, comes through an Opener, or stays on request.
- Whether Covered Code MSI, which says something at low coverage, is set early and the whole MSI late, after
  `test-coverage-complete`. What Infection mutates without `--with-uncovered` is to be seen first.
- `pest --mutate` gets the same CI job in a later ticket.

## Considered Options

- **An Opener again.** Rejected, as in ADR-0101: it asks a question for a tool the coverage work needs from its start.
  The explanation, the cost and the way out meet the surprise better.
- **The minimum as part of Infection.** Rejected for now: the experience with the minimum as a Ratchet is still being
  gathered, a minimum measured on characterization tests would hold their weakness, and a score beside "done at 100 %"
  would read as a second criterion.
- **A CI job that fails on an empty selection.** Rejected: with no threshold there is nothing to fail on; it warns.
- **An external dashboard for the mutation report.** Rejected: no service from outside.
- **A script the suite keeps and calls in every target.** Rejected: the suite keeps no state and no code that runs in
  other repositories; the target owns its script.

## Consequences

- A target pays CI time for a run it can see. The run is limited to the part of a merge request; it costs about as much
  as one run of the tests with coverage, far below the whole code (measured once on a small library, not a promise).
- A target that had the Stage gets one more ticket.
- The search for structural candidates gets no new evidence: only Infection Minimum's full runs feed it.
