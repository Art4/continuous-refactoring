# 02 — Further kinds of tests

Type: task
Status: open
Blocked by: —

The suite knows unit, integration and functional tests (small, medium, large), the pin with its kinds
(characterization test, snapshot or approval test, equivalence script) and mutation testing. The maintainer expects
more kinds to be needed (2026-12-12, Q11/Q18 of `../spec.md`). Candidates:

- **Contract tests** — one suite run against every implementation of an interface; fits Extract Interface and fakes.
- **Property-based tests** — generated inputs against a stated property.
- **Architecture tests** — PHPat, PHPArkitect; see also the idea of evaluating deptrac, PHPArkitect and PHPat as Tools.
- **Smoke tests** — does the application start and do its main routes answer.

Open: which of them the suite writes, which it only recognises, and whether any becomes a Stage or a folder in
`tests/README.md`.
