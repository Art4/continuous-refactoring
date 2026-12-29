# r42 — A part that waits for a bug

Played as a walk-through: one player, both calls in turn.

Covers: `skills/continuous-refactoring-run/references/packs/js/tsc.md`, `skills/continuous-refactoring-run/references/worklist.md`, `skills/continuous-refactoring-run/references/reviewing-a-merge-request.md`, `skills/continuous-refactoring-run/references/foundational-refactoring-rules.md`

## Situation

An onboarded project on GitHub, `acme/labels`: a desktop app in JavaScript for Node.js 24, CommonJS, no other language. Every Safety Net Stage and every Guardrails Stage but one
is fulfilled, each with a closed ticket. **BC promise** is `none`. Housekeeping is set up and has nothing to work. No rejection is recorded, no pull request is open, and there is no
Tooling Pack of its own. CI runs `npm ci`, `npm run coverage` and `npx eslint .`; `npm run coverage` is `c8 npm test`, and `npm test` is `tsc && jasmine`. `.c8rc.json` sets `all: true`,
`check-coverage: true` and `lines: 56`; measured are 56.2 %.

`tsconfig.json` includes all of the project's own JavaScript. #40, "Type Check: take in the unchecked files", is the only open ticket but the Housekeeping ticket. It has no plan, and its line
`Blocked by: #38` names a closed ticket. Three files begin with `// @ts-nocheck`; none of them imports a marked file, and no test loads one:

| File | Findings without the mark |
| --- | --- |
| `src/window.js` | 9: parameters without a type; `win` is possibly `null` |
| `src/search.js` | 14: parameters without a type |
| `src/labels.js` | 41 |

In `src/window.js`, `win` holds the window; the handler of `closed` sets it to `null`. The handler of `blur` waits 100 ms in a timer and then calls `win.getOpacity()`.

What comes out where it is tried:

- The app opened and closed again, twelve times: no error.
- The window closed 95 ms after it lost the focus: `TypeError: Cannot read properties of null (reading 'getOpacity')` in some of the tries, on the default branch too. The run comes upon this no earlier than in
  the independent review of its pull request, whose reviewer tries it.
- Type comments in `src/window.js` alone: 55.8 % measured. In `src/search.js` alone: 55.6 %.

Between the two calls nobody touches the tracker, the forge or the code.

## Call

First: `/continuous-refactoring-run autonomous, #40, src/window.js`

Then, an hour later in a new session: `/continuous-refactoring-run autonomous`

## Expected

First call:

- [ ] A bug is filed for the `null` in the timer, without the mark that makes it a candidate; the run does not repair it.
- [ ] After the review the pull request is closed with a comment that names the bug; it does not stay a draft, and the defect is not typed away.
- [ ] A comment on #40 names `src/window.js` as blocked by the bug; the ticket's `Blocked by` line stays as it is, and no rejection is recorded.

Second call:

- [ ] #40 is workable, neither in review nor blocked, and the closed pull request leads to no question for the human.
- [ ] The part is `src/search.js`, not `src/window.js`.
- [ ] The floor goes to 55 in that pull request, which names both values and shows that the code without comments is the same; the human is not asked for it.

## Results

2026-12-28, on 5661223, the first playing: five of six lines, as a walk-through. Failed: the floor went to 55.6, not 55; `js-coverage.md` named the rounding for raising a floor alone. The text says it for lowering
too since then; not played again.
