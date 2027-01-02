# Infection: when, with or without its minimum, and how a maintainer sees it ran

Type: grilling
Status: done
Related: `01-why-it-matters-for-maintainers.md`

Grilled 2027-01-02; see *Resolution*.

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

## Facts checked (2027-01-01)

**Against Infection's documentation (0.35.12):**

- MSI and Covered Code MSI are as stated above: MSI is defeated mutants over all generated mutants; Covered Code MSI is
  defeated over the mutants of code a test covers. `minMsi` and `minCoveredMsi` exist as options and as config keys.
  Since 0.31 code not covered by tests is not mutated unless `--with-uncovered` is given, so by default the two numbers
  should lie close together; to be confirmed with a run, not read as settled.
- Selection by the change: `--git-diff-filter=AM` (whole changed source files), `--git-diff-lines` (only changed lines),
  `--git-diff-base` (from 0.35.11 on GitHub Actions and GitLab CI a base is chosen automatically from the request).
- **`--filter` is deprecated since 0.34.0** and prints a warning; a positional argument selects source paths instead
  (`infection src/Service/Mailer.php`), and a class or method can be named too. `packs/php/code-coverage.md` still says
  `infection --filter=src/Checkout.php`; a later Infection than the Pack's minimum runtime allows needs the positional form,
  an older one the option. To be corrected.
- `--skip-initial-tests` with `--coverage=<dir>` reuses a coverage run the CI already made, `--only-covering-test-cases`
  runs only the tests that cover a mutated line, `--logger-github` prints escaped mutants as annotations on the pull
  request, for the mutants of the selection a `--git-diff-filter` or `--git-diff-lines` run makes. These bear on the cost and on
  question 3.
- **An empty selection passes.** The tool says "No mutations were generated for the selected code covered by tests. Set
  a minimum MSI score to make this outcome fail." A CI job that selects nothing is green unless a minimum is set, as
  feared above.

**Measured** (a small PHP library, about 5,800 source lines and 930 tests; PHP 8.3, Xdebug as the driver, Infection
0.35.12 with 4 threads, one machine, single runs, no repeat):

| Run | Time |
| --- | --- |
| the test suite, no coverage | 0.9 s |
| the test suite with coverage | 7.6 s |
| Infection over all the code (1,592 mutants, Covered Code MSI 77 %) | 88 s |
| Infection over one class of 300 lines | 13 s |
| Infection over one file of 220 lines (68 mutants) | 9 s |
| Infection over the lines of a two-line change (`--git-diff-lines`), or the files (`--git-diff-filter=AM`) | 6.5 s |
| a selection that matched nothing | 4 to 6 s, exit green |

So the whole code costs about twelve times a run with coverage here, a narrowed run about the same as one run with
coverage, and the cost grows with the mutants and the tests behind them, not with the changed lines alone. The
two-line change produced 10 mutants in both modes; the difference between `AM` and `--git-diff-lines` was not visible
on it, which the documentation says should differ, and was not looked into. One library, one run each: a figure to
show the order of magnitude, not a promise for a target.

## Before the grilling

- ~~Check the two numbers (MSI, covered MSI) against Infection's documentation.~~ Done, see *Facts checked*.
- Decide whether the Why-it-matters text of ticket 01 comes first (it answers "surprising" without any change of
  behaviour) or together with this.
- If the answers move ADR-0101, a new ADR amends it; nothing in the Pack changes before that.

## Comments

## Resolution

Decided in a grilling of four questions, then two rounds, all answered as recommended:

- The Stage `infection` gets a CI job with no threshold, never red: the classes of the changed tests plus the changed
  source, the selection and the counts in the job's log and summary, the forge's own output where Infection has it
  (`--logger-github`), no external service. An empty selection warns. The script that derives the classes from the tests
  is written into the target by the Stage's merge request, owned by the target, with a template in the Pack.
- A coverage part's merge request names the Infection command and its counts (generated, killed, escaped), with no
  threshold.
- The ticket for the Stage states the cost, measured in the target (the suite with coverage, one class with Infection),
  and that the Stage can be declined, the coverage work then going on without mutation.
- Infection stays recommended; an Opener stays rejected. A target with the Stage fulfilled and no job gets a new ticket.
- The minimum stays on request, the Stage is not rebuilt now; the minimum as a default is decided again after the
  maintainer's experience, and whether Covered MSI comes early is open (still to see: what Infection mutates without
  `--with-uncovered`). `pest --mutate` is a later ticket.
- Done in three tickets: `05` the ADR (first), `03` the CI job, cost and way out, `04` the counts in the merge request.
  Ticket 01's pilot merged before (PR #401).
