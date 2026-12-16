# 06 — Where small tests are missing: the Stage `test-coverage-small`

Type: task
Status: ready-for-agent
Blocked by: `07-test-coverage-slugs.md`

`test-coverage-complete` brings every class to 100 % line coverage, whatever test covers it. A class covered only by a
medium or large test, or only by characterization tests, counts as done although no small test checks what it should
do: a large test points at a failure vaguely, and a characterization test holds what the code does, its faults
included. Source: notes from a training with Sebastian Bergmann (split the tests by size, find what has no small
test, add small tests there) and a discussion there on marking the tests an agent wrote. Settled in a grilling round
with the maintainer, 2026-12-16 (notes in the hub, `small-tests-grilling.md`).

## Decisions

### Size and scope are two dimensions

After *Software Engineering at Google* (ch. 11):

- **Size** is what a test may use, and is the PHPUnit attribute: `#[Small]` one process, no I/O, no database, no
  network, no filesystem, no `sleep`; `#[Medium]` one machine, network to localhost only (a database or a browser
  there); `#[Large]` anything beyond.
- **Scope** is how much code a test checks, and is the folder: `tests/Unit/`, `tests/Integration/`,
  `tests/Functional/`. Not an attribute.
- Every test carries **either** a size **or** the group `characterization`, never both. A characterization test is a
  test not yet sorted: the test that replaces it gets a size.
- PHPUnit itself defines sizes only by time limits; the suite's definition is its own and is written into the target's
  `tests/README.md` in one line.
- `test-coverage-metadata-strict` changes accordingly: it sets the size by the resources a test uses (as below), no
  longer `#[Medium]` for every integration test and `#[Large]` for every functional test.

### The Stage

- **`test-coverage-small`**, Name "Test Coverage: Small", in the Tool for the Role Test Coverage, Guardrails,
  recommended, requires `test-coverage-complete`. It does not require `test-coverage-metadata-strict`, so it applies
  on PHPUnit 9 and on Pest too.
- **Its ticket**, "Test Coverage: Small — a small test for every class", is a coverage ticket: its list is the classes
  under 100 % in the run below, a part is one class.
- **Fulfilment check:** the coverage run with `--group small,adapter,intent-unclear` shows 100 % line coverage over
  what the configuration measures, and the group rules hold (*Group rules*). Under `requireCoverageMetadata` a test
  counts only for the class it covers, so an `adapter` test brings its own class to 100 % and nothing else.

### Sorting the tests by size

- **The first merge request** sorts every test that carries neither a size nor `characterization`: unit tests and
  the rest by what they use. The plan proposes each test class's size statically, from what it, its base classes and
  its traits use (a database connection, an HTTP client, filesystem functions, the framework's kernel, `sleep`). In
  doubt, medium: a test wrongly medium costs only a missing tick, a test wrongly small falsifies the measurement.
- **A CI job proves it:** `--group small` runs with no database and no network; a test that fails there is not small.
  The job stays as the guard.
- **Too big for one merge request** means a commit a reviewer can no longer check by one pattern
  (`principles.md`): `#[Small]` on many unit tests that use nothing is one pattern; sizes that need a reason per class
  cost much. Then the work is cut by folder.
- Forms: `#[Small]` etc. from PHPUnit 10, `@small` etc. below it, `->group('small')` on Pest, per folder in
  `Pest.php` where it fits.
- **The target's own tests**, every test without `characterization`, are taken as tests of what the code should do.
  They are only sorted by size; the suite never marks them `characterization`.

### Exceptions, as groups

- **`adapter`**, on a medium or large test only: the test of an adapter in the sense of ports and adapters, driven
  (a repository, an HTTP client) or driving (a controller, a command), where a small test with doubles would check only
  the doubles. The plan gives the reason for each one; a comment beside the group says it for the reviewer. An adapter
  with logic of its own (mapping, validation, error handling) gets that logic proposed for extraction, so the adapter
  stays a humble object.
- **`intent-unclear`**, on a characterization test only: what the code should do is not on record (below). Set after
  the merge request has asked the human; the open question stands in a comment beside it. When the human answers, the
  group goes, and a later part replaces the test.
- `tests/README.md` explains both groups in one line each.

### Characterization tests

- A part replaces a class's characterization tests with small tests of what the code should do **only where that is
  on record**: docs, a ticket, an ADR, an interface or a standard it implements, a name that allows one reading. The
  characterization test is deleted when the new tests hold everything it held; otherwise it stays.
- Where the intent is not on record, the merge request asks the human, for the whole class, and the test gets
  `intent-unclear`. A characterization test that holds an apparent bug follows `03-the-suite-fixes-unambiguous-bugs.md`.
- Characterization tests carry no size. Under `test-coverage-metadata-strict` they list what they use with
  `#[UsesClass]`, as small tests do; where that list would be long because real infrastructure is behind it, the plan
  names the missing dependency-breaking.
- A new small test does not replace an existing medium or large test of the target: that one checks the interplay and
  stays.

### Group rules

Checked deterministically from `--list-tests-xml`, which lists every test's groups, its size among them (PHPUnit 10.5:
a `groups` attribute per test; from 11: a `<groups>` block): every test has exactly one of size or `characterization`;
`adapter` only with `medium` or `large`; `intent-unclear` only with `characterization`. A test that breaks one leaves
the Stage unfulfilled. Measured with real runs, not with `--list-tests`, which ignores `--group` on PHPUnit 10.5.

## Where

- `pack.json`, `packs/php/test-coverage.md` (the Stage, and `test-coverage-metadata-strict` sizing by resources),
  `packs/php/phpunit.md` (folders are scope; `characterization` carries no size; the two groups),
  `planning-a-baseline-ticket.md` (*A coverage ticket*), the glossary (*test size*, *test scope*, the groups).
- ADR, FAQ ("Why does the suite want small tests when coverage is already 100 %?"), known limitations where they
  apply, README and `docs/playbooks/tracks.md`, a scenario, changelog fragment, tests.

## Out of scope

Enforcing sizes by PHPUnit's time limits (`enforceTimeLimit`, needs pcntl): no experience with it yet; an idea in the
hub. Further kinds of tests: `02-further-test-kinds.md`.
