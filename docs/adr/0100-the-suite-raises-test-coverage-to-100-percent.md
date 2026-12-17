# The suite raises test coverage to 100 %

> Amended by [ADR-0105](0105-small-tests-for-every-class.md): after 100 %, a Stage measures the small tests alone.

> Amended by [ADR-0104](0104-the-coverage-stages-take-the-test-coverage-prefix.md): the slug is `test-coverage-complete`.

> Amends [ADR-0099](0099-every-ticket-of-the-suite-carries-the-candidate-mark.md): a bug the suite finds is filed
> without the **Candidate** mark.
> Amended by [ADR-0101](0101-infection-helps-reach-full-coverage.md): a part judges its tests by mutation testing.

Untested code is legacy code. The suite measured coverage, but nothing raised it: the coverage floor only kept it from
falling, and no step wrote the commit that would lift the floor. The untested signal counted a file only far under the
floor, a proposal had to be a reshape, and a slice that lowered reader load nowhere was taken off. On a legacy target
at 50 % coverage, with the floor in place, a run found nothing more to do.

## Decision

- **A Stage that asks for 100 %** (PHP: `coverage-complete`), after the first metadata Stage, so a class counts only
  where a test means to test it. Line coverage, over what the configuration measures; what is not measured stands in
  its `<exclude>`, which a human reviews. The suite never sets an ignore annotation.
- **Its ticket is a coverage ticket**, a baseline ticket whose list is the classes under 100 %. A part is one class,
  hot spots first; it is done when measured done. A merge request may raise a class partly, to stay reviewable:
  production code changes stay small, tests alone may run longer.
- **Characterization tests**, after Feathers: they hold what the code does, also where it looks wrong. Small tests as a
  rule, medium or large with a reason; a snapshot where the output is large.
- **Dependency-breaking changes** from a fixed catalogue, each a commit before the test that needs it, kept safe by
  preserved signatures, one mechanical step, static analysis and the existing tests. In the review such a change
  stands because a test needs it, not by reader load. A problem only noted does not get solved; the gain shows in the
  same merge request.
- **What the catalogue cannot open** gets a structural ticket, marked, with the signal *Untested or hard to test*, as
  the part's blocker. With only blocked parts left, the ticket is blocked: Guardrails stalls, Investigation takes over.
  An open architecture decision is asked at the plan.
- **A bug is the human's.** The suite files it without the **Candidate** mark, so no run picks it up, and links it.
- **Every merge request raises the floor** where the coverage run measured more, to the value measured, whatever the
  ticket's kind.

## Considered Options

- **A Track of its own for tests.** Rejected: the work belongs to the Tool that measures it, and the baseline
  ticket's mechanics already carry a list worked in parts.
- **Proposals in Investigation that only add tests.** Rejected: they would need an exception to the reader-load
  review, and the run would weigh them against reshapes.
- **File the untestable code as a blocker without changing it.** Rejected for the catalogue's cases: a noted problem
  does not explain the reshape it asks for; a small change whose test is in the same merge request does.
- **Let the suite fix bugs whose right behaviour is unambiguous.** Deferred: it takes the suite beyond refactoring.
- **Branch coverage.** Deferred: PCOV measures lines alone, and mutation testing finds what lines miss.

## Consequences

- Guardrails holds Investigation back until 100 % or until only blocked classes are left.
- A target with the metadata Stage gets a long-running ticket that writes tests.
- A bug ticket the suite files is not worked by the suite, even when a human marks it; that stays open.
