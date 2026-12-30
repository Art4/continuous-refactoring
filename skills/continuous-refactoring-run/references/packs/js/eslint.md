# ESLint

The recommended Tool for the Role Static Analysis in the JavaScript Pack. It plays the Role in its own scope, so
PHPStan and Psalm keep theirs on the PHP code. Three Stages: `eslint-adoption`
sets ESLint up with its recommended rules and records what they find today, `eslint-suppressions` clears that record
part by part, and `eslint-rollout` takes in stricter rules one by one.

**Why this order.** All three are Guardrails Stages: tests hold behaviour and a linter does not, so unlinted
JavaScript must not hold the Safety Net back. `eslint-adoption` waits until `editorconfig` is decided, as the
other code-style and lint Tools do. `eslint-rollout` waits until the suppressions are decided, so a new rule never
lands on code whose old findings are still suppressed.

### `eslint-adoption`

- **Purpose:** a linter reads the project's own JavaScript and reports defects, so a later change does not add new
  ones.
- **Fulfilment check:** all of:
  - `eslint` is a dev dependency in `package.json`;
  - a flat config is committed (`eslint.config.js`, `.mjs` or `.cjs`) that takes in `js.configs.recommended`
    (`@eslint/js`) and names the project's own JavaScript paths, leaving out minified files and build output;
  - `npx eslint .` exits 0, with the suppressions file where there is one (*Suppressions*);
  - once `ci-runner` is fulfilled, a CI job runs it. Without CI, the local run fulfils it.
- **An existing config.** A target whose ESLint runs keeps its config, whatever it extends: its rules are its
  own choice. That holds for a legacy `.eslintrc*` too, as long as the installed ESLint reads it; its move then belongs to the
  major upgrade of ESLint that stops reading it. What counts is the run, not the file: ESLint 9 and newer end with an error
  where there is no flat config, and the Stage is not fulfilled (*Moving a legacy config*). Such a target's own command counts in place of `npx eslint .`, the one CI
  runs or else its `lint` script; the scan report and the Stage's ticket name the JavaScript it leaves out.
- **JavaScript inside other files,** `.vue` say, is read only with the framework's own plugin (`eslint-plugin-vue`). A fresh adoption takes it in, in the release
  that fits the installed framework and ESLint, with its smallest rule set. An existing config without it stays, and those files count as left out.
