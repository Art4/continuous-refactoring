# Reference: a coverage service

A target may send its coverage to a service, Codecov, Coveralls or SonarQube say, that measures the project's coverage per
merge request. The service may already be the floor a coverage Stage asks for (PHP:
`packs/php/code-coverage.md`, *`test-coverage-floor`*; JavaScript: `packs/js/js-coverage.md`), so read what it does before proposing one. `.coverage-floor`
below stands for the floor in the target, in JavaScript the number in the coverage tool's config. The suite recognises a
service and never sets one up, nor proposes to: an account, a token and the target's data at a third party are the human's
decision.

## Does it hold the floor?

A service holds the floor when it reports a failing check on a merge request that lowers the coverage of the whole
project. Its name does not count, nor does the upload step in CI, nor a badge. Read, in this order:

1. its configuration in the repository (Codecov: `codecov.yml` or `.codecov.yml`; SonarQube names its gate in its own
   settings);
2. where that leaves it open, the checks on the newest merge requests: does one of the service compare the project's
   coverage, and can it fail?

| Found | Verdict |
| --- | --- |
| a check on the whole project's coverage that can fail: against a fixed target, or against the base commit (Codecov: `target: auto`); a tolerance it allows is the target's choice | **holds the floor** |
| a check that always passes (Codecov: `informational: true`), a check on the changed lines alone, a comment or a chart | **shows only** |
| an upload, with neither a configuration nor a check to read | **unclear** |

- *Holds the floor* → the Stage's floor is fulfilled without `.coverage-floor`; what else the Stage asks for still
  counts. The in-place ticket or the report names the service and the check.
- *Shows only* → the floor is missing: the Stage proposes `.coverage-floor` and its CI step, after the
  upload so that a drop still reaches the service, and leaves the service as it is.
- *Unclear* → the proposal carries the question whether the service fails a merge request that lowers coverage
  (`filing-a-ticket.md`).

A target with `.coverage-floor` and a service that holds the floor keeps both; neither is proposed for removal.

## Where the service holds the floor

- **No file is written or raised.** What the suite's texts say about raising `.coverage-floor` does not apply. Against the
  base commit the floor moves by itself. A fixed target is raised in one case: the merge request that brings
  the last class to 100 % sets it to 100 where it stands in the repository, else its description asks the human to.
- **"`.coverage-floor` reads `100`"** in a Fulfilment check reads: the service's target is 100, or the base commit with no
  tolerance.
- **The suite still measures locally.** The numbers per file and class, and a merge request's coverage before and after,
  come from the run's own report, never from the service. "Under the floor" is then measured against that report's figure for the whole
  project.
- **A red check of the service** is red like any other (`opening-a-merge-request.md`, *The forge's checks*). One case is
  left to the human: a Stage may measure the floor anew because what is counted changed (PHP: *Two exceptions* in
  `packs/php/code-coverage.md`). The merge request then gives the value before and after with the reason the check is red, and
  stays open for the human to merge or not; the service's configuration is not changed for it.
