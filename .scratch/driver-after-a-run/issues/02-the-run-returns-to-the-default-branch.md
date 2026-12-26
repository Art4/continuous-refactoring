# A run with a forge returns to the default branch after opening its merge request

Type: task
Status: done

Found in the d22 play on 2026-12-26 (no GitHub issue). Only the path without a forge checked out the default branch
again (`opening-a-merge-request.md`, step 5). With a forge the run ended on its branch, so the Driver's check after a
run (01, PR #353) checked out the default branch and named it in the Status in every round, and its reason in 01
did not hold.

## Resolution

`opening-a-merge-request.md`, step 4: after the forge's checks, the default branch is checked out again, and the
step's *Done when* says so; the review of a run alone reads the tip, not the working tree. The Driver's check stays:
it now catches only a run that broke this. Scenario r21 variant A gained a line for it.
