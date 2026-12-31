# A Stage or Tool says to the maintainer what it is for

Type: task
Status: open

## Observation

The purpose of a Stage or Tool is written for the agent, in the Pack files (`packs/php/code-coverage.md`,
`packs/php/infection.md`). A maintainer of a target meets it as a ticket title, the Role's Purpose in one sentence
(`filing-a-ticket.md`), a plan that says what changes (`design-point.md`, step 5) and a merge request. None of them says
what the Stage is for in the maintainer's terms, or what it is not.

Two cases the maintainer asked about, 2026-12-31:

- `test-coverage-small`: at 100 % every class is run by some test, but not every class has a test that says what it should
  do. A class reached only by a large test is checked from far away; a class reached only by characterization tests is held
  to what it does today, bugs included. The Stage is there so that coverage is intent, not accident.
- `infection`: the Tool is no gate and has no score. It is a tool for writing tests: a coverage ticket's part mutates its
  own class alone after its new tests, to see whether they notice a fault. A maintainer who sees a merge request that
  "mutates class X" does not know why, and may take it for a mutation-score gate (that is `infection-minimum`, on request).

## Proposal

1. **A field per Stage and Tool**, `Why it matters`, in the Pack's `details` file: two or three sentences in the
   maintainer's words. The problem, what the Stage changes, and what it is not (no gate, no minimum) where that is the
   likely misreading. The Purpose line stays short.
2. **The ticket** carries it as a paragraph "What this is for" (`filing-a-ticket.md`), taken from the field, not
   rewritten by the run.
3. **A merge request** says in one sentence where its part sits in the whole, where the suite does something the
   maintainer does not expect: the mutation of one class after the new tests, with "no score, no minimum".
4. **The design point**, interactive, opens with the same paragraph before the plan when the Stage is met for the
   first time in the target.
5. **A check** in `scripts/validate_skills.py` with a unit test: every Stage and Tool of a Pack has the field. Not before
   the pilot has fixed what the field looks like.

## Pilot

`test-coverage-small` and `infection` first; the field's shape and the paragraph are settled on them. The other Stages
follow in later tickets, then the check.

## Open

- Where the text lands first: ticket and merge request stay in the target, the chat does not. Recommended: ticket and
  merge request; the chat repeats it only in an interactive run.
- Whether the check wants the field for every Stage, or only for those whose purpose a maintainer would not guess from
  the name.
- Docs: `docs/playbooks/run.md` and `docs/FAQ.md` ("Why does the suite want small tests when coverage is already 100 %?"
  stands already); no PR or ADR numbers in them.

## Comments
