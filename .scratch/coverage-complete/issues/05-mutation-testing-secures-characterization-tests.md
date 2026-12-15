# 05 — Mutation testing secures the characterization tests

Type: task
Status: needs-triage
Blocked by: —

Coverage measures what runs, not what is checked: a test without an assertion reaches 100 %. `coverage-complete`
writes many characterization tests, and they are where a test that only runs the code is most likely. Today
Infection opens only through a plan whose pin checks little (`packs/php/infection.md`, *Opener*). The maintainer has
seen mutation testing used early secure characterization tests well, and wants it discussed in a grilling round of its
own (2026-12-15). Source: the phpunit.expert analysis and the maintainer's notes from a training with Sebastian
Bergmann, both in the hub.

Open questions:

- Does a coverage ticket open Infection, and when: with its first part, or once a share of the classes is covered?
- Does each part run Infection only over its own class (`--filter`), and does the merge request report the score?
- Is a minimum set per part, or only the Ratchet `infection.md` already has?
- What happens to a surviving mutant: blocks the part, becomes a candidate, or a comment for the human?
- The group `characterization` marks these tests; does mutation testing aim at that group?
- **Where small tests are missing** (decided to go with this ticket): with tests of every size counted in the
  coverage, find the classes that are covered only by medium or large tests and add small tests there. The maintainer
  expects this analysis to belong to `coverage-complete` itself, later.
