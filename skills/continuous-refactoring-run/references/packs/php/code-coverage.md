# Code Coverage

The Tool for the Role Test Coverage in the PHP Pack; measured with PHPUnit's own coverage report, PCOV or Xdebug as the driver. The concrete driver is chosen at adoption time and not pinned here. Its Stages are `test-coverage-floor`, then `test-coverage-metadata-required` and `test-coverage-metadata-strict`, which make the coverage count only what a test means to test, `test-coverage-complete`, which raises it to 100 %: untested code is legacy code, and `test-coverage-small`, which asks for a small test of what each class should do.

**Why this order.** It needs `phpunit`: coverage is a report over an existing test suite, and there is nothing to measure before a runner exists. It waits for `phpunit-strict-risky` (`phpunit.md`): a test that asserts nothing still adds coverage, so the floor would start from a number that claims more than the tests check. A Guardrails Stage: workable only once the Safety Net is fulfilled. Adopting it never holds structural work up. The two metadata Stages come after the floor because they change what it measures, and one after the other because PHPUnit has neither a baseline for risky tests nor a switch per test directory: each switch holds for the whole suite at once, so two smaller merge requests are the only way to stage the work. `test-coverage-complete` needs the first metadata Stage alone: 100 % then means every class has a test of its own, and it does not wait for the strict Stage, which not every target can take.

### `test-coverage-floor`

