# The coverage Stages' slugs take the prefix `test-coverage-`; the Tool is `code-coverage`

> Amends [ADR-0044](0044-coverage-floor-node.md), [ADR-0090](0090-coverage-metadata-stages.md) and
> [ADR-0100](0100-the-suite-raises-test-coverage-to-100-percent.md): their Stages keep their Names under new slugs.

The Tool for the Role Test Coverage in the PHP Pack had the slug `test-coverage-floor` and the Name "Test Coverage
Floor", the same as its first Stage, whose slug was `coverage-floor`. Its Stages are named "Test Coverage …", but
their slugs started with `coverage-`. A fifth Stage, for the small tests a class is missing, is about to join them,
and its slug would have had no pattern to follow.

## Decision

- **The Stages' slugs follow their Names:** `coverage-floor` → `test-coverage-floor`, `coverage-metadata-required`
  → `test-coverage-metadata-required`, `coverage-metadata-strict` → `test-coverage-metadata-strict`,
  `coverage-complete` → `test-coverage-complete`.
- **The Tool is `code-coverage`, named "Code Coverage"**, after PHPUnit's library `phpunit/php-code-coverage`, which
  writes the report whichever driver measures. Its file is `packs/php/code-coverage.md`, as a Tool's file is named
  after the Tool.
- **What stays:** the Stages' Names, the target's file `.coverage-floor`, and what was written before: ADRs, done
  tickets, scenario results.
- **No aliases.** A target's own Pack that names an old slug in `requires` or `waits_for` makes the parser stop and
  name the place; the changelog lists the old and new slugs.

## Considered Options

- **`test-coverage` as the Tool's slug.** Rejected: it is the Role's.
- **`phpunit-coverage`.** Rejected: the Stages hold for Pest too, which runs on PHPUnit.
- **Aliases for the old slugs in the parser.** Rejected: a target's own Pack is rare, the parser's error names the
  place, and an alias would stay forever.

## Consequences

- A target's tickets and rejections name Stages by Name, so none of them breaks.
- The Tool's Name no longer equals a Stage's: a rejection of "Test Coverage Floor" on a target now reads as a
  rejection of that Stage, which closes the three Stages that require it as before.