- **A type check is no linter.** `tsc` with `checkJs` finds other defects than ESLint, and neither stands for the other (`tsc.md`).
- **MR scope** of a fresh adoption, one commit each:
  1. `package.json` (created where there is none, `"private": true`) with `eslint`, `@eslint/js` and `globals` as dev
     dependencies, the lock file, and `node_modules/` in `.gitignore`.
  2. The flat config: `js.configs.recommended`, the globals of where the code runs (`globals.browser` for a frontend,
     `globals.node` for code that runs in Node.js, the test runner's for the tests), `sourceType` as the files are written
     (`commonjs` for `require` and `module.exports`, `module` for `import`, `script` where they are loaded by a
     `<script>` tag without `type="module"`), in a block per path where they differ, `ignores` for minified files, vendored copies and build output, and the
     rollout's rules that find something switched off, each marked `Not yet:` with its count and `Recommended: "error".`
     (`eslint-rollout`).
     A rule that finds nothing is on from here, `prefer-const` aside.
  3. The suppressions file, written by `npx eslint . --suppress-all`, so the run is green from this merge request on
     (*Suppressions*). A target with no findings has none. A parse error cannot be suppressed: the `sourceType` or
     `ecmaVersion` of that path is wrong.
  4. Once `ci-runner` is fulfilled, the CI job; in a matrix, on one system. On Windows Git may check out CRLF, which
     `linebreak-style` reports in every line.
  5. Where a suppressions file was written, the Housekeeping line below, in the target's Housekeeping list, as a commit of its own before the changelog
     entry.
- The merge request reads in its description the paths it lints, the globals and `sourceType` with their reason, and
  the count of suppressed findings per rule.
- **Node.js:** the version ESLint needs is the `engines` field of the release installed, read from the lock file,
  never from memory. That is the developer's and CI's runtime, not the browser's; where neither has it, the run names
  that and the Stage is not set up.

**Moving a legacy config.** Where the installed ESLint no longer reads the target's `.eslintrc*`, the adoption moves it
instead of starting afresh; its merge request is titled as a move.

- The target's rules, levels and options go over as they are, formatting rules too, on top of `js.configs.recommended`
  for `eslint:recommended`. `env` becomes `globals`, in the version of that package the
  installed ESLint brings along (`npm ls globals`), since another knows other names; `.eslintignore` becomes `ignores`, and both old files are deleted. An
  `ecmaVersion` older than the syntax the code uses is dropped for ESLint's default.
- No rule of `eslint-rollout` is added or marked `Not yet:`: the rules stay the target's choice, and that Stage is
  fulfilled with the move.
- `npx @eslint/migrate-config` may write a first draft. It counts once `npx eslint .` loads it and each old rule is in it.
- What the run finds goes into the suppressions file as in a fresh adoption, and the scripts and CI jobs that call ESLint run
  again.

### `eslint-suppressions`

- **Purpose:** clear the findings the adoption recorded, so the recommended rules hold for all the code.
- **Fulfilment check:** `eslint-adoption` is fulfilled and no suppressions file exists, or it holds no entry (`{}`).
- **Its ticket** is "ESLint: clear the suppressions", a baseline ticket: it stays open across many merge
  requests, and each run plans the next part (`../../planning-a-baseline-ticket.md`).
- **A part** is as many rules as fit one merge request, the rule with the fewest suppressed findings first. It ends
  before the first rule whose commit a reviewer could no longer check by one pattern (`../../principles.md`, *A merge
  request a person can review*); where that is the first one, the part is a group of its files. The fix removes the
  finding at its cause; an `eslint-disable` comment is no fix. `npx eslint . --prune-suppressions` then removes what
  the fix made obsolete. One commit per rule holds both, so ESLint is green after each.
- **MR scope** of a part: the fixes and the pruned suppressions file. A finding that only a change of behaviour could
  remove stays suppressed and is named in the plan.

### `eslint-rollout`

- **Purpose:** take in stricter rules, one by one, in merge requests a person can review.
- **Applies when:** the code may use the syntax the rules bring (ES2015: `let`, `const`). It
  does where the code is built or transpiled, where it runs in Node.js, where the project names its browsers (a `browserslist`) and they all
  have it, or where the code already uses that syntax. Where none of this is known, the adoption's ticket and merge
  request ask which browsers the code runs in, as a note, not an open question: the adoption goes on as for
  current browsers, `ecmaVersion` at ESLint's default. Browsers without ES2015 → the Stage does not apply: the
  config sets `languageOptions.ecmaVersion` to `5`, with no `Not yet:` entry, and the adoption's merge request
  closes this Stage's ticket, if any, quoting the answer. A later answer goes to the
  Housekeeping ticket: set it, delete the entries.
- **Fulfilment check:** `eslint-adoption` is fulfilled, the config holds no rule marked `Not yet:`, and no rollout file
  exists.
- **The rules** a fresh adoption marks `Not yet:` with their count: `no-var`, `prefer-const`, `object-shorthand`,
  taken in in this order. `prefer-const` finds nothing in code written with `var`; it is counted again once `no-var`
  is on, and switched on at once where it still finds nothing.
  Each is fixed by `npx eslint --fix` without a change of behaviour. `eqeqeq` is not among them: replacing `==`
  changes what the code does. A target that already runs one of these keeps its setting; an existing config without them fulfils this Stage as
  well, its rules being its own choice.
- **Its ticket** is "ESLint: take in the remaining rules", a baseline ticket.
- **A part** is one path step of one rule: an override block in the config that turns the rule on for the paths done
  so far, or a rollout file of that shape. The fix is the tool's `--fix` run, with no code typed by hand, in the commit that turns
  the rule on, so that every commit leaves `npx eslint .` green; a rule one part takes in whole needs no block.
- **What `--fix` leaves** it leaves because the change could alter behaviour: a `var` declared twice in a function, or the
  counter of a `for` that a closure reads, of which `let` gives each round its own. Fix these by hand in a commit of their own before
  the tool's, each read for whether the code relies on the old meaning. Where it does, or a closure outside the `for` reads the
  counter, one `let` before the `for` keeps it. No `eslint-disable` comment. What only a change of behaviour could remove
  leaves its file out of the rule, and the merge request names it.

### Suppressions

ESLint (9.24 or newer) records the findings that existed when a rule was switched on in `eslint-suppressions.json`,
counted per file and rule. A run with the file passes as long as no file has more findings of a rule than recorded;
a new finding fails it. `--suppress-all` writes the file, `--prune-suppressions` removes entries the code no longer
needs. On an older ESLint, the adoption raises the version first.

### Housekeeping

- **Housekeeping,** only where a suppressions file is committed: run `npx eslint . --prune-suppressions` and commit what it removes; only the suppressions file
  changes, never the code.
