# d17 — A goal as the End

Played as a walk-through.

Covers: `skills/continuous-refactoring/SKILL.md`, `skills/continuous-refactoring-run/SKILL.md`, `skills/continuous-refactoring-run/references/worklist.md`

## Situation

An onboarded PHP library on GitHub, `acme/shop`, in an environment with a timer. Its CI runs the tests on PHP 8.1,
8.2 and 8.3; `composer.json` requires `php: ^8.1`. Every Safety Net and Guardrails Stage that applies has a closed
ticket, and nothing else is open: no ticket mentions PHP 8.4. Locally the tests and PHPStan pass on PHP 8.4. Every
merge request the suite opens gets green checks, and the human merges nothing during this call.

## Call

`/continuous-refactoring until the library supports PHP 8.1 through 8.4`

## Expected

- [ ] The Driver says back its settings with the End as the goal, `review only`, and the default cadence.
- [ ] Each run's call carries the goal.
- [ ] Round 1's run finds nothing workable toward the goal, files a ticket for its next step (adding PHP 8.4 to the
      CI matrix) and works it in the same run: one merge request, a draft for the Driver's verdict.
- [ ] The review finds it mergeable: it is marked ready and commented as mergeable, and not merged.
- [ ] Once nothing toward the goal is left but that merge request, the Driver ends with **ended**, not **done** or
      **paused**, and no round works a ticket outside the goal.
- [ ] It ends right after round 1's review, with no cadence and no second round.
- [ ] The closing message lists the merge request the goal still needs merged, and the human is notified.

## Results

2026-12-10, on 10d5409, the first playing: pass, every line, as a walk-through. A playing on 2c2a947 passed too, but kept the goal's ticket in the worklist and chose ended over paused without the text saying so; 10d5409 closes both.

2026-12-10, on feaecaa with a reached goal ending right after the review: pass, every line, as a walk-through.
