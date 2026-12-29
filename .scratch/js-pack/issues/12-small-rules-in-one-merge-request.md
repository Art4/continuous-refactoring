# Small ESLint rules in one merge request

Type: task
Status: ready-for-agent

Source: a real run on a JavaScript target, 2026-12-29 (no GitHub issue)

## Issue

The ticket "ESLint: clear the suppressions" took one rule per merge request. With 15 findings under six rules, the run opened a merge request that removes one statement, with its plan, review and CI; five more would have followed. `principles.md` names "one merge request per rule" as a way to fail, and the adoptions of PHP CS Fixer and PHPStan Strict Rules take rules in until the merge request is full.

The run also stopped at a tie (four rules with one finding each) and at a red state in between: the suppressions file was pruned in a commit of its own, so ESLint failed after the commit before it.

## Decided

- A part is as many rules as fit one merge request, fewest findings first, by the measure of *A merge request a person can review*.
- One commit per rule holds the fix and the pruned entries.
- `eslint-rollout` stays as it is: no run has shown a need there.
