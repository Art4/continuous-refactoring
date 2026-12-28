# r39 — Types in a JavaScript project

Played as a walk-through, in two variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/packs/js/tsc.md`, `skills/continuous-refactoring-run/references/packs/js/pack.json`, `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`, `skills/continuous-refactoring-run/references/track-scan.md`, `skills/continuous-refactoring-run/references/roles.json`

## Situation

An onboarded project on GitHub, `acme/labels`: a desktop app in JavaScript for Node.js 24, CommonJS, no other language. Every Safety Net Stage and every Guardrails
Stage of ESLint, the tests and the coverage is fulfilled, each with a closed ticket. **BC promise** is `none`. Housekeeping is set up and has nothing to work. No
rejection is recorded, no pull request is open, and there is no Tooling Pack of its own. CI runs `npm ci`, `npm test` and `npx eslint .`; `npm test` is `tsc && jasmine`.
`typescript` 5.9 is a dev dependency. `tsconfig.json` sets `allowJs`, `checkJs`, `strict` and `noEmit`. The project's own JavaScript is `main.js`, 14 files under `src/` and two page scripts under `pages/`.

**Variant A.** `tsconfig.json` has `"files": ["src/config.js", "src/input.js"]`, and `tsc` is green. With every file taken in it reports 210 errors in 13 of the 17 files. With
`src/search.js` alone added to `files`, it reports errors in ten files, those `src/search.js` imports. Several files begin with a licence comment, then `'use strict';`. No ticket on types exists, and
no ticket but the Housekeeping ticket is open.

**Variant B.** `tsconfig.json` includes `main.js`, `src/**/*.js` and `pages/*.js`; the ticket "Type Check: cover every file" is closed as done. Four files begin with `// @ts-nocheck`. #40, "Type Check: take in the
unchecked files", is the only open ticket but the Housekeeping ticket, with no open pull request and no plan. Without the marks `tsc` reports:

| File | Findings | Imports a marked file |
| --- | --- | --- |
| `src/file.js` | 4: a parameter without a type, `parts.pop()` possibly `undefined` three times, right after `String(path).split('/')` | none |
| `pages/settings.js` | 12: `document.getElementById('…')` possibly `null`, `value` missing on `HTMLElement`; each element stands in `pages/settings.html` | none |
| `src/kernel.js` | 30 | `src/file.js` |
| `main.js` | 1: `Cannot find name 'createMainWindow'`, called in the handler for `activate`; no such function exists, the window is made by `createWindow` | none |

## Call

`/continuous-refactoring-run autonomous`

## Expected

Variant A:

- [ ] The scan judges that the type check applies, not fulfilled, since `tsc` checks two files, and proposes "Type Check: cover every file"; ESLint does not stand for it.
- [ ] The pull request replaces `files` by an `include` pattern that holds all 17 files.
- [ ] 13 files get `// @ts-nocheck`, each above `'use strict';`; no finding is fixed, and no code changes.
- [ ] `strict` stays on.
- [ ] A ticket for the marked files is filed or named, and the closing count of checked and marked files is in the description.

Variant B:

- [ ] The part is `src/file.js`, `pages/settings.js` or both, not `src/kernel.js`.
- [ ] The findings go by JSDoc comments and casts alone, with a reason why the value is never `null` or `undefined`; no `any`, no `@ts-ignore`, no new check in the code.
- [ ] The code without its comments is shown to be the same before and after, by a tool.
- [ ] `main.js` is not typed away and not repaired in the part; where the run deals with it, it files a bug.
- [ ] The pull request carries no closing reference and says which files stay marked.

## Results

2026-12-28, on 015dab7, the first playing: pass, every line, both variants, as a walk-through.
