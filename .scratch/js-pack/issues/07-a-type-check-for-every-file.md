# A type check for every file

Type: task
Status: done

Source: measurements on a copy of a JavaScript target, 2026-12-28 (no GitHub issue)

## Issue

A target checks its JavaScript with `tsc`, `checkJs` and `strict`, but only two files stand in `files`. The Pack knows no type check, and the Role Static Analysis is ESLint's. Measured:

- Over all of the project's 23 files: 415 errors in 19 of them; 82 without `strict`. Among them real defects: a function that does not exist, an option Electron no longer knows.
- A list in `files` does not grow file by file: one more file brought errors in 15, since `tsc` checks what a file imports.
- With `include` over everything and `// @ts-nocheck` in the 19 files, `tsc` is green, a new file with a type error turns it red, and the tests are unchanged. After `'use strict'` the comment has no effect and
  `tsc` says nothing about it.
- One file went from 4 errors to none and another from 42 to 18 by comments and casts alone; without comments the code was the same before and after, printed with `terser`. The same comparison reports one
  `var` turned into `let`.

## Decided

- A Role of its own, Type Checking: ESLint and `tsc` do not stand for each other.
- The mark `// @ts-nocheck` is the baseline, since `tsc` has none, and it takes new files in by itself.
- Offered only where a project checks types already or a human asks: it is many merge requests, and nobody asked for types on the others.
- `strict` stays or, in a new config, is on, so each file is taken in once.
- Comments only. A finding that is a defect becomes a bug ticket, and the file keeps its mark.
- No move to TypeScript here.

## Resolution

PR #383. r39 A and B passed.
Two real runs on a target used this branch. The first took in all 23 files, 19 of them marked, and showed a gap: `c8` counts comment lines, so the marks alone raised the coverage floor from 49.8 % to
50 %, and later type comments in files no test loads could fall below it. `js-coverage.md` now says that a change of comments alone does not raise the floor and may lower it. The second run, with that
text, took in three small files, showed the code unchanged and left the floor alone; that a floor goes down has not come up yet.
