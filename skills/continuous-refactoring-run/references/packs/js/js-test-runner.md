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
