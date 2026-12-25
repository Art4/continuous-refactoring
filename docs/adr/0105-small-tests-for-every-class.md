# Small tests for every class: size by resources, scope by folder

> Amended by [ADR-0107](0107-the-small-tests-ticket-tags-the-adapters-second.md): after the sorting, a second part gives
> the adapters their group, and the ticket's list names the run of the fulfilment check.

> Amends [ADR-0090](0090-coverage-metadata-stages.md): the strict metadata Stage sets a test's size by what it uses,
> not by its folder.

> Amends [ADR-0100](0100-the-suite-raises-test-coverage-to-100-percent.md): after 100 %, a Stage measures the small
> tests alone.

At 100 % line coverage a class counts as done whatever test covers it. A class reached only by a medium or large test,
or only by characterization tests the suite wrote, has no test that says fast and at the place what it should do: a
large test points at a failure vaguely, and a characterization test holds the code's faults as well as its behaviour.
The PHP Pack also tied size to folder: `tests/Integration/` was medium, `tests/Functional/` large.

## Decision

- **Size and scope are two dimensions**, after *Software Engineering at Google*. Size is what a test may use and is
  PHPUnit's size attribute: small, one process with no I/O; medium, one machine, network to localhost only; large,
  anything beyond. Scope is how much code a test checks and is the folder. `test-coverage-metadata-strict` sets sizes
  by what a test uses.
- **Every test carries either a size or the group `characterization`.** A characterization test is a test not yet
  sorted; the test that replaces it gets a size. The target's own tests count as tests of what the code should do.
- **A Stage `test-coverage-small`**, "Test Coverage: Small", Guardrails, recommended, requires
  `test-coverage-complete` and not the strict Stage. Fulfilled when the coverage run over the groups `small`,
  `adapter` and `intent-unclear` shows 100 % and the group rules, read from `--list-tests-xml`, hold. Its ticket is a
  coverage ticket; its first merge request sorts the tests by size, proposed statically and proved by a CI job that
  runs the small tests with no database or network, medium in doubt.
- **Two exceptions, as groups.** `adapter` on the medium or large test of an adapter, where a small test with doubles
  would check only the doubles. `intent-unclear` on a characterization test whose class's intent is not on record,
  after the merge request asked the human, set per test method, with the question in a comment beside it. The
  answer comes back through the code: once a human writes the intent down and removes the group, the class falls
  under 100 % and a later part replaces the tests.
- **A characterization test is replaced only where the intent is on record**: docs, a ticket, an ADR, an interface or
  standard implemented, a name with one reading, one test method at a time. A small test never replaces the
  target's medium or large test.

## Considered Options

- **Size from the folder.** Rejected: an integration test can be small and a unit test can open a file; the folder
  says how much code a test checks, not what it uses.
- **Exceptions as comments.** Rejected: a comment is searched, not parsed; a group is read deterministically.
- **Sizes enforced by PHPUnit's time limits** (`enforceTimeLimit`). Not now: it needs pcntl and no experience with it
  stands behind it.
- **Small tests written from what the code does.** Rejected: that is a second characterization test; without the
  intent on record, the human is asked.

## Consequences

- A class whose code only an adapter test reaches counts through that test, under coverage metadata for its own class
  alone.
- Where nobody records the intent, classes stay `intent-unclear` and the Stage is fulfilled with them; the open
  questions stand in the code.
