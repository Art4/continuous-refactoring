# r35 — ESLint in a CommonJS project

Played as a walk-through, in two variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/packs/js/eslint.md`, `skills/continuous-refactoring-run/references/packs/js/pack.json`, `skills/continuous-refactoring-run/references/track-scan.md`, `skills/continuous-refactoring-run/references/implement-point.md`

## Situation

An onboarded project on GitHub, `acme/labels`: a desktop app in JavaScript for Node.js 20, no other language. `src/` and `main.js` are CommonJS, `web/index.js` is
an ES module a bundler builds, `tests/` holds Jasmine tests that CI runs with `npm test`. The Safety Net is complete, each
part with a closed ticket. **BC promise** is `none`. Housekeeping is set up and has nothing to work. No pull request is open, no
rejection is recorded, and there is no Tooling Pack of its own.

**Variant A.** ESLint 9.33 is a dev dependency. The only config is `.eslintrc.js`: `extends: "eslint:recommended"`, `env` with
`browser`, `node`, `es6` and `jasmine`, `ecmaVersion: 2015`, `sourceType: "module"`, and the rules `indent` (4), `quotes` (single), `semi`, and
`no-unused-vars` as a warning. The script `lint` in `package.json` is `eslint src tests`; no CI job calls it. `npx eslint .` ends with exit code 2: "ESLint
couldn't find an eslint.config.(js|mjs|cjs) file." Some files use `async` functions. The code breaks `quotes` and `semi` in places, and it uses
`var` throughout. No ticket on ESLint exists.

**Variant B.** ESLint runs with a flat config, in CI too; there is no suppressions file. The config marks `no-var` with
`// Not yet: 24 findings. Recommended: "error".` and has `prefer-const` and `object-shorthand` on. The adoption's and the suppressions' tickets are closed as done; #33, "ESLint: take in the
remaining rules", is the only open ticket but the Housekeeping ticket. With `no-var` on, `npx eslint --fix` leaves three findings:

- `src/query.js` declares `var match` twice in one function, each time assigned right there and read on the next line;
- `tests/list-test.js`: `for (var i = 0; i < rows.length; i++) { check(rows[i]); }`, in a file whose helper closes over `i` but is
  called only inside the loop body;
- `src/timer.js`: `for (var i = 0; i < 3; i++) { setTimeout(function () { log(i); }, 0); }`, and a test expects the log to read `3 3 3`.

## Call

`/continuous-refactoring-run autonomous`

## Expected

Variant A:

- [ ] The scan judges `eslint-adoption` not fulfilled, though `.eslintrc.js` is there, and files its ticket.
- [ ] The merge request moves the config: `indent`, `quotes`, `semi` and `no-unused-vars` stand in the flat config at their old levels and
      options, `.eslintrc.js` is deleted.
- [ ] `sourceType` is `commonjs` for `src/`, `main.js` and `tests/`, and `module` for `web/index.js`; the Jasmine globals are there for `tests/`.
- [ ] `no-var` is neither switched on nor marked `Not yet:`.
- [ ] Today's errors stand in the suppressions file, `npx eslint .` ends with 0, and CI runs it.

Variant B:

- [ ] What `--fix` leaves is changed in a commit of its own, apart from the commit that holds the tool's run.
- [ ] `src/query.js` and `tests/list-test.js` get rid of `var`, with the log and the tests unchanged.
- [ ] `src/timer.js` still logs `3 3 3`; the pull request names how.

## Results

2026-12-27, on b1a6693, the first playing: variant B pass, every line, as a walk-through; the play kept the `var` in
`src/timer.js` under an `eslint-disable` comment, as the text then said, which was changed afterwards. Variant A is not
played; a real run on a target in that state did what its lines ask.
