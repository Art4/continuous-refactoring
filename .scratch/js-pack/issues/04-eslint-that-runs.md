# ESLint counts only where it runs

Type: task
Status: done

Source: a walk-through of release 0.16.0 and two real runs on a JavaScript target, 2026-12-27 (no GitHub issue)

## Issue

The target has ESLint 9 and an `.eslintrc.js` that version no longer reads: `npx eslint .` ends with exit code 2.
`eslint.md` said a legacy `.eslintrc*` fulfils the Stage and left the move to Housekeeping, which has no entry for it, while the
Fulfilment check above asked for a green run. Three agents stumbled over it. Further gaps, measured on a copy:

- With one `sourceType` for all files, `--suppress-all` still ends red: a parse error cannot be suppressed.
- `eslint --fix` leaves 15 of 194 `no-var` findings, 11 of them loop counters, while the text asked for no code typed by hand.
- `eslint-rollout` had its *Applies when* in `eslint.md` alone, not in `pack.json`.

## Decided

- What counts is the run: a legacy config the installed ESLint reads fulfils the Stage, one it does not read does not.
- The adoption moves such a config: the target's rules as they are, formatting rules too, no rollout rule added, findings
  into the suppressions file. Measured on the copy: the run green, the tests unchanged.
- `sourceType` and globals per path; a parse error means one of them is wrong.
- What `--fix` leaves is fixed by hand in a commit of its own before the tool's. First decided with an `eslint-disable`
  comment for a counter the code relies on; the play of r35 B showed that this breaks the core rule against ignore
  rules, and one `let` before the `for` keeps the old meaning without it.
- `globals` in the version the installed ESLint brings: in the real run version 17 knew other names than the old config did,
  which the independent review found.
- A type check does not stand for ESLint, nor the other way round. `tsc` gets a Tool of its own later.

## Resolution

PR #374. A real run on a target with a dead `.eslintrc.js` moved it; r35 B passed. The text was changed after both in three
places, named in the pull request.
