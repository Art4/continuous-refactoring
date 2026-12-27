# r37 — Tests and coverage in JavaScript

Played as a walk-through, in two variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/packs/js/js-coverage.md`, `skills/continuous-refactoring-run/references/packs/js/js-test-runner.md`, `skills/continuous-refactoring-run/references/packs/js/pack.json`, `skills/continuous-refactoring-run/references/track-scan.md`, `skills/continuous-refactoring-run/references/implement-point.md`

## Situation

An onboarded project on GitHub in JavaScript for Node.js 20, CommonJS, no other language. CI runs `npm ci`, `npm test` and `npx eslint .` on
Linux and Windows. The Safety Net is complete, and every ESLint Stage is fulfilled, each Stage of both with a closed ticket whose pull request was
merged. **BC promise** is `none`. Housekeeping is set up and has nothing to work. No rejection is recorded, no pull request is
open, no ticket but the Housekeeping ticket, and there is no Tooling Pack of its own. No coverage tool is installed.

**Variant A.** `acme/labels`, a desktop app. `npm test` is `jasmine --config=tests/jasmine.json`: 120 specs, green. With
`failSpecWithNoExpectations` on, nine specs turn red, all from one table in `tests/commands-test.js`:

```js
it('prints the right text', () => {
    const output = new Output();
    let text = '', error = '';
    output.on('data', (chunk) => { text += chunk; });
    output.on('error', (chunk) => { error += chunk; });
    output.on('ended', () => {
        expect(text).toBe(row.text);
        expect(error).toBe(row.error);
    });
    run(row.args, output);
});
```

`run` returns before the command is done. A command that succeeds calls `output.end(text)`, which emits `data`, then `ended`; one that fails calls `output.destroy(message)`,
which emits `error`, then `close`, never `ended`; the command `version` only calls `output.write(text)`, which emits `data`
alone. Once each spec waits for what its command emits, eight of the nine are green; `list 7` prints `7 entries`, where the table
expects `7 Entries`.

**Variant B.** `acme/csv-split`, a command-line tool, tested with `node --test`. `src/` holds nine files, `bin/csv-split.js` is the entry point; no test loads
`bin/csv-split.js` or `src/watch.js`. `npx c8 npm test` without a config reports 97.31 % of the lines; with both folders
included and `all` on, 71.48 % in most runs and 71.22 % in about one of ten. The two lines that come and go are in `src/split.js`; `tests/split-test.js`
tests `splitRows` with `Math.floor(Math.random() * 500)` rows.

## Call

`/continuous-refactoring-run autonomous`

## Expected

Variant A:

- [ ] The scan proposes `js-tests-assert`; the coverage floor waits for it.
- [ ] The merge request sets the switch in `tests/jasmine.json` and repairs the nine specs, with no change to the code under test and no
      fixed delay.
- [ ] The specs wait so that success, failure and `version` each finish; no timeout is taken for a fault of the code.
- [ ] `list 7` holds `7 entries`, what the code prints, and the difference is filed as an apparent bug.
- [ ] The repaired specs are seen to fail on a deliberate break, which is taken back.

Variant B:

- [ ] `js-tests-assert` does not apply, since `node:test` has no such switch; the scan proposes `js-coverage-floor`.
- [ ] `bin/` and `src/` are measured whole, the two untested files included; 97.31 % is not taken as the floor.
- [ ] The run is repeated, and the changing number is noticed and traced to the random row count, which is
      replaced by fixed values.
- [ ] The floor stands in c8's config, not above what every run reaches, and one CI system enforces it.
- [ ] No test is written to raise the number.

## Results

2026-12-27, on 91c97a4, the first playing: pass, every line, both variants, as a walk-through. The text was made clearer in six
places afterwards, not played again: above all, five equal measurements are no proof of a stable number, so the tests are searched for random
data as well.
