<!-- Generated from the Packs by scripts/tooling_docs.py — do not edit. Regenerate with: python3 scripts/tooling_docs.py -->

# Pack `js`

Applies when: The repository holds JavaScript of its own: a package.json, or at least one *.js, *.mjs or *.cjs file outside node_modules/ and vendor/. Minified files (*.min.js) and the folders a build writes to are not its own; TypeScript is not covered yet.

## Diagram

```mermaid
flowchart TD
  subgraph t_safety_net["Safety Net"]
    s_js_test_runner["JavaScript Test Runner"]
  end
  subgraph t_guardrails["Guardrails"]
    s_eslint_adoption["ESLint"]
    s_eslint_suppressions["ESLint: clear the suppressions"]
    s_eslint_rollout["ESLint: take in the remaining rules"]
  end
  x_editorconfig[".editorconfig (generic)"]
  x_editorconfig -.-> s_eslint_adoption
  s_eslint_adoption --> s_eslint_suppressions
  s_eslint_adoption --> s_eslint_rollout
  s_eslint_suppressions -.-> s_eslint_rollout
```

Solid arrow: requires · dashed arrow: waits for · solid outline: recommended · dashed outline: on request · dotted outline: recognized


## Tools

| Tool | Status | Roles | Uses | Minimum runtime | Details |
| --- | --- | --- | --- | --- | --- |
| JavaScript Test Runner (`js-test-runner`) | recommended | Testing | Jasmine / Jest / Vitest / Mocha / node:test | – | [packs/js/js-test-runner.md](../../../skills/continuous-refactoring-run/references/packs/js/js-test-runner.md) |
| ESLint (`eslint`) | recommended | Static Analysis | ESLint | – | [packs/js/eslint.md](../../../skills/continuous-refactoring-run/references/packs/js/eslint.md) |

## Stages

| Stage | Tool | Track | Requires | Waits for | Applies when |
| --- | --- | --- | --- | --- | --- |
| JavaScript Test Runner (`js-test-runner`) | `js-test-runner` | Safety Net | – | – | The project's own JavaScript is a program of its own (an app, a server, a command-line tool, a package or a single-page application), or already has tests of its own. Scripts that only add to the pages another program renders do not count, nor does a package.json that only builds or lints them. |
| ESLint (`eslint-adoption`) | `eslint` | Guardrails | – | `editorconfig` | – |
| ESLint: clear the suppressions (`eslint-suppressions`) | `eslint` | Guardrails | `eslint-adoption` | – | – |
| ESLint: take in the remaining rules (`eslint-rollout`) | `eslint` | Guardrails | `eslint-adoption` | `eslint-suppressions` | The code may use ES2015 syntax: it is built or transpiled, runs in Node.js, uses that syntax already, or its browserslist holds only browsers that have it. Not known: it applies. A human's answer that older browsers must run the code: it does not. |
