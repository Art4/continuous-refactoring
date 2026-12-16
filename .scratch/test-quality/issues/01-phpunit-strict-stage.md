# 01 — A strict PHPUnit configuration, as a ladder of three Stages

Type: task
Status: ready-for-agent
Blocked by: —

PHPUnit lets a test without an assertion, a test that prints, a warning, a deprecation and shared state between tests
pass. A run stays green while the tests check less than they seem to, and `coverage-complete` counts the lines such a
test runs. Adopting PHPUnit stays light (`packs/php/phpunit.md`); the strictness comes after it, in Stages of their
own whose merge requests repair the tests the switches turn red. Source: the phpunit.expert analysis and a comparison
of `phpunit.xsd` from 8.5 to 13.5 and `main`, in the hub. Settled in a grilling round with the maintainer, 2026-12-16.

## Decisions

**Three Stages of the Tool `phpunit`**, in `phpunit.md`, Recommended like `phpunit`; no new Tool, no new Role. A
chain: each requires the one before, the first requires `phpunit`. In the backlog after `phpunit`, before
`coverage-floor`.

1. **`phpunit-strict-risky`**
   - Switches: `failOnRisky`, `beStrictAboutOutputDuringTests`; `beStrictAboutTestsThatDoNotTestAnything` not set
     to `false` (its default is `true`).
   - Repair: a test without an assertion gets a real one; `expectNotToPerformAssertions()` only with a comment
     giving the reason. A test that prints catches it (`expectOutputString`, `expectOutputRegex`) or stops printing.
   - `coverage-floor` waits for it (`waits_for`): a test without an assertion still adds coverage.
2. **`phpunit-strict-issues`**
   - Switches: `failOnWarning`; `failOnEmptyTestSuite` (from 9.6); `failOnNotice` and `failOnDeprecation`
     (from 10.1).
   - Only what the target's own code triggers counts: a `<source>` naming its code, with `restrictNotices` and
     `restrictWarnings`, and `restrictDeprecations` (10.1–11.0) or `ignoreIndirectDeprecations` (from 11.1).
     `failOnDeprecation` and these filters came together in 10.1, so there is no version with one and not the other.
   - Not `failOnPhpunitDeprecation`: PHPUnit's own deprecations are `rector-phpunit-set`'s work on an upgrade.
   - From 10.4 an issue the merge request cannot fix goes into PHPUnit's baseline (`<source baseline="…">`), which
     only shrinks, like a Ratchet. Below 10.4 the Stage leaves out a switch it cannot meet and says so.
3. **`phpunit-random-order`**
   - Switch: `executionOrder="random"`. The merge request repairs the shared state between tests.
   - `tests/README.md` gets a line on repeating a run: the seed from the output, with `--random-order-seed <N>`, from
     13.5 `--random-seed <N>`. `#[Depends]` stays safe: `resolveDependencies` is `true` by default.

**Single switches, not `failOnAllIssues`.** It is missing in 12.0–12.1 and may take in new kinds of issue in a later
version, turning a green run red with no change of the target's. A config that already sets it fulfils the switches it
stands for.

**The check follows the installed version.** A Stage asks only for the switches the installed PHPUnit knows (under Pest,
the PHPUnit it installs). After an upgrade that brings a switch, or brings 10.4's baseline, the Stage is open again and a
small merge request adds it.

**Measure first.** Before a Stage changes the config, the run measures what would turn red with the command-line options
(`--fail-on-risky`, `--disallow-test-output`, `--fail-on-warning`, `--fail-on-empty-test-suite`, `--order-by=random`
from 9.6; `--fail-on-notice`, `--fail-on-deprecation` from 10.1).

**A rollout where a Stage does not fit one merge request**, judged by a merge request a person can review, no fixed
count; the merge request gives its reason. No Stages of its own, after the pattern of `phpmd-rollout`:
- a second PHPUnit config, `phpunit.rollout.xml` by default (the plan or the target may set another name): the main
  config's settings, the Stage's switches, and as test suite only the paths already repaired. A comment in it names the
  Stage. A CI job runs it beside the main config as a gate;
- each next merge request repairs a part and adds its paths;
- the last one moves the switches into the main config and deletes the file;
- the file is known by its role, not its name: a second PHPUnit config a CI job runs, setting switches of a Stage the
  main config lacks. Where it exists the Stage is in rollout; the next run goes on with it. The chain allows one at a
  time;
- for `phpunit-strict-issues` from 10.4 the baseline takes this place.

**A Stage is fulfilled** when its switches are in the main config, no rollout config for it exists, and the run is green.

**Pest** reads the same `phpunit.xml` and fulfils the Stages with the same switches, no rules of its own.

**In the same merge request:** `requireCoverageContribution` (from 13.2) joins `coverage-metadata-strict`: a test that
declares a target and runs no line of it is risky, the other side of `beStrictAboutCoverageMetadata`.

**Left out for now:**
- `beStrictAboutChangesToGlobalState`: needs `backupGlobals`, costs run time.
- `enforceTimeLimit`: time limits by test size are a topic of their own.
- `requireSealedMockObjects` (from 13.0): would rebuild many tests.
- `warnWhenPhpIsNotConfiguredForDevelopment` (from 13.3): about the environment, not the code.
- `failOnSkipped` and `failOnIncomplete`: a test skipped for a missing extension is legitimate.

## Done when

- The three Stages are in `pack.json` and `phpunit.md`. `coverage-floor` waits for `phpunit-strict-risky`.
- `coverage-metadata-strict` asks for `requireCoverageContribution` from 13.2.
- An ADR records the ladder, the check by version, the rollout and the baseline. The ADRs it amends carry banners.
- The docs, the glossary where a term is new, and `docs/tooling/*` are in sync. The tests in `scripts/` are updated.
- A new scenario covers the risky Stage, its measurement and a rollout. It is written now and played later.
