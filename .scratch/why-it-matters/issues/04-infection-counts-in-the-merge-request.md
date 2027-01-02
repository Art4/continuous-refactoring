# A coverage part's merge request names the Infection command and its counts

Type: task
Status: open
Blocked by: 05 (done)
Source: the grilling of `02-infection-when-minimum-visibility.md`, 2027-01-02

## What to build

`packs/php/code-coverage.md`, *Mutation testing* in a part, and `opening-a-merge-request.md`: the merge request of a
part that mutated its class names the command it ran and the counts, mutants generated, killed and escaped, next to the
escaped faults it lists with their reasons. The counts are a statement, not a threshold: a part is done at 100 %
coverage as before, and no minimum is set. A maintainer can run the command and compare.

Where the part could not run Infection locally, the merge request says so, as it does today.

## Done when

`code-coverage.md` and `opening-a-merge-request.md` say it, `r21` or another scenario that covers `code-coverage.md`
has a line for it and is played, docs and FAQ read true, a changelog fragment, tests and validator green.

## Comments
