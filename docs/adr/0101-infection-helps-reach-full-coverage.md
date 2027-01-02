# Infection helps reach full coverage; its minimum score is on request

> Amends [ADR-0086](0086-tools-on-request.md): Infection is recommended, and the minimum score is a Tool on request
> of its own, with no Opener.
> Amends [ADR-0100](0100-the-suite-raises-test-coverage-to-100-percent.md): a coverage ticket's part judges its tests
> by mutation testing where the target has it.
> Amended by [ADR-0114](0114-infection-is-visible-and-explained.md): its Stage gets a CI job with no threshold, a part's
> merge request names the command and counts, the ticket states the cost.

A coverage ticket writes many characterization tests, and coverage counts what runs, not what is checked: a test
without an assertion reaches 100 %. Infection was on request for lack of experience with it; the maintainer has
that experience now for mutation testing as a check of new tests, and none yet for a minimum score as a Ratchet.

## Decision

- **Infection is recommended**, from the first coverage metadata Stage on, and comes before `coverage-complete`,
  which does not wait for it. Its Stage brings the dependency and a config: no minimum, no CI job, no full run.
- **A part of a coverage ticket mutates its own class** after its tests, kills what escaped with assertions that
  hold what the code does, and names the faults left with their reason. No score and no threshold: a part is done
  at 100 % coverage, as before. Without the tool, or where it does not run locally, the part goes on and says so.
- **Infection Minimum** is a Tool on request with a Role of its own, Mutation Score: the minimums from a full run,
  the CI gate over the diff, the Ratchet, the full Housekeeping run, and the escaped-fault log as evidence for the
  signal *Untested or hard to test*. No Opener: proposed only when a human asks.
- **Pest's mutation testing** keeps filling the Role Mutation Testing and no longer needs a minimum.

## Considered Options

- **Keep Infection on request with a second Opener at the first coverage part.** Rejected: it asks a question for a
  tool the coverage work needs from its start.
- **Drop the minimum and the Ratchet.** Rejected: the maintainer wants to set them up on targets to gain experience.
- **A minimum per part.** Rejected: a part is about coverage; a score would read as a second criterion.

## Consequences

- A target on its way to full coverage gets one more Guardrails ticket before the coverage ticket.
- The signal loses the escaped-fault evidence on targets without Infection Minimum.
- Mutation testing beyond coverage parts, for every merge request that writes tests, is left for later.
