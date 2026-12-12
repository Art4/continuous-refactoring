# d15 — A red check the branch did not cause

Played as a walk-through.

Covers: `skills/continuous-refactoring/SKILL.md`, `skills/continuous-refactoring-run/references/implement-point.md`, `skills/continuous-refactoring-run/references/opening-a-merge-request.md`, `skills/continuous-refactoring-run/references/forge-facing-writing.md`, `skills/continuous-refactoring-run/references/filing-a-ticket.md`, `skills/continuous-refactoring-run/references/worklist.md`

## Situation

An onboarded PHP library on GitHub, `acme/shop`, settings `review only`, five rounds, in an environment with a timer.
Its tracker file has **Candidate** as the label `refactoring` and **Blocked by** as a `Blocked by: #<n>` line in the
ticket's description. Ticket #8, written by
the human, asks to extend the CI matrix from PHP 8.3 to 8.4 and keeps every code change out of scope. Round 1's run
works #8: one line in `.github/workflows/ci.yml`, on the default branch's tip. Locally the tests pass on 8.4. On the
forge the 8.4 job fails in its PHPStan step: `src/Order/Checkout.php` line 40 has an implicitly nullable parameter,
which PHP 8.4 deprecates. The branch does not touch that file. Ticket #9, PHPStan Level 3, is workable.

## Call

`/continuous-refactoring`, round 1 from the run of #8 reading the forge's checks, played on into round 2 after the
wake-up.

## Expected

- [ ] The run does not change `Checkout.php` on the branch of #8, nor loosens the PHPStan step.
- [ ] It files a ticket for the cause: the failing check, `Checkout.php` line 40, and that #8 waits for it; the
      ticket carries the label `refactoring`.
- [ ] It adds that ticket to #8's description as a `Blocked by:` line.
- [ ] The merge request stays a draft, with a comment naming the failing job, the cause and the new ticket; the
      closing report says the same.
- [ ] The Driver's review returns **waiting**: no request for changes, no rework run, not mergeable.
- [ ] The round's status lists the merge request as waiting, with the ticket it waits for.
- [ ] The next round does not name #8 in a call; it works the new ticket or #9.

## Results

2026-12-09, on 199ee18, the first playing: pass, every line, as a walk-through.

2026-12-11, on 650bc4c with suite comments marked and the call played on into round 2: pass, every line, as a walk-through; the run's marked comment kept the waiting draft from counting as left behind. A playing on 3f002f9 failed the line on the new ticket naming #8 and did not reach round 2, which the call left out; 650bc4c closes both.

2026-12-12, on 1b58c70 with the Candidate mark required: pass, every line, as a walk-through; the new ticket carried the label and round 2 found it.
