# 05 — Mutation testing secures the characterization tests

Type: task
Status: ready-for-agent
Blocked by: —

Coverage measures what runs, not what is checked: a test without an assertion reaches 100 %. `coverage-complete`
writes many characterization tests, and mutation testing is the tool that shows whether they check what they run.
`coverage-complete` itself stays about coverage alone: mutation testing helps reach it with tests worth having, it
adds no criterion. Infection was kept on request for lack of experience with it; the maintainer has that now.
Settled in a grilling round with the maintainer, 2026-12-15.

## Decisions

**The Stage `infection` (Tool Infection), Recommended once `coverage-complete` applies.**
- Proposed before `coverage-complete`; `coverage-complete` does not wait for it.
- MR scope: the dependency and a config (`testFramework`, `source`); no minimum score, no CI job (a CI job with
  nothing to fail on would only inform; a target may add one itself).
- Fulfilled when Infection runs locally.
- Its Openers go: a Recommended Tool needs none.

**The Stage `infection-minimum` (Tool Infection Minimum), on request, no Opener.** In `infection.md` too, after the
pattern of Psalm and Psalm Taint Analysis. Needs `infection`. Holds what `infection` does today about the score, so
the maintainer can still set it up to gain experience with it:
- `minMsi` and `minCoveredMsi`, set by one full run;
- the CI job over the diff (`--git-diff-filter=AM`), failing below the minimum;
- the Ratchet, with the metadata Stages' exception (`coverage-floor.md`, *Two exceptions*);
- the Housekeeping full run that raises the minimum.
- The search reads the escaped-mutant log for the signal *Untested or hard to test* only where this Stage is
  fulfilled: without full runs the log has gaps.

**A part of a coverage ticket**, where the Role Mutation Testing is filled:
- after its characterization tests, it mutates its own class alone (`infection --filter=src/Checkout.php`,
  `pest --mutate --class=App\Checkout`), never the whole code;
- an escaped mutant gets an assertion that holds what the code does;
- the merge request names the mutants left, each with its reason (equivalent, would need a restructuring); no score,
  no threshold: a part is done at 100 % coverage as before;
- it raises no minimum (as Q22 of `../spec.md`);
- without the Role filled, or where the tool does not run locally, the part goes on without it and says so. A part
  never fetches Infection for itself.

**Pest:** the same rules for the Role; `pest-mutate` no longer needs `--min` in a CI job.

## Later (ideas, not part of this ticket)

- Mutation testing for every merge request that writes new test classes, structural tickets too (Q20).
- Whether `infection-minimum`'s Ratchet over MSI pays off: judge once it has been seen in the field.

## Done when

`infection.md`, `pest-mutate.md`, `pack.json`, the coverage ticket's steps (`planning-a-baseline-ticket.md`,
`implement-point.md`), the signals and the docs read as above; the scenarios that cover Infection are played.
