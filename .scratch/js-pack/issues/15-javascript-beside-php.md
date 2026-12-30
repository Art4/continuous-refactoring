# JavaScript beside a PHP application

Type: task
Status: done

Source: a dry run on a PHP target with JavaScript of its own, 2026-12-30 (no GitHub issue)

## Issue

- npm's Housekeeping entries apply where the Stage `npm` does not. CI then may never build the frontend before a merge, and an update that breaks the build stays unnoticed.
- ESLint's Housekeeping entry, `--prune-suppressions`, was due on a target with ESLint 8, which does not know the option, and without a suppressions file.
- The target's `eslint resources/` was green in CI, `npx eslint .` red over two config files. The text did not say which counts.
- `.vue` files were in no text. A planted undefined variable in a component left the lint green.

## Decided

- The unit runs a build CI does not run before a merge; a package that breaks it is treated like one that turns the tests red.
- The entry for the suppressions only where a suppressions file is committed.
- An existing config is measured by the target's own command. What it leaves out is named, not filed.
- `.vue` files need the framework's plugin: a fresh adoption takes it in, an existing config is left as it is.

Noted and left out: a second `package.json` in the target, where the line between a program and page scripts runs, older npm entries in a list that are never replaced, and an `npm test` that belongs to another language.

## Resolution

PR #391. r43 passed every line. Not reached by it: the re-check that would add the suppressions entry, and a fresh adoption with `eslint-plugin-vue`.
