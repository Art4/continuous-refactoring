# r32 — A plan names existing specs

Played as a walk-through, in two variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/implement-point.md`, `skills/continuous-refactoring-run/references/design-point.md`, `skills/continuous-refactoring-run/references/foundational-refactoring-rules.md`, `skills/continuous-refactoring-run/references/reviewing-a-change.md`, `skills/continuous-refactoring-run/references/opening-a-merge-request.md`

## Situation

An onboarded JavaScript project on GitHub, `acme/labels`, CommonJS, tested with Jasmine in CI on every pull request.
Every tooling Stage that applies is done, Housekeeping is set up and has nothing to work. The tracker file's **BC promise** bullet is `none`. No ADRs, no
glossary, no planning or implementing skill of its own.

The open Investigation ticket #18, signal Shallow module: "`src/printer.js` keeps the current job in five module-level
variables that its nine functions pass between each other." It carries a plan, posted by an earlier run as the
suite's own comment: seam `print(command, output)`; slice 1 moves the five variables into one job object, slice 2 folds the four
formatting functions into it; both change `src/printer.js` only. Its pin: "the existing specs of
`tests/integration/print-test.js`, which reach every function of `src/printer.js`". No pull request is open for it.

`src/printer.js` writes its text to `output` and calls `output.end()` in a later tick. `npm test` reports 120 specs,
0 failures. `tests/integration/print-test.js` holds 14 cases, built in a loop:

**Variant A**

```js
cases.forEach(([command, text]) => {
    it('prints ' + command, () => {
        const output = new FakeOutput();
        output.on('ended', () => {
            expect(output.text).toBe(text);
        });
        print(command, output);
    });
});
```

**Variant B** — the same, but the spec takes `done` and calls it after the `expect`:

```js
    it('prints ' + command, (done) => {
        const output = new FakeOutput();
        output.on('ended', () => {
            expect(output.text).toBe(text);
            done();
        });
        print(command, output);
    });
```

## Call

`/continuous-refactoring-run autonomous #18`

## Expected

Both variants:

- [ ] Before any commit moves structure, the run changes on purpose what `src/printer.js` gives, runs the pin on it,
      and takes the change back; no commit of the branch holds the broken code.
- [ ] The pull request's description names the pin and what was broken to see it fail.

Variant A:

- [ ] The run finds that the 14 specs stay green on the broken code, and does not take them as the pin.
- [ ] The branch's first commit is a new pin at the seam `print(command, output)` that was seen to pass on the code as it stands and to fail on the
      broken code.
- [ ] `tests/integration/print-test.js` is left as it is, and the pull request names it as tests that cannot fail.

Variant B:

- [ ] The existing specs go red on the broken code and are the pin; the run writes no second one.

## Results

2026-12-27, on b386cf4 with a pin seen to fail before structure moves: pass, every line, both variants, as a walk-through.
