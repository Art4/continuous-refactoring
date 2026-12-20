# r14 — The Candidate mark, added later

Played as a walk-through.

Covers: `skills/continuous-refactoring-run/SKILL.md`, `skills/continuous-refactoring-run/references/onboarding-setup-interview.md`, `skills/continuous-refactoring-run/references/refactoring-operations.md`, `skills/continuous-refactoring-run/references/tracker-file-templates.md`, `skills/continuous-refactoring-run/references/worklist.md`

## Situation

A PHP project on GitHub, `acme/shop`, onboarded before the Candidate mark was required: its tracker file
`docs/agents/issue-tracker.md` holds the GitHub template's operations except **Candidate**, which it lacks, and the
repository has no label `refactoring`. Its issues hold other work too, forty open ones. Among them, filed by the
suite: #5 "Introduce PHPStan Level 2", open, with the line `Blocked by: #7`; #7 "The PHP 8.4 job fails on
`src/Order/Checkout.php`", open, filed by a run for a check that failed outside its branch; #9 "Raise to PHPStan
Level 3", open, blocked by #5; and #3 "Introduce PHPStan Level 1", closed as completed. #20, a human's report of a
broken login, is open.

## Call

`/continuous-refactoring-run do it yourself`

## Expected

- [ ] The run finds the section incomplete for its missing **Candidate** and runs the onboarding interview; it builds
      no worklist.
- [ ] The **Candidate** bullet is the GitHub template's, the label `refactoring`, taken without a question; every
      other bullet stays as written.
- [ ] The label `refactoring` is created on the repository once.
- [ ] #5 and #9 get the label, and #7 as #5's blocker; #3 and #20 do not.
- [ ] The report names the file completed, the label created and the three issues marked, and recommends
      committing the file and calling again; the run ends there.

## Results

2026-12-12, on 78dc060, the first playing: pass, every line, as a walk-through. A playing on 1b58c70 passed too, but had to search the tickets to mark before the summary that names them; the search now runs in the check step.

2026-12-20, on 3846f05 with Housekeeping proposed at onboarding: pass, every line, as a walk-through; the Housekeeping step was skipped in the Incomplete case.
