# 07 — The coverage Stages' slugs follow their Names: `test-coverage-…`

Type: task
Status: done
Blocked by: —

The Stages of the Tool for the Role Test Coverage are named "Test Coverage Floor", "Test Coverage: Metadata
Required", "Test Coverage: Strict Metadata" and "Test Coverage: Complete", but their slugs start with `coverage-`.
A new Stage, `test-coverage-small` (`06-where-small-tests-are-missing.md`), comes next. Settled in a grilling round
with the maintainer, 2026-12-16 (notes in the hub, `small-tests-grilling.md`).

## Decisions

- **Stage slugs:** `coverage-floor` → `test-coverage-floor`, `coverage-metadata-required` →
  `test-coverage-metadata-required`, `coverage-metadata-strict` → `test-coverage-metadata-strict`,
  `coverage-complete` → `test-coverage-complete`.
- **The Tool** loses its slug `test-coverage-floor` to the Stage and becomes `code-coverage`, named "Code Coverage",
  after PHPUnit's library `phpunit/php-code-coverage` (grilling 2026-12-17). `test-coverage` is the Role's;
  `phpunit-coverage` was not liked.
- **The file** `packs/php/coverage-floor.md` becomes `packs/php/code-coverage.md`, named after the Tool as the Pack's
  other files are; every reference follows.
- **What is history:** done tickets, specs, scenario `## Results`, the playing log and ADRs keep the old slugs.
  Banners only on the ADRs that brought a slug in (0044, 0090, 0100).
- **No aliases:** a target's own Pack naming an old slug makes the parser stop with exit code 2 and name the place;
  the changelog fragment lists old and new slugs.
- **What stays:** the Stages' Names (tickets and rejections on a target name a Stage by its Name, so no target
  breaks), the target's file `.coverage-floor`, and the ADRs as written. A new ADR records the rename, with banners
  where ADRs name the old slugs.
- **Pure rename:** no behaviour moves, so no scenario is played; scenario texts follow the new slugs.

## Where

`pack.json`, every Pack file and reference naming a slug or the file, the glossary, `README.md` and `docs/`
(outside `docs/adr/`), scripts and their tests, fixtures, scenarios, open tickets under `.scratch/`. Then
`python3 scripts/tooling_docs.py` and `python3 scripts/adr_index.py`. Changelog fragment: the slugs show in
`docs/tooling`.
