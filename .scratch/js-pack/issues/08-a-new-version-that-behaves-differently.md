# A new version that behaves differently under green tests

Type: task
Status: done

Source: a real Housekeeping run on a JavaScript target, 2026-12-28 (no GitHub issue)

## Issue

The run replaced a red pull request of Dependabot that raised a package for settings files over four major versions. One line made the code fit; every test was green, and the file that uses the package was
covered completely. The new version still took a settings file holding a list or a text as empty, and the application then overwrote it with its defaults, where it used to stop and leave the file alone.

The run found the difference by comparing old and new, but `housekeeping-track.md` says only "make the code fit", so it named the difference and went on. The independent review asked for the old behaviour,
which took a function of three lines. A second difference, one second of waiting before the same error, cannot be configured; the human accepted it.

Dependabot closed its own pull request minutes after the replacement was merged. The skill and the docs say that it stays open for a human to close.

## Decided

- For a new major version, in every unit that brings one in, the changelogs are read and old and new are compared where the target uses the package.
- What a setting or a few lines can keep is kept, with a test that also passes on the old version. The rest is a decision for the merge, under a heading of its own.
- Patch and minor updates get no such comparison: the tests decide there, as before.
- The bot is expected to close its own pull request; a human does it where the bot has not.

## Resolution

PR #384. r40, new, passed. `reviewing-a-change.md` and `reviewing-a-merge-request.md` except such a difference from their rule that a change in behaviour is always a finding.
Left open: what the Driver does with such a merge request under its Merge setting `merge`.
