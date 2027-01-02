# Infection

Two Tools of the PHP Pack share this file, because the score is Infection run in full:

- **Infection** (`infection`), recommended for the Role Mutation Testing: the tool itself, which a coverage
  ticket's parts use to judge the tests they write.
- **Infection Minimum** (`infection-minimum`), on request, for the Role Mutation Score: a minimum score that
  only rises, a CI gate and the full runs behind it. Proposed only when a human asks for it; it has no Opener.

Infection is no test framework of its own; it drives the target's — PHPUnit, Pest, PhpSpec or Codeception —
through an adapter, and needs a coverage driver. It changes the code one small fault at a time — `>` to `>=`,
`true` to `false`, a removed call — and runs the tests that reach that line; a fault no test notices
*escaped*.

**Why this order.** Both are Guardrails Stages. `infection` requires `test-coverage-metadata-required`, the Stage
`test-coverage-complete` requires too: the tests worth judging are the ones a coverage ticket is about to write, and
the coverage floor has wired the driver by then. It comes before `test-coverage-complete`, which does not wait for
it. `infection-minimum` requires `infection`. A target that runs Pest's own mutation testing has the Role
Mutation Testing filled, and Infection is out (`pest-mutate.md`).

### `infection`

- **Purpose:** the tests a coverage ticket writes check what they run, not only reach its lines
  (`code-coverage.md`, *`test-coverage-complete`*). It sets no score and gates nothing.
- **Why it matters:** coverage counts what a test runs, not what it checks: a test with no assertion reaches 100 %. Infection plants one small fault at a time and runs the tests that reach it; a fault none notices shows a test that checks too little. Here it is a tool for writing tests: a part mutates its own class alone, never the whole code, and adds assertions where a fault escaped. No score, no gate; the minimum is the separate Infection Minimum. A CI job shows each merge request's run, and the Stage can be declined: the coverage work then goes on without mutation.
- **Fulfilment check:** `infection/infection` is a dev dependency, or its PHAR is committed; an Infection
  config (`infection.json5`, `infection.json5.dist`, `infection.json` or `infection.json.dist`) is committed;
  and a local run over one source file exits without an error of its own. Once `ci-runner` is fulfilled, the Stage
  additionally needs the CI job below, with no separate Stage for it; with no CI yet, local adoption alone fulfils it.
- **MR scope:** the dependency and the config with `testFramework` set to the target's framework (`pest` on a
  Pest project) and `source` naming the code directories; the CI job and its script below; no minimum and no full run; the merge request says the target keeps the script.
  The plan measures in the target the test suite with coverage and one class with Infection, names both times in the
  ticket's comment and estimates the job's run time from them.

**The CI job.** On a merge request, with no threshold, never red: a maintainer sees that Infection ran and what it found.
It mutates the classes the changed tests cover (`#[CoversClass]`) and the source files the merge request changes, which the
target's script names (*The script*), handed to Infection as paths. It reuses the test job's coverage run where there is
one (`--coverage`, `--skip-initial-tests`) and writes the selection and the counts of mutants generated, killed and
escaped to its log and the job's summary; on GitHub Actions `--logger-github` shows the escaped faults in the merge
request. No service outside the forge. A selection of nothing, though tests changed, is a warning in the summary:
Infection itself exits green on an empty selection unless a minimum is set, and a green tick must not stand for a run that
checked nothing.

**The script.** The Stage's merge request writes it into the target, fitted to its test framework and CI; the target owns
it afterwards, and the suite keeps no script that runs in a target. Contract: the base in; the test files added or
modified since; their `#[CoversClass]` and `#[CoversMethod]` classes, resolved through the `use` lines; each class's file
through the autoloader; plus the source files changed since the base; files out, one per line, an empty result stated. A
changed test with no `#[CoversClass]` is named in the summary.

### `infection-minimum`

- **Purpose:** judge the whole test suite by the faults it catches, with a minimum that only rises.
- **Fulfilment check:** the config of `infection` holds `minMsi` and `minCoveredMsi`, and, once `ci-runner`
  is fulfilled, a CI job invokes Infection. With no CI yet, a local run that meets the minimum fulfils it.
- **MR scope:** the minimums, set by one full local run, and a log the search can read back (`logs.json` or
  `logs.text`); a CI job limited to the changed code: `--git-diff-filter=AM` against the default branch,
  `--threads` as the runner allows, the coverage driver the coverage floor uses. The merge request states the
  score it measured.
- **Ratchet:** `minMsi` and `minCoveredMsi` start at what the first full run measures and only rise, through
  an ordinary reviewed commit, as `.coverage-floor` does (`code-coverage.md`). A metadata Stage of the
  coverage floor can lower the score: a mutant is then judged only by the tests that cover its line. Its
  merge request measures again and keeps the minimum the way it keeps the floor (`code-coverage.md`, *Two
  exceptions*).
- **Signal:** once fulfilled, the search for structural candidates reads the escaped faults per file for the
  Untested / hard-to-test signal (`../../signals.md`): a place whose tests run its code but catch none of the
  faults planted there. Without full runs the log has gaps, so only this Stage makes it evidence.
- **Housekeeping:** run Infection over the whole code; where both scores lie above the minimum, raise it to
  them. The CI job sees only the changed files; this run is what keeps the whole log current for the search.
