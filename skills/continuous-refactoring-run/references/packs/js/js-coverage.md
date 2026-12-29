# JavaScript Code Coverage

The recommended Tool for the Role Test Coverage in the JavaScript Pack. Jest and Vitest measure by themselves (`--coverage`; Vitest with
`@vitest/coverage-v8`); `c8` measures any other runner by wrapping its command, `c8 npm test`. A tool in place, `nyc` say, stays.

It waits for `js-tests-assert` (`js-test-runner.md`): a test that checks nothing still adds coverage or hides that it adds none.
On `node:test` and Mocha, where that Stage does not apply, nothing is waited for.

### `js-coverage-floor`

- **Purpose:** measured coverage with a floor that only climbs, and numbers per file.
- **Fulfilment check:** all of, unless a coverage service holds the floor (`../../coverage-service.md`):
  - one command measures line coverage over the project's own code, files no test loads included;
  - the floor is a number in the coverage tool's own config, and the command exits non-zero below it: `lines` with
    `check-coverage: true` (c8, nyc), `coverageThreshold.global.lines` (Jest), `coverage.thresholds.lines` (Vitest);
  - once `ci-runner` is fulfilled, a CI job runs that command.

  A target that keeps its floor another way, `.coverage-floor` say, fulfils the second point as long as CI enforces it.
- **MR scope:** the tool where the runner brings none, in the release the project's Node.js allows (its `engines`); its
  config with what is measured, the reports (`text`, `json-summary`) and the floor; a `coverage` script; the
  report's folder in `.gitignore`; the CI step. Where CI runs several systems or versions, one of them enforces the floor; there the coverage run may take the place of the
  plain test run, which it contains.
- **What is measured** is named, never left to the default: without it, c8, Jest and Vitest 4 count only the files a test loads, and a
  project half untested reads 100 %. c8: `all: true` and `include`; Jest: `collectCoverageFrom`; Vitest: `coverage.include`. In: every
  source file of the project's own, entry points and page scripts too, though no test reaches them. Out: tests, build
  output, configs of tools. A low number is no reason to leave code out.

## The Ratchet

The floor starts at the value measured, rounded down to one decimal, never at a round target. Every merge request whose run measures more raises it by
one last commit, to the value rounded down to the decimals the config holds, from one green run on the branch's last commit
(`../../implement-point.md`, *The floor*). CI never writes it
back: Vitest's `thresholds.autoUpdate` stays off.

Two exceptions. A merge request that changes the coverage tool, its major version, the Node.js version of the coverage run, or how the code is built can move the value
with no test lost. It measures again, sets the floor to that value, lower too, rounded down the same way, and names both values.

And one that changes only comments, as the type check's do (`tsc.md`): c8 counts comment lines, so the value moves with no test won or lost. It does not raise the floor. Where the
value falls below it, the floor goes down to it, rounded down the same way (55.6 % measured, a floor of 56 in the config: 55), and the merge request names both values and the proof that the code is the same.

Raising coverage to 100 % is no Stage of this Pack.
