# The check for npm updates

Type: task
Status: done

Source: a real Housekeeping run on a PHP target with JavaScript of its own, 2026-12-30 (no GitHub issue)

## Issue

The entry for updates asked for `npm update --dry-run` and lines that start with `change`. On npm 8.19 the command prints a sum and no such line, so the entry would never be due. Measured on npm 8.19 and 10.9: despite its name the command rewrites `node_modules/.package-lock.json`.

## Decided

- The check runs `npm update --package-lock-only --ignore-scripts` on a temporary copy and compares the versions in the two lock files. On npm 8.19, 10.9 and 11.19 it found the same 227 changed, 32 new and 30 removed packages, and none on a lock file that is current.
- Versions alone count: a newer npm may write the same lock file in another form.
- An older entry in a target's list is not replaced.

Noted and left out: a call that names a unit still runs every check of the list, in the run a mutation test of 15 minutes; optional packages that need a newer Node.js, which npm leaves out without a warning; a second `package.json` in the target.

## Resolution

PR #392. No scenario played: the command was measured on a real lock file.
