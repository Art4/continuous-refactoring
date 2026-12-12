# coverage-complete

**Status:** open — designed with the maintainer on 2026-12-12 in three grilling rounds (Q1–Q27); 01 is this PR, 02–04
are for later

"Untested code is legacy code" (Sebastian Bergmann). The suite measured coverage but never raised it: on a legacy
target at 50 % with `coverage-floor` fulfilled, a run found nothing more to do. The untested signal only counts a
file 20 points under the floor, a proposal has to be a reshape, a slice that lowers reader load nowhere is taken
off, and no Stage asks for more than the floor. `.coverage-floor` only rises "by a normal commit" that no step of
the suite writes.

## Decisions

- **Q1** A new Stage of the Tool Test Coverage Floor, `coverage-complete`, fulfilled at 100 %. Its ticket is worked
  in parts, like a baseline ticket. Guardrails.
- **Q2** 100 % of what the configuration measures. What is not measured stands in the PHPUnit config's `<exclude>`,
  reviewed by a human. The suite never sets `@codeCoverageIgnore` or its kin; those it finds it names.
- **Q3** Line coverage. Branch coverage is not part of this.
- **Q4** Every merge request after which the coverage-enabled run measures above `.coverage-floor` raises it, in
  its own commit, to the measured value rounded down to one decimal. Structural tickets too.
- **Q5** A pin that holds only internals is still removed; the coverage ticket's tests are written to be kept.
- **Q6** Guardrails may hold Investigation back until 100 %, as baselines do. Where 100 % cannot be reached (Q13),
  Guardrails stalls and Investigation takes over.
- **Q7** `requires: coverage-metadata-required`: a class counts only where a test means to test it.
- **Q8** A part is a class; code outside a class, a file. A merge request may raise a class only partly.
- **Q9** Order: hot spots from `git log` first; a tie, the most uncovered lines.
- **Q10** The new tests are characterization tests (Feathers): they hold the behaviour as it is, also where it looks
  like a bug. Bugs are noted, not fixed.
- **Q11** Small (unit) tests are the norm; medium or large where a class only runs with real collaborators, with the
  reason in the merge request.
- **Q12** Dependency-breaking: small changes that keep behaviour, from a fixed catalogue after Feathers, each a
  commit before the test that needs it. Noted problems do not solve the problem; the gain is seen in the same
  merge request.
- **Q13** What stays uncovered even with the catalogue gets a structural ticket with the Candidate mark and the
  signal "hard to test", named as the part's blocker. When only blocked parts are left, the ticket is blocked and
  Guardrails has nothing; Investigation works the blockers. A merged blocker frees the part.
- **Q14** A part is done when it is measured done: its class at 100 %, or the rest blocked. Reviewability decides
  the cut.
- **Q15** A ticket kind of its own, the coverage ticket: planned like a baseline ticket, built in a section of its
  own, no pin and no one fact.
- **Q16** The catalogue: Parameterize Constructor or Method with a default that keeps the old behaviour, Extract
  Interface, Extract and Override Call, Subclass and Override Method, Encapsulate Global References, Replace Global
  Reference with Getter, Introduce Static Setter for singletons alone. Kept safe by Preserve Signatures and Lean on
  the Compiler: public signatures stay callable as before, a mechanical step, PHPStan green at its level, the
  existing tests green; the BC check where it is adopted. Not in the catalogue → a structural ticket (Q13). In
  `packs/php/dependency-breaking.md`.
- **Q17** In the review, a dependency-breaking change stands when a test of the same merge request needs it; one no
  test uses is taken off.
- **Q18** Approval tests (golden master) are an allowed form of characterization test. Further kinds go to 02.
- **Q19** Slug `coverage-complete`, Name "Test Coverage: Complete". Fulfilled: the Clover report shows 100 % line
  coverage and `.coverage-floor` reads `100`.
- **Q20** No line count decides reviewability. A diff that changes only tests may be larger: it shows that
  production code does not change. Changes to production code stay small. A merge request that raises a class
  partly names the lines left open.
- **Q21** A bug is filed as a ticket without the Candidate mark, for the human: a named exception to ADR-0099. The
  merge request links it.
- **Q22** Infection's minimums are not raised by a coverage merge request.
- **Q23** Core: the ticket kind, the part rule, the review exception, characterization tests, bugs. PHP Pack: the
  Stage, the catalogue, Clover as the source of the list.
- **Q24** Three scenarios: the legacy target at 50 %; a part with a dependency-breaking change, a bug and the
  Ratchet; Guardrails stalls and Investigation takes over. An ADR, a changelog fragment, the docs.
- **Q25** The suite does not fix bugs. A human who marks a bug ticket opts it in, but for now the run still ends at
  "no refactoring" (Q27). → 03
- **Q26** Every hard-to-test blocker carries the mark; where an architecture decision is open, the plan asks
  through *Open questions*. → 04 for two levels.
- **Q27** The rule for a bug ticket a human marked is not part of this. → 03

## Tickets

- `issues/01-coverage-complete-stage.md` — the Stage, the coverage ticket, the catalogue, the Ratchet for all
- `issues/02-further-test-kinds.md` — contract, property-based, architecture and smoke tests
- `issues/03-the-suite-fixes-unambiguous-bugs.md` — fixing bugs whose right behaviour is unambiguous; a bug ticket a
  human marked
- `issues/04-hard-to-test-blockers-in-two-levels.md` — local reshape for Investigation, architecture decision for the
  human
