# PHPUnit

The recommended Tool for the Role Testing in the PHP Pack. It has a minimum runtime of PHP 5.3 (`pack.json`). Code Coverage (`code-coverage.md`) builds on it.

**Security advisories.** A known security advisory in a `require-dev` package never blocks the package's adoption (`README.md`, *`require-dev` security advisories*); a known advisory in the only PHP-compatible PHPUnit line does not block this Stage.

### `phpunit`

- **Purpose:** the project's test runner.
- **Fulfilment check:** the dev dependency is installed and runnable (`phpunit` exits green on the existing tests); an equivalent already present (Pest) fulfils the Stage. The test-directory layout below is not part of this check: a project can be fulfilled with only some of the folders in use. Once `ci-runner` is fulfilled, the Stage additionally needs a CI job that invokes the runner (`vendor/bin/phpunit`, or `vendor/bin/pest` when Pest is the adopted equivalent): a self-wired CI gate, with no separate Stage for the job. With no CI yet, local adoption alone still fulfils it.
- **MR scope:** the dependency and a minimal config; no test rewrites. If `tests/README.md` does not exist yet, create it (*Test layout* below) documenting the full seven-folder convention regardless of what is used yet, but scaffold only the folders, `phpunit.xml.dist` testsuites and `composer.json` `autoload-dev` entries that are relevant to what is in the target repo right now: an empty, never-populated testsuite is noise, not structure. If `tests/README.md` already exists, leave it as it is; adopting the Stage never overwrites it. If `ci-runner` is already fulfilled when this merge request lands, it also wires the runner into CI as a gate.

## A strict configuration

PHPUnit lets a test pass that asserts nothing, prints, triggers a warning or a deprecation, or works only after
another test has run. Three Guardrails Stages turn that red, one after the other, each with the merge request that
repairs what turns red, so that adopting PHPUnit stays light. `test-coverage-floor` waits for the first
(`code-coverage.md`): a test without an assertion still adds coverage. Pest reads the same config and fulfils them
the same way.

- **By the installed version.** A Stage asks only for the switches the installed PHPUnit knows (under Pest, the
  PHPUnit it installs). An upgrade that brings one opens the Stage again, and a small merge request adds it. Each
  switch is set on its own: `failOnAllIssues` may take in more kinds of issue in a later version and turn a green run
  red with no change of the target's, and it is missing in 12.0 and 12.1. A config that already sets it holds the
  switches it stands for.
- **Measure first.** Before a Stage changes the config, the run measures what would turn red, with the command-line
  options: `--fail-on-risky`, `--disallow-test-output`, `--fail-on-warning`, `--fail-on-empty-test-suite` and
  `--order-by=random`; from 10.1 `--fail-on-notice` and `--fail-on-deprecation`. Whether it fits one merge request is
  judged by `../../principles.md`, *A merge request a person can review*, with no fixed count; the plan gives the
  reason. What does not fit is taken in by a rollout (*Rollout*).
- **A Stage is fulfilled** when its switches are in the main config, no rollout config for it exists, and the run is
  green.

### `phpunit-strict-risky`

- **Purpose:** a test that checks nothing, or prints, fails the run.
- **Fulfilment check:** `failOnRisky="true"` (or `failOnAllIssues="true"`, and no `doNotFailOnRisky`),
  `beStrictAboutOutputDuringTests="true"`, and `beStrictAboutTestsThatDoNotTestAnything` not set to `false`.
- **MR scope:** the switches, and the repairs: a test without an assertion gets one that holds what the code does;
  `expectNotToPerformAssertions()` only with a comment above it that says why the test needs none. A test that prints
  catches the output with `expectOutputString()` or `expectOutputRegex()`; only the test's own output goes, production code's is a bug (`../../filing-a-ticket.md`).

### `phpunit-strict-issues`

- **Purpose:** a warning, notice or deprecation that the target's own code triggers fails the run.
- **Fulfilment check:** `failOnWarning="true"`; from 9.6 `failOnEmptyTestSuite="true"`; from 10.1
  `failOnNotice="true"`, `failOnDeprecation="true"` and a `<source>` that names the target's code with
  `restrictNotices="true"`, `restrictWarnings="true"` and, up to 11.0, `restrictDeprecations="true"`, from 11.1
  `ignoreIndirectDeprecations="true"`. The filters keep out what third-party code triggers in third-party code, which
  no merge request of the target can fix. Not `failOnPhpunitDeprecation`: PHPUnit's own deprecations are
  `rector-phpunit-set`'s to remove (`rector.md`), and failing on them would turn every PHPUnit upgrade red.
- **MR scope:** the switches, the `<source>`, and the repairs. From 10.4 an issue the merge request cannot fix, a
  deprecation that only an upgrade of a dependency removes say, goes into PHPUnit's baseline (`<source
  baseline="phpunit-baseline.xml">`, made with `--generate-baseline`), and the merge request names each entry and its
  reason. The baseline only shrinks: it is regenerated by the merge request that removes an entry's cause, never to
  take in a new one. Below 10.4 a switch the merge request cannot meet stays out, and the merge request says which and
  why; the upgrade to 10.4 opens the Stage again.

### `phpunit-random-order`

- **Purpose:** a test that passes only after another has run fails the run; shared state between tests is the most
  common cause of a flaky test.
- **Fulfilment check:** `executionOrder="random"`.
- **MR scope:** the switch, and the repairs of the shared state, each test then building what it needs. Tests that
  declare their order with `#[Depends]` (`@depends` below 10) stay as they are: `resolveDependencies` is on by
  default. `tests/README.md` gains one line on repeating a failed order: the run prints its seed, which
  `--random-order-seed <N>` (from 13.5 `--random-seed <N>`) runs again.