- **Purpose:** measured coverage: a floor that only climbs (the Ratchet below), and per-file numbers. Once fulfilled, the search for structural candidates reads the coverage report's per-file numbers (Clover XML) for the Untested / hard-to-test signal (`../../signals.md`) instead of the generic "read the test suite" heuristic: a file more than 20 percentage points under the current `.coverage-floor` value is this factor's own evidence, not a separate criterion.
- **Fulfilment check:** `phpunit.xml.dist` (or `phpunit.xml`) declares a `<coverage>` report section, and a floor value is committed to the target: `.coverage-floor`, a file containing a single numeric percentage such as `62.5`. An absent or unparseable file counts as no floor set, which keeps the Stage unfulfilled, unless a coverage service the target uses holds the floor (`../../coverage-service.md`). Once `ci-runner` is fulfilled it additionally needs a CI job that invokes the coverage-enabled run (the check looks for the `--coverage` invocation in the CI job files, tolerant of whichever concrete flag the runner uses). It is a self-wired CI gate, the same shape as PHPUnit's; with no CI yet, local adoption alone still fulfils it. The check never looks for "pcov" or "xdebug" by name, only for coverage configured and, once CI exists, enforced.
- **MR scope:** `phpunit.xml.dist`'s `<coverage>` section with Clover XML as report format (the format the search for structural candidates reads back), a coverage driver wired into the local and CI run, the initial `.coverage-floor` value (whatever the very first coverage run measures, never invented) and, once `ci-runner` is fulfilled, a CI step that fails when a fresh run drops below the committed floor and prints the coverage summary in the job's output (`--coverage-text` with `--only-summary-for-coverage-text`, or the runner's own). A driver the target already runs stays; otherwise one with a stable release for the PHP versions the local and CI run use, Xdebug where both have one. Where OPcache runs on the CLI, the coverage run turns its optimizer off (`-d opcache.optimization_level=0`), which moves lines. A reviewer who prefers the other driver can ask for it in review without the Stage being blocked or rejected.

### `test-coverage-metadata-required`

- **Purpose:** every test states what it covers, so a class counts as covered only where a test means to test it, not where a test of another class runs through it. The per-file numbers the search reads then show the classes that have no test of their own.
- **Fulfilment check:** the PHPUnit config sets `requireCoverageMetadata="true"` (`forceCoversAnnotation="true"` up to PHPUnit 9) and lets a risky test fail the run: `failOnRisky="true"` or `failOnAllIssues="true"`, and no `doNotFailOnRisky`. A test without coverage metadata is only marked risky, and a risky test adds nothing to the coverage, so without the failing the switch would lower the coverage silently. The coverage-enabled run is green.
- **MR scope:** the two config settings, and the metadata on every test class, in the form the target's PHPUnit reads and the test file already uses — attributes (`#[CoversClass]`, `#[UsesClass]`) from PHPUnit 10, annotations (`@covers`, `@uses`) below it, Pest's `covers()` on Pest; no file mixes both forms.
  - A unit test covers exactly one class, the one it tests; another class it runs is listed as used, not covered.
  - A class whose coverage came only from the test of another class gets a test of its own, so the floor holds (the Ratchet's exception for a metadata Stage, below, is for where it cannot).
  - An integration or functional test covers the class it enters through.
  - `tests/README.md` gains the rule "a unit test covers exactly one class, the one it tests; everything else it runs it uses", added to the target's file as it stands.
  - Where Infection is fulfilled (`infection.md`), it is run again in full: a mutant is now judged only by the tests that cover its line, so the score can drop, and its minimum follows the same rule as the floor.

### `test-coverage-metadata-strict`

Applies only on PHPUnit 10 or newer, and not on Pest: Pest has no counterpart to `#[UsesClass]`, so a Pest test that runs a collaborator has no way to name it. On PHPUnit 9 the Stage applies once the target moves to PHPUnit 10.

- **Purpose:** every test also names what it runs without covering it, so code a test reaches by accident makes it risky instead of counting as covered. From 13.2 the other side too: a test that names a class it covers and runs no line of it is risky. The upgrade to 13.2 opens the Stage again, as for the strict configuration (`phpunit.md`).
- **Fulfilment check:** the config of `test-coverage-metadata-required`, `beStrictAboutCoverageMetadata="true"` and, from PHPUnit 13.2, `requireCoverageContribution="true"`; a test that uses more than a small test may, a characterization test excepted, is `#[Medium]` or `#[Large]` by what it uses (`phpunit.md`, *Size and scope*) and lists no `#[UsesClass]` or `#[UsesMethod]`; the coverage-enabled run is green. PHPUnit applies this check only in a run that collects coverage, so the coverage floor's CI job is the gate, not the plain test job.
- **MR scope:** the settings; `#[Medium]` or `#[Large]` on every test class but a characterization test that uses a database, the network, the filesystem, the framework's kernel or `sleep`, by what it uses (`phpunit.md`, *Size and scope*), wherever it lives: the folder says how much code a test checks, not what it uses; `#[UsesClass]` (or `#[UsesMethod]`) on every other test, a characterization test too, for the code it runs but does not cover; where a characterization test's list grows long because real infrastructure is behind it, the plan names the dependency-breaking change that is missing. PHPUnit skips this check for medium and large tests, so tests that run real collaborators keep their `#[CoversClass]` and need no list of everything behind it. `tests/README.md` gains the rule "a test lists what it uses unless it is medium or large", added to the target's file as it stands, with the line on sizes. Infection as for `test-coverage-metadata-required`.

### `test-coverage-complete`

- **Purpose:** bring every class under test, so that no code is changed without a test that notices. The floor stops coverage from falling; this Stage makes it rise.
- **Fulfilment check:** `test-coverage-metadata-required` is fulfilled, the Clover report of the coverage-enabled run shows 100 % line coverage over what the configuration measures, and `.coverage-floor` reads `100`. What is not to be measured, generated code say, stands in the config's `<exclude>`, which a human reviews; the suite never sets `@codeCoverageIgnore` or its kin, and names those it finds in the merge request.
- **Its ticket** is "Test Coverage: Complete — cover the remaining classes", a **coverage ticket**: a baseline ticket whose list is the classes under 100 % (`../../planning-a-baseline-ticket.md`, *A coverage ticket*). It stays open across many merge requests, each a part, with no closing reference.
- **A part** is one class, read from the Clover report's per-class numbers; code outside a class, one file. A merge request may raise a class only partly, where all of it would not be reviewable at once.
- **MR scope** of a part: the dependency-breaking changes its tests need, each a commit of its own (*Dependency-breaking*, below); the characterization tests; `.coverage-floor` raised (*The Ratchet*, below).
- **Mutation testing** in a part, where the Role is filled (`infection.md`, `pest-mutate.md`): after its tests, the part mutates its own class alone (`infection src/Checkout.php`, `--filter=` before 0.34; `pest --mutate --class=App\Checkout`), never the whole code. A fault that escaped gets an assertion that holds what the code does. The merge request names the command it ran, the counts of its last run, after the assertions it added, of mutants generated, killed and escaped, and the faults left, each with its reason — equivalent to the code, or one only a restructuring would let a test catch. The counts state what ran, so a maintainer can run the command again; they are no threshold: a part is done at 100 % coverage, and it raises no minimum. Where the Role is open, or the tool does not run locally, the part goes on without it and says so; it never fetches the tool for itself.

### `test-coverage-small`

- **Purpose:** every class has a small test of what it should do, not only a medium or large test or a characterization test.
- **Why it matters:** at 100 % every class is run by some test, but not every class has a test that says what it should do: a large test checks it from far away, a characterization test holds what it does today, bugs included. This Stage gives each class a small test (one process, no database, network or files) of what it should do, and asks you where nobody wrote that down.
- **Fulfilment check:** the coverage-enabled run with `--group small,adapter,intent-unclear` shows 100 % line coverage over what the configuration measures, and the group rules hold (*Group rules*, below). Under `test-coverage-metadata-required` a test counts only for the class it covers, so an `adapter` test brings its own class to 100 % and nothing else. Before the sorting, the group rules alone leave it unfulfilled; the run would select no test.
- **Its ticket** is "Test Coverage: Small — a small test for every class", a **coverage ticket** (`../../planning-a-baseline-ticket.md`, *A coverage ticket*): its list is the classes under 100 % in the run of the fulfilment check, `--group small,adapter,intent-unclear`, and the ticket names that run; a part is one class. Its parts come after the sorting and the adapters. A part's merge request gives that run's line coverage before and after, with what it counts, and how many classes the list still holds. A ticket whose text names another run, `--group small` alone say, gets one comment naming this run and why; its description stays.
- **Sorting by size**, the ticket's first part, with no class. Its merge request gives a size to every test that carries neither a size nor `characterization`. The plan proposes each test class's size from what it, its base classes and its traits use: a database connection, an HTTP client, filesystem functions, the framework's kernel, `sleep`. In doubt, medium. It adds a CI job that runs `--group small` with no database and no network to reach; a test that fails there is not small. The job stays as a gate. It adds the line on sizes to `tests/README.md` (`phpunit.md`). It is done when every test carries a size or `characterization` and the job is green; the merge request names the sizes that needed a reason. Where `#[Small]` on many tests that use nothing is one pattern a reviewer checks at once, sizes that each need a reason are not (`../../principles.md`, *A merge request a person can review*): the sorting is then cut by folder. The target's own tests, every test without `characterization`, count as tests of what the code should do: they are sorted, never marked `characterization`.
- **The adapters**, the ticket's second part, with no class, once the sorting has merged. Its merge request gives the group `adapter` to the medium or large test of each adapter (*An adapter*, below), with its reason and the comment beside it, and files the extraction tickets; it writes no test, and is cut by folder like the sorting. An adapter with no medium or large test stays on the list, and its own part writes one. Done once its merge request has merged; where the plan finds no adapter, a comment on the ticket says "Adapters: none found" and no merge request opens. The list is read again after it. An adapter that comes later gets its group in its own part.
- **MR scope** of a part: here a test is a test method. Small tests of what the class should do, where that is on record: docs, a ticket, an ADR, an interface or a standard it implements, a name that allows one reading. A characterization test of the class is deleted where the new tests hold all it held; otherwise it stays. A medium or large test of the target stays beside the new small one: it checks the interplay. Dependency-breaking and mutation testing as for `test-coverage-complete`.
  - **Intent not on record:** the merge request asks the human, one question for the class, not an *Open question* on the ticket: the part goes on. The characterization tests whose intent is open get the group `intent-unclear` on the method, with a comment beside it: the question, and "remove this group once the intent is written down". An answer in the review is reworked into small tests. Once a human writes the intent down and removes the group, the class falls under 100 % again and a later part replaces the tests. A characterization test that holds an apparent bug: the bug is filed as for `test-coverage-complete`.
  - **An adapter**, in the sense of ports and adapters, driven (a repository, an HTTP client) or driving (a controller, a command), where a small test with doubles would check only the doubles: its medium or large test gets the group `adapter`; the plan gives the reason, and a comment beside the group says it for the reviewer. Logic of its own in an adapter (mapping, validation, error handling) gets a ticket proposing its extraction, filed as `../../filing-a-ticket.md` says for a proposal without a Stage, with the signal *Untested or hard to test*; the merge request names it.

#### Group rules

Read from `--list-tests-xml`, which lists every test with its groups, its size among them (a `groups` attribute per test up to PHPUnit 10.5, a `<groups>` block from 11):

- every test has exactly one of `small`, `medium`, `large` and `characterization`;
- `adapter` only with `medium` or `large`;
- `intent-unclear` only with `characterization`.

A test that breaks one leaves the Stage unfulfilled. Coverage is measured by a real run: `--list-tests` ignores `--group` on PHPUnit 10.5. The forms are those of sizes (`phpunit.md`); on Pest, per folder in `Pest.php` where it fits.

## The Ratchet: a floor that only climbs

`.coverage-floor` starts at whatever the target's first real coverage run measures and only ever rises from there, through an ordinary human-reviewed commit, never a value the CI writes back by itself even when a run exceeds it. Where a coverage service holds the floor there is no such file, and `../../coverage-service.md` says what takes its place.

**Every merge request raises it.** Where the local coverage-enabled run on the branch's last commit (`../../implement-point.md`, step 4) measures more than `.coverage-floor`, the branch gets one more commit that sets the file to the value measured, rounded down to the decimals the file holds (`49.70` stays at two): whatever the ticket's kind, a structural one too (`../../implement-point.md`, step 4). The value comes from exactly one coverage run on that commit, green, and from the report that run wrote: a report older than the run, or one of two runs at once on the same test database, measures nothing. Where that run did not run locally, the floor stays and the merge request says so. Infection's minimums are not raised this way; they keep their own Ratchet (`infection.md`).

**Two exceptions.** A metadata Stage changes what is measured: coverage a class got only from the test of another class is no longer counted. Its merge request writes the missing tests so the floor holds. Where they do not fit into one reviewable merge request, the floor is measured again with the Stage's settings and set to that value, once. That is a decision of the plan (`../../design-point.md`), asked where the run asks; the merge request names the old and the new value and the classes left without a test of their own. They need no ticket: the per-file numbers show them to the search for structural candidates. Infection's `minMsi` and `minCoveredMsi` follow the same rule in the same merge request.

A merge request that changes the coverage driver or the PHP version the coverage run uses can move the value with no test lost: drivers count differently, and which line PHP gives an instruction to can change with each version. It measures the floor again and sets it to that value, lower too, and names the old and the new value.

## Working under the metadata Stages

The rules are the target's `tests/README.md`; this is what they mean for a change.

- A new class gets a test of its own that covers it.
- After an extract or a move, the unit tests that now run the new class without covering it list it as used. That is the metadata following the code, not a weaker check: the test's assertions stay as they are. A medium or large test lists nothing: it keeps its `#[CoversClass]` alone.
- A fake that extends a production class runs that class's code; the unit test that uses it lists the class as used.
- A test that covers the new class too, besides its own, is wrong under the rule; the new class's own test covers it.

## Dependency-breaking

The changes a coverage ticket draws on (`test-coverage-complete`, above), after Michael Feathers' *Working Effectively
with Legacy Code*: small changes that keep behaviour and give a test a way in. The
catalogue names the common ones; a change like them, kept by the same rules, is as good. Each is one commit, made
before the test that needs it, named in the merge request with that test. A `final` class stays `final`:
where a test would extend it, Extract Interface comes first.

A coverage ticket brings code under test; it does not reshape it. How a test gets in is the plan's choice: real
collaborators, the test database, the application's kernel, as the project's own tests do. Production code
changes only by small steps like these, kept by the rules below; anything larger waits for a ticket of its own.

### The catalogue

| Change | Where it helps | In PHP |
| --- | --- | --- |
| **Parameterize Constructor** | the class creates a collaborator with `new` | a new last parameter, nullable, defaulting to what the code created before: `?Mailer $mailer = null`, then `$this->mailer = $mailer ?? new Mailer()` |
| **Parameterize Method** | one method creates or fetches what it works on | as above, on the method |
| **Extract Interface** | a test needs a fake of a class it cannot build | an interface with the methods the callers use; the class implements it; a parameter's type moves to it only where every caller already passes the class |
| **Extract and Override Call** | one call reaches out: the clock, the network, a static | the call moves into a `protected` method of its own; the test overrides it in a subclass |
| **Subclass and Override Method** | a method does too much for the test to set up | the test subclass overrides it; a `private` method it needs becomes `protected` |
| **Encapsulate Global References** | the code reads `global`, `$GLOBALS` or a superglobal | the reads move into one `protected` method that returns the value |
| **Replace Global Reference with Getter** | as above, read in many places of one class | each read calls that getter |
| **Introduce Static Setter** | a singleton the test cannot replace | a static setter marked for tests alone, beside `getInstance()`; for singletons only |

Where a test needs a fake of third-party code, the interface is ours, named for what our code needs, and a thin adapter
implements it by calling the library. The adapter follows the library: its test is a medium test against the
real library, not a double of it.

### What keeps them safe

There is no test yet to notice a mistake, so the change is kept small enough to see it is safe:

- **Preserve Signatures.** Every public signature stays callable as before: a new parameter is the last and has a
  default, no parameter is removed or reordered, no return type changes. Where the code does change visibility,
  only `private` to `protected`.
- **One mechanical step.** Copy, paste, rename by tool where one does it (Rector, an IDE refactoring); no logic is
  typed anew and none is tidied on the way.
- **Lean on the Compiler.** PHPStan at the level in force stays green over the changed files, and `php -l` on the
  PHP floor passes.
- **The existing tests** stay green, and the Roave BC check where it is adopted (`roave-bc-check.md`).

### Beyond such changes

A stretch no test reaches, as the code stands or with such changes — a split, more than one step in one place would
be needed — is not reshaped by the coverage ticket. Its lines stay uncovered, and a
structural ticket for it is filed with the signal **Untested or hard to test** (`../../signals.md`) and named as the
part's blocker (`../../planning-a-baseline-ticket.md`, *A coverage ticket*).

Where the line runs:

- **The same change at many places is in.** A static call read in five methods takes Extract and Override Call
  five times, one commit per method; "more than one step in one place" means two such changes stacked
  on the same lines, an interface extracted so a parameter can take it, say.
- **A value the test cannot build is out.** A change opens a way in only where the test can hand over what goes
  through it: a fake, a stub, a plain value. Where only the running framework can make it — its kernel, its
  request, its container — the change opens nothing; a test that runs the framework may still reach the class.
