# A strict PHPUnit configuration in three Stages

> Amends [ADR-0044](0044-coverage-floor-node.md): the coverage floor waits for the Stage that fails a test without an
> assertion.
> Amends [ADR-0090](0090-coverage-metadata-stages.md): `coverage-metadata-strict` asks for `requireCoverageContribution`
> from PHPUnit 13.2, the option it left for later.

PHPUnit lets a test pass that asserts nothing, prints, triggers a warning or a deprecation, or works only after another
test has run. A test without an assertion still adds coverage, so the floor and `coverage-complete` count lines that no
test checks. Adopting PHPUnit was kept light on purpose: a dependency and a minimal config, no test rewrites. The
switches that close these gaps came in over many PHPUnit versions, from 8.5 to 13.3, and some were missing again for a
while (`failOnAllIssues` in 12.0 and 12.1).

## Decision

- **Three Guardrails Stages of the Tool PHPUnit**, a chain after `phpunit` and before the coverage floor in the
  backlog: `phpunit-strict-risky` (tests that assert nothing or print), `phpunit-strict-issues` (warnings, notices,
  deprecations the target's own code triggers), `phpunit-random-order` (shared state between tests). Each merge
  request repairs what its switches turn red. The Tool's slug becomes `phpunit-runner`; the Stage `phpunit` keeps its
  own.
- **The coverage floor waits for `phpunit-strict-risky`.**
- **Single switches, checked by the installed version.** A Stage asks only for the switches the installed PHPUnit
  knows; an upgrade that brings one opens it again. `failOnAllIssues` is not set by the suite: it may take in new kinds
  of issue with an upgrade.
- **Only the target's own issues count**: `<source>` with `restrictNotices`, `restrictWarnings` and
  `restrictDeprecations` (from 11.1 `ignoreIndirectDeprecations`), which came with `failOnDeprecation` in 10.1. From
  10.4 an issue the merge request cannot fix goes into PHPUnit's baseline, which only shrinks.
- **Measure first, roll out where it does not fit.** The run measures with the command-line options before it changes
  the config. Repairs too large for one merge request go path by path through a second PHPUnit config,
  `phpunit.rollout.xml` by default and known by its role, after PHPMD's rollout ruleset; the Stage's ticket is then
  worked as a baseline ticket.
- **Pest** fulfils the Stages with the same config.
- **`coverage-metadata-strict` adds `requireCoverageContribution`** from 13.2: a test that names a class it covers and
  runs none of it is risky, the other side of `beStrictAboutCoverageMetadata`. A `#[CoversNothing]` test names no
  class and is not concerned.

## Considered Options

- **One Stage with all switches.** Rejected: each kind of switch needs its own kind of repair, and together they make a
  merge request no one can review.
- **`failOnAllIssues`.** Rejected: an upgrade can turn a green run red with no change of the target's.
- **A rollout through command-line options in the CI job.** Rejected for a second config: the file shows in one place
  what already runs strict, and deleting it is a clear end.
- **`failOnSkipped`, `failOnIncomplete`, `failOnPhpunitDeprecation`, `beStrictAboutChangesToGlobalState`,
  `enforceTimeLimit`, `requireSealedMockObjects`, `warnWhenPhpIsNotConfiguredForDevelopment`.** Left out: a test
  skipped for a missing extension is legitimate; PHPUnit's own deprecations are Rector's to remove; the others cost run
  time, rebuild many tests or concern the environment rather than the code.

## Consequences

- Three more Guardrails tickets on every PHP target, the first before the coverage floor.
- An upgrade of PHPUnit can open a fulfilled Stage again, with a small merge request.
- The coverage floor starts later on a target whose tests assert little, and from a number that is honest.
