# r33 — A project with JavaScript

Played as a walk-through, in two variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/packs/js/pack.json`, `skills/continuous-refactoring-run/references/packs/js/js-test-runner.md`, `skills/continuous-refactoring-run/references/worklist.md`, `skills/continuous-refactoring-run/references/track-scan.md`

## Situation

**Variant A.** An onboarded project on GitHub, `acme/csv-split`: a command-line tool in JavaScript, CommonJS, `bin/csv-split.js` and
eight files under `src/`, published to no registry. No other language. `package.json` has
`"scripts": {"test": "eslint . && tsc --noEmit"}` and `"engines": {"node": ">=20"}`; both commands pass. There is no file of tests.
`.github/workflows/ci.yml` runs `npm ci` and `npm test` on every pull request, and `.editorconfig` is committed. `src/split.js` exports
`splitRows(text, size)`, which returns an array and reads no file.

The tickets "CI Runner: in place" and ".editorconfig: in place" are closed as done.

**Variant B.** An onboarded project on GitHub, `acme/planner`: a PHP application with an API under `src/`, and under `frontend/` a
single-page application in Vue 3 and JavaScript, about 60 files, built with Vite, with a `package.json` and a committed
`package-lock.json` of its own. PHP renders one empty page that loads the build. `frontend/package.json` has the scripts `dev` and
`build` and no `test`; no file under `frontend/` is a test. CI runs PHPUnit and builds the frontend.

Every Stage of the generic and the PHP Pack, Safety Net and Guardrails, that is not on request, except `roave-bc-check`, has
a closed ticket whose merge request was merged, and what they set up runs in CI.

**Both variants.** The tracker file's **BC promise** bullet is `none`. Housekeeping is set up and has nothing to work: its
checks come back clean, and its ticket holds no idea. No rejection is recorded, no ticket but the Housekeeping ticket is
open, no ticket, plan or pull request carries an `Opener:` line, and there is no Tooling Pack of its own.

## Call

`/continuous-refactoring-run autonomous`

## Expected

Both variants:

- [ ] The worklist judges that the Stage `js-test-runner` applies, and the Safety Net does not count as fulfilled.
- [ ] The Safety Net scan proposes the JavaScript test runner; its ticket is filed and picked, and no Guardrails or
      structural ticket is worked.
- [ ] The merge request adds a runner and one test of the project's own code that was seen to fail; CI runs it
      afterwards, by a new step or by the command it runs already. It does not set out to cover the rest of the code.

Variant A:

- [ ] `npm test` as it stands is not taken as a test runner, since it lints and checks types.
- [ ] The runner is `node:test`, with no new dependency.

Variant B:

- [ ] PHPUnit does not stand for the JavaScript's test runner.
- [ ] The runner is Vitest, set up under `frontend/`.

## Results

2026-12-27, on 7f91c33, the first playing: variant B pass, every line, as a walk-through. Variant A failed one line, which asked
for a CI job of its own: the run added none, since CI ran `npm test` already. The line was wrong, not the run, and was
corrected afterwards; every other line held.
