# npm in the Safety Net and in Housekeeping

Type: task
Status: done

Source: measurements on a copy of a JavaScript target, npm 10.8.2 on Node.js 20, 2026-12-27 (no GitHub issue)

## Issue

The JavaScript Pack leaves the Role Package Management open, so Housekeeping builds npm's entries by itself. Measured:

- `npm audit` lists 89 packages. `npm audit fix` leaves 66; 9 of them have an advisory of their own, reached through 8 direct packages.
  "What is left becomes a ticket" would read as up to 66 tickets.
- For 4 of the 8 direct packages left the offered fix is an older version (`c8` 12 → 9, `sass-loader` 13 → 7, `node-sass` 9 → 3, `electron-builder`
  26 → 24), marked `isSemVerMajor` like an upgrade. `npm audit fix --force` takes them.
- `npm audit fix` and `npm update` install packages that need Node.js 22 under Node.js 20, with a warning only. `npm ci --engine-strict` was green before
  and fails after.
- One `npm audit fix` is not enough: a second run changed the lock file again, a third did not. `npm update` behaves alike.
- `npm outdated` lists 22 direct packages; with `--all`, 12 entries stay after `npm update`, so that check never comes back empty. `npm update --dry-run` then lists no `change`.
- `npm audit --omit=dev` shows 6 packages and leaves out Electron, which ships with the app.

## Decided

- One Tool `npm` for npm, pnpm and Yarn, one Stage in the Safety Net under the condition of `js-test-runner`, which waits for it: scripts beside PHP hold
  no Safety Net back. The Housekeeping entries hold wherever there are dependencies.
- No version older than the installed one counts as a fix, nor one whose `engines` leaves out the project's Node.js.
- A direct package that brings in one that needs a newer Node.js gets a narrower range in `package.json`. First decided was to put it back to its old version as the last
  step; a real run and its reviewer showed that the next `npm update` raises it again, and that naming all other packages in the command misses the indirect ones. Measured
  with the narrower range: `npm audit fix` and `npm update` come to rest, no warning, the tests green, 71 packages in the audit instead of 66.
- In the updates check only lines with `change` count: `npm update --dry-run` may list `add` lines though the lock file does not change.
- What is left is one ticket per direct package. `overrides` is proposed there at most, never set by the unit.
- The commands of pnpm and Yarn are not written down, since none was measured.

## Resolution

PR #381. r38 A and B passed; how a package is held back was added afterwards, as named in the pull request.

Two real runs on a target used this branch. The first moved CI to `npm ci`; the first wording on holding a package back failed there and was replaced. The second took
the audit from 89 packages to 70 and from 162 advisories to 90 and left five tickets for the seven direct packages that remain.
