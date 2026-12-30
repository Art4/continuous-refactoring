# An open ticket of a Stage that does not apply

Type: task
Status: done

Source: two real Housekeeping runs on a PHP target, 2026-12-30 (no GitHub issue)

## Issue

The target has an open ticket to introduce JavaScript tests, and its JavaScript was judged to be page scripts, for which `js-test-runner` does not apply. The text did not say which counts. Had the ticket counted, Safety Net would have been unfinished and neither run could have delivered: one brought updates, the other fixed seven advisories.

## Decided

- The judgement of *Applies when* counts. The open ticket stays open, is not workable, and holds nothing back: a wish for tests must not stop a security fix.
- A call that names the ticket has it worked all the same.

## Resolution

PR #394. r44 passed every line in both variants.
