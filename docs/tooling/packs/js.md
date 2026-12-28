<!-- Generated from the Packs by scripts/tooling_docs.py — do not edit. Regenerate with: python3 scripts/tooling_docs.py -->

# Pack `js`

Applies when: The repository holds JavaScript of its own: a package.json, or at least one *.js, *.mjs or *.cjs file outside node_modules/ and vendor/. Minified files (*.min.js) and the folders a build writes to are not its own; TypeScript is not covered yet.

## Diagram

```mermaid
flowchart TD
  subgraph t_safety_net["Safety Net"]
    s_npm["npm"]
    s_js_test_runner["JavaScript Test Runner"]
  end
  subgraph t_guardrails["Guardrails"]
    s_js_tests_assert["JavaScript Tests: an assertion in each"]
    s_js_coverage_floor["JavaScript Coverage Floor"]
    s_eslint_adoption["ESLint"]
    s_eslint_suppressions["ESLint: clear the suppressions"]
    s_eslint_rollout["ESLint: take in the remaining rules"]
    s_tsc_all_files["Type Check: cover every file"]
    s_tsc_unchecked_files["Type Check: take in the unchecked files"]
  end
  x_editorconfig[".editorconfig (generic)"]
  s_npm -.-> s_js_test_runner
  s_js_test_runner --> s_js_tests_assert
  s_js_test_runner --> s_js_coverage_floor
  s_js_tests_assert -.-> s_js_coverage_floor
  x_editorconfig -.-> s_eslint_adoption
  s_eslint_adoption --> s_eslint_suppressions
  s_eslint_adoption --> s_eslint_rollout
  s_eslint_suppressions -.-> s_eslint_rollout
  s_js_test_runner --> s_tsc_all_files
  s_eslint_adoption -.-> s_tsc_all_files
  s_tsc_all_files --> s_tsc_unchecked_files
```

Solid arrow: requires · dashed arrow: waits for · solid outline: recommended · dashed outline: on request · dotted outline: recognized


## Tools

| Tool | Status | Roles | Uses | Minimum runtime | Details |
| --- | --- | --- | --- | --- | --- |
| npm (`npm`) | recommended | Package Management | npm / pnpm / Yarn | – | [packs/js/npm.md](../../../skills/continuous-refactoring-run/references/packs/js/npm.md) |
| JavaScript Test Runner (`js-testing`) | recommended | Testing | Jasmine / Jest / Vitest / Mocha / node:test | – | [packs/js/js-test-runner.md](../../../skills/continuous-refactoring-run/references/packs/js/js-test-runner.md) |
| JavaScript Code Coverage (`js-coverage`) | recommended | Test Coverage | c8 / Jest / Vitest / nyc | – | [packs/js/js-coverage.md](../../../skills/continuous-refactoring-run/references/packs/js/js-coverage.md) |
| ESLint (`eslint`) | recommended | Static Analysis | ESLint | – | [packs/js/eslint.md](../../../skills/continuous-refactoring-run/references/packs/js/eslint.md) |
| TypeScript Type Check (`tsc`) | recommended | Type Checking | TypeScript (tsc, checkJs) | – | [packs/js/tsc.md](../../../skills/continuous-refactoring-run/references/packs/js/tsc.md) |

## Stages

| Stage | Tool | Track | Requires | Waits for | Applies when |
| --- | --- | --- | --- | --- | --- |
| npm (`npm`) | `npm` | Safety Net | – | – | The project's own JavaScript is a program of its own, as for the Stage js-test-runner, and a package.json names dependencies. Scripts that only add to the pages another program renders do not count. |
| JavaScript Test Runner (`js-test-runner`) | `js-testing` | Safety Net | – | `npm` | The project's own JavaScript is a program of its own (an app, a server, a command-line tool, a package or a single-page application), or already has tests of its own. Scripts that only add to the pages another program renders do not count, nor does a package.json that only builds or lints them. |
| JavaScript Tests: an assertion in each (`js-tests-assert`) | `js-testing` | Guardrails | `js-test-runner` | – | The tests run on Jasmine, Jest, Vitest or AVA and assert with what the runner brings, not with a library of their own. |
| JavaScript Coverage Floor (`js-coverage-floor`) | `js-coverage` | Guardrails | `js-test-runner` | `js-tests-assert` | – |
| ESLint (`eslint-adoption`) | `eslint` | Guardrails | – | `editorconfig` | – |
| ESLint: clear the suppressions (`eslint-suppressions`) | `eslint` | Guardrails | `eslint-adoption` | – | – |
| ESLint: take in the remaining rules (`eslint-rollout`) | `eslint` | Guardrails | `eslint-adoption` | `eslint-suppressions` | The code may use ES2015 syntax: it is built or transpiled, runs in Node.js, uses that syntax already, or its browserslist holds only browsers that have it. Not known: it applies. A human's answer that older browsers must run the code: it does not. |
| Type Check: cover every file (`tsc-all-files`) | `tsc` | Guardrails | `js-test-runner` | `eslint-adoption` | The project checks its JavaScript with TypeScript already, at least in part: a tsconfig.json or jsconfig.json sets checkJs, or a file carries // @ts-check. Or a human asked for a type check. |
| Type Check: take in the unchecked files (`tsc-unchecked-files`) | `tsc` | Guardrails | `tsc-all-files` | – | The project checks its JavaScript with TypeScript already, at least in part: a tsconfig.json or jsconfig.json sets checkJs, or a file carries // @ts-check. Or a human asked for a type check. |
