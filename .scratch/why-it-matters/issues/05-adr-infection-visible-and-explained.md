# ADR: Infection is visible and explained, its minimum stays an open goal

Type: task
Status: done
Source: the grilling of `02-infection-when-minimum-visibility.md`, 2027-01-02

## What to write

A new ADR that amends ADR-0101 (and through it ADR-0086), written first because tickets 03 and 04 cite it.

- **Decision:** the Stage `infection` gets a CI job with no threshold, never red, limited to the classes of the changed
  tests and the changed source; an empty selection warns. A coverage part's merge request names the command and the
  counts. The ticket states the cost, measured in the target, and that the Stage can be declined. Infection stays
  recommended, proposed without a question. A target with the Stage fulfilled and no job gets a new ticket.
- **Considered options:** an Opener again (rejected, as in ADR-0101: the coverage work needs it from its start, and the
  explanation and the way out now meet the surprise); Infection Minimum as part of Infection (rejected for now: the
  experience with the minimum as a Ratchet is being gathered, and a minimum measured on characterization tests holds their
  weakness); a CI job that fails on an empty selection (rejected: no threshold, nothing to fail on); an external dashboard
  (rejected: no service from outside).
- **Open, recorded:** the minimum as the suite's default is decided again after the maintainer's experience with it,
  and whether Covered MSI comes early and MSI late, for which it is still to be seen what Infection mutates without
  `--with-uncovered`. `pest --mutate` gets the same treatment in a later ticket.
- **Consequences:** more CI time in a target, paid for by a run a maintainer can see; a changed fulfilment check
  reopens the Stage in targets that had it.

## Done when

The ADR is in `docs/adr/` with banner and index regenerated (`scripts/adr_index.py`), ADR-0101's status reads *amended*,
no other text changes.

## Comments

## Resolution

ADR-0114 (`docs/adr/0114-infection-is-visible-and-explained.md`) amends ADR-0101; its banner and the index are regenerated. Tickets 03 and 04 are unblocked.
