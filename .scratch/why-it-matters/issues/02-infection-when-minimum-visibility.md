# Infection: when, with or without its minimum, and how a maintainer sees it ran

Type: grilling
Status: open
Related: `01-why-it-matters-for-maintainers.md`

Not settled. The maintainer is still thinking it through; a grilling round comes before any change.

## What is there today

- `infection` is recommended, comes before `test-coverage-complete`, and brings the dependency and a config: no
  minimum, no CI job, no full run (ADR-0101, `packs/php/infection.md`).
- A coverage ticket's part mutates its own class after its tests, kills what escaped, and names the faults left in its
  merge request, with no score.
- `infection-minimum` is on request, has no Opener, requires `infection`: `minMsi` and `minCoveredMsi`, a CI job over
  the changed files, a Ratchet, the full Housekeeping run, the escaped-fault log for the signal.
- History: Infection was first wholly on request with an Opener (ADR-0086); it became recommended so the coverage work
  has it from the start (ADR-0101). That ADR rejected "on request with a second Opener at the first coverage part" and
  "a minimum per part".

## Three questions

1. **When.** Infection is meant to help *build* coverage, so it cannot wait for 100 %. Does that fit with when its
   minimum is asked for or set? Of the two numbers, `minCoveredMsi` says something at 30 % coverage, `minMsi` only once
   coverage is high. Possible shapes: one Stage with both values; or two Stages, covered MSI early and MSI after
   `test-coverage-complete`. (Statement about the two numbers is from knowledge of Infection and `infection.md`, not
   checked against Infection's documentation.)
2. **With or without the minimum.** Should `infection-minimum` come in automatically with `infection`, with an Opener
   at the first coverage part, or stay on request? For: a tool with no score looks unfinished, every other Guardrails
   Tool ratchets. Against: ADR-0101's reason (no experience with the minimum as a Ratchet; the maintainer is gathering that experience
   now, 2026-12-31, so it is no lasting obstacle and is no reason against a change later), the cost of a full run and a
   gate, a score read as a second criterion beside "done at 100 % coverage". A global covered-MSI Ratchet is not a
   minimum per part, but a reviewer sees it in the merge request and it can block a part.
3. **Visibility.** A tool the agent uses and nobody sees: the maintainer cannot tell whether an agent ran Infection
   or whether it brought anything, except by longer run times. Idea, in this order: first a CI job that runs
   Infection and shows the result (a job summary, a comment or an artifact; limited to the changed files or not), with
   no threshold; an agent then uses the same run to build tests, and its claim in the merge request can be compared
   with the CI's. This reverses the reason `packs/php/infection.md` gives for no CI job ("would only inform"): informing
   is now the point. Open: the form of the output, and how it relates to the minimum's CI job.

## The introduction has to be reasoned (maintainer, 2026-12-31)

Mutation testing is still new in the PHP scene, so a maintainer of a target cannot be expected to know it. Whatever the
answers to the three questions, the way Infection comes in has to give the target's maintainers a chance to:

- understand what it is for (the text of ticket 01: it judges the tests the suite writes, it is no gate and no score,
  unless the minimum is asked for);
- understand why runs take longer and why the CI grows, in numbers where they can be had, before the cost arrives;
- see the impact afterwards (question 3), so "did it bring anything" is not a guess;
- judge when to do without it for a faster CI, and say no, or take it out again, without the suite taking that as a
  failure. A way out belongs to the design: the question of an Opener, or a rejection that stays a rejection
  (`rejection.md`), is part of the grilling.

This weighs on the choice between recommended and on request: a Tool that comes without a question must explain
itself in the ticket, the merge request and the cost it adds, or it comes as a question.

## A CI run over the merge request's part only (2026-12-31)

The cost of a CI run is the whole code's mutants unless the run is narrowed. What Infection offers for that (from
knowledge of Infection, not checked against its documentation; only `--git-diff-filter=AM` is in `infection.md`
today): `--git-diff-filter` and `--git-diff-base` select changed source files against a base, `--git-diff-lines` only
the changed lines, `--filter` named files, `--min-covered-msi` and `--min-msi` the thresholds over what was selected.

**The catch:** Infection mutates source code, not tests. A changed test selects no mutant. A part of a coverage ticket
writes tests for a class whose code it does not change, so a diff filter finds nothing, the job is green and checked
nothing. The case Infection is there for would be the one it skips.

What the CI run needs instead: the classes the changed tests cover (`#[CoversClass]`, which the coverage metadata
Stages already require) as `--filter`, plus the source files the merge request itself changes (dependency-breaking,
refactorings).

Open for the grilling:
- Who keeps the script that derives the classes from the changed tests (the suite ships it, or the target owns it);
  `#[CoversMethod]`, traits and base classes make it less than trivial.
- The cost of the narrowed run: the test suite once with coverage, plus the mutants of the selected classes; far
  below the whole code, not free. It is the figure the maintainer needs for "why the CI grows" (see above).
- Whether a job that selects nothing says so, instead of passing silently.

## Before the grilling

- Check the two numbers (MSI, covered MSI) against Infection's documentation.
- Decide whether the Why-it-matters text of ticket 01 comes first (it answers "surprising" without any change of
  behaviour) or together with this.
- If the answers move ADR-0101, a new ADR amends it; nothing in the Pack changes before that.

## Comments
