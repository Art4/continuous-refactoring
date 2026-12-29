# Small ESLint rules in one merge request

Type: task
Status: done

Source: a real run on a JavaScript target, 2026-12-29 (no GitHub issue)

## Issue

The ticket "ESLint: clear the suppressions" took one rule per merge request. With 15 findings under six rules, the run opened a merge request that removes one statement, with its plan, review and CI; five more would have followed. `principles.md` names "one merge request per rule" as a way to fail, and the adoptions of PHP CS Fixer and PHPStan Strict Rules take rules in until the merge request is full.

The run also stopped at a tie (four rules with one finding each) and at a red state in between: the suppressions file was pruned in a commit of its own, so ESLint failed after the commit before it.

## Decided

- A part is as many rules as fit one merge request, fewest findings first, by the measure of *A merge request a person can review*.
- One commit per rule holds the fix and the pruned entries.
- A suppressions file that holds no entry (`{}`, what pruning leaves) counts as cleared.
- `eslint-rollout` stays as it is: no run has shown a need there.

Noted and left out: `eslint --fix` fixes every fixable rule at once, and the text does not say how to keep it to one rule where a file holds two; calling it file by file was enough in the run.

## Resolution

PR #388. A second real run on the same target took the remaining five rules (14 findings in 8 files) into one merge request with five commits, ESLint green after each. The line on `{}` came after that run.