### Rollout

A Stage whose repairs do not fit one merge request is taken in path by path, after PHPMD's pattern (`phpmd.md`,
*Taking in a rule*); its ticket is then worked as a baseline ticket (`../../planning-a-baseline-ticket.md`). The
issues Stage needs none from 10.4: its baseline takes the place.

- **The rollout config**, `phpunit.rollout.xml` by default (the plan or the target may set another name): a second
  PHPUnit config with the main config's settings, the Stage's switches, and as its only test suite the paths already
  repaired. A comment at its top names the Stage. A CI job runs it beside the main config, as a gate.
- **A part** repairs the next paths, the test directories changed least recently first (`git log`), and adds them to
  the rollout config.
- **The last part** would cover every test path: it moves the switches into the main config and deletes the rollout
  config and its CI job.
- **Known by its role, not its name:** a second PHPUnit config that a CI job runs and that sets a Stage's switches the
  main config lacks. Where one exists, that Stage is in rollout and the next run goes on with it; the chain leaves only
  one at a time.

## Test layout

The convention `tests/README.md` documents. A human may adapt it for the target repo, and once they have, their version is the one to follow. Every later run that writes a test reads `tests/README.md` fresh to decide where a new test file belongs; never assume the table below still matches what is written there.

| Folder | For |
|---|---|
| `tests/Unit/` | Classes following PSR-4 |
| `tests/Legacy/` | Functions, classes, or code under test that doesn't follow PSR-4 |
| `tests/Psr0/` | Code under test that follows PSR-0 |
| `tests/Integration/` | Real collaborators together (database, filesystem, multiple units), no test doubles |
| `tests/Functional/` | End-to-end, through the application's real entry points |
| `tests/Fakes/` | Test doubles (fakes, stubs, mocks): support code, not test cases themselves |
| `tests/Fixtures/` | Static test data (sample files, seed data): support code, not test cases themselves |

`Fakes/` and `Fixtures/` never get their own `phpunit.xml.dist` testsuite: nothing in them is a test case, so PHPUnit has nothing to run there.

A characterization test, one that holds what the code does as it stands — a pin, or a test a coverage ticket writes — carries `#[Group('characterization')]` (`@group characterization` below PHPUnit 10, `->group('characterization')` on Pest). It holds what the code does, not what it should do, and the group lets a later change find it and replace it with a test of what the code should do. It carries no size: the test that replaces it gets one. `tests/README.md` says so in one line. Two more groups mark exceptions (`code-coverage.md`, `test-coverage-small`): `adapter` on a medium or large test of an adapter, `intent-unclear` on a characterization test whose class's intent is not on record. `tests/README.md` explains each in one line, added with the first test that carries it.

`autoload-dev` in `composer.json`, one entry per folder actually in use: PSR-4 for `tests/Unit/`, `psr-0` for `tests/Psr0/`, `classmap` for `tests/Legacy/` (it is not autoload-mappable by definition, which is why it is not in `Unit/`). The namespace prefix of `tests/Unit/`: when the Stage `psr-4` (`psr-4.md`) is fulfilled, derive it from the app-source root namespace it declares (root namespace `Acme\Shop\` gives `Acme\Shop\Tests\Unit\`), so the target's namespace has one source. When `psr-4` is not fulfilled yet, derive the prefix from `composer.json`'s own `name` field (`acme/shop` gives `Acme\Shop\Tests\Unit\`).

### Size and scope

The **test scope** is how much code a test checks, and is its folder (above). The **test size** is what it may use, after *Software Engineering at Google*, and is the attribute `#[Small]`, `#[Medium]` or `#[Large]` (`@small` and so on below PHPUnit 10, `->group('small')` on Pest):

- **small:** one process, no I/O: no database, no network, no filesystem, no `sleep`;
- **medium:** one machine, network to localhost only, a database or a browser there;
- **large:** anything beyond.

The two are apart: a test in `tests/Integration/` can be small, one in `tests/Unit/` that opens a file is medium. PHPUnit defines sizes only by time limits; this definition is the suite's, and `tests/README.md` holds it in one line, added with the first size a run sets. Sizes are set by `test-coverage-metadata-strict` and `test-coverage-small` (`code-coverage.md`); PHPUnit spares medium and large tests the check that every class a test runs is named.

## Creating or growing `tests/README.md`

- **Missing entirely:** create it, in any run, not just this Stage's own adoption; a PHPUnit adoption that predates this convention leaves a target without one. Content: the table above in full, plus a one-line note that a folder only gets created once something needs it, and the line on the group `characterization`.
- **Exists:** never regenerated or overwritten by a run; read it fresh each time. A run adds to the file as it stands only the rule a metadata Stage's merge request adds (`code-coverage.md`), the line on the group `characterization` with the first such test it writes, the line on sizes with the first size it sets, and the lines on `adapter` and `intent-unclear` with the first test of each. A folder the file documents but that does not exist on disk yet is created (with its `phpunit.xml.dist` testsuite and `autoload-dev` entry, per the rules above) the first time a test needs it, one folder at a time, not as a bulk sync.
