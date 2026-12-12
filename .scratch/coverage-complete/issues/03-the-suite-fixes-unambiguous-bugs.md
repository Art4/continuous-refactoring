# 03 — The suite fixes bugs whose right behaviour is unambiguous

Type: task
Status: open
Blocked by: 01

From `../spec.md`, Q25 (b) and Q27, noted for later. Today a bug a coverage merge request finds is filed without the
Candidate mark, for the human, and a marked bug ticket still ends the run with "no refactoring".

Two ideas:

- **Fix unambiguous bugs**: an off-by-one, a wrong comparison, a swapped variable. Its own ticket with the mark, its
  own merge request, test first; the characterization test changes visibly in the diff. "Unambiguous" is hard to
  judge in legacy code, where a bug is often a feature something relies on.
- **A bug ticket a human marked** is the human's go: the run builds the behaviour change instead of ending at "no
  refactoring".

Both widen the suite beyond refactoring (`foundational-refactoring-rules.md`, *Breaking change*) and need an ADR.
