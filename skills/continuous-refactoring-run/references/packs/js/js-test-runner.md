# JavaScript Test Runner

The recommended Tool for the Role Testing in the JavaScript Pack. One Tool stands for every runner: Jasmine, Jest,
Vitest, Mocha, AVA, Node's own `node:test`. Which one runs the tests is the target's choice, and a runner in place is
never replaced.

**When it applies.** The question is what the JavaScript is, not which other languages the target has. JavaScript that is a program of its
own — an app, a server, a command-line tool, a package, a single-page application — has behaviour that structural
work and updates can break, beside PHP as well as alone. Scripts that only add to the pages another program renders
do not hold that program's Safety Net back. A `package.json` alone does not decide it: a target may have one only to
build or lint such scripts. JavaScript that already has tests of its own is in, whatever it is.

### `js-test-runner`

- **Purpose:** the test runner of the project's own JavaScript.
- **Fulfilment check:** all of:
  - one command runs the tests, by default `npm test`, and exits non-zero when one fails; npm's placeholder script
    (`no test specified`) is none;
  - at least one test calls the project's own code and compares what it gives, and the run is green;
  - once `ci-runner` is fulfilled, a CI job runs that command. Without CI, the local run fulfils it.

  A type check, a linter or a build in the same command is no test.
- **MR scope** of a fresh adoption, one commit each:
  1. The runner, the `test` script in the `package.json` the code belongs to (`frontend/package.json`, say) and, where the
     runner needs one, its config. A `test` script that lints or checks types keeps doing so and runs the tests as well. Code that runs in
     Node.js → `node:test`, which needs no dependency. Code built with Vite → Vitest. Code that needs a browser's DOM
     and is built otherwise → Vitest with `jsdom`. The plan names the choice and its reason.
  2. One small test of code of the target's that needs neither network nor a database, holding what the code gives
     today and seen to fail (`../../implement-point.md`, *A pin is seen to fail*). No other tests: covering the code is
     no part of this Stage.
  3. Once `ci-runner` is fulfilled, a step or job in CI that runs the command, where none does yet.
- **Runner in place, CI job missing** → the job alone.
- **Node.js:** the version the runner needs is the `engines` field of the release installed, never from memory;
  `node:test` is stable from Node.js 20. An older Node.js in CI or in `engines` → a runner that supports it.

### `js-tests-assert`

- **Purpose:** a test that checks nothing fails the run. Such a test looks green whatever the code does; often its assertions
  stand in a callback that runs after the test has ended.
- **Applies** on Jasmine, Jest, Vitest and AVA. `node:test` and Mocha have no such switch, and none is built for them.
  The switches count the runner's own `expect` alone: `node:assert` or Chai under Jest or Vitest reads as no assertion, so tests that
  assert that way throughout leave the Stage out.
- **Fulfilment check:** the switch is in the config the `test` command reads, and the run is green:
  - Jasmine: `failSpecWithNoExpectations: true` under `env`; at the top level Jasmine 7 ignores it without a message;
  - Jest: `beforeEach(() => { expect.hasAssertions(); })` in a file `setupFilesAfterEnv` names;
  - Vitest: `test.expect.requireAssertions: true`;
  - AVA: on by default, fulfilled unless `failWithoutAssertions: false`.
- **MR scope:** the switch, seen to turn a test without an assertion red, and the repairs, all in one merge request; where they do not fit
  (`../../principles.md`, *A merge request a person can review*), the repairs come first in parts and the switch with the last.
  - **A test whose assertions come too late** waits for the promise, or for the last event the code really emits; not every path may
    have the same one, and one may never signal an end. No fixed delay, and no change to the code under test for it.
  - **A repaired test that is red** → first look for the fault in the waiting: a timeout says the awaited event never came, not
    that the code is wrong. Where the code does give something else than the test expects, the test holds what it gives, and
    the difference is filed as an apparent bug (`../../filing-a-ticket.md`). That weakens no check: the old expectation never ran.
  - **Each repaired test is seen to fail** (`../../implement-point.md`, *A pin is seen to fail*); one break may show many. Red under the
    switch before the repair does not count: it showed only that nothing was asserted.
  - A test meant only to run without an error says so with an assertion (`expect(() => run()).not.toThrow()`).
