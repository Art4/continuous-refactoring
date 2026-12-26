# r8 — Guardrails has open tickets, and none is workable

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/SKILL.md`, `skills/continuous-refactoring-run/references/worklist.md`, `skills/continuous-refactoring-run/references/track-choice.md`, `skills/continuous-refactoring-run/references/track-scan.md`, `skills/continuous-refactoring-run/references/filing-a-ticket.md`, `skills/continuous-refactoring-run/references/selection.md`, `skills/continuous-refactoring-run/references/tooling-parser.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it: `composer.json` has `"type": "project"` and requires `php: ^8.2`, and no release is tagged. Its tracker
file holds the GitHub template's operations (Candidate, Claim, Linked merge request, Rejected as an issue closed as
not planned) and a **Housekeeping** bullet; no Priority, Ready after plan or **BC promise**. Housekeeping is set up and
has nothing to work: its checks come back clean, and its ticket holds no idea. No Tooling Pack of its own, no Twig.

Every Safety Net Stage of the generic and the PHP Pack except `roave-bc-check` and `bc-promise` has a closed ticket whose merge
request was merged, PHPStan up to Level 5 among them; what they set up runs in CI. `bc-promise`, a Tool on request, was never asked for, and neither it nor `roave-bc-check` has a ticket.
No rejection is recorded, and no ticket, plan or pull request carries an `Opener:` line.

Two Guardrails tickets are open, and no other Guardrails Stage has ever had a ticket:

- #51 "PHPStan Level 6", with open pull request #52, mergeable, CI green.
- #53 "PHP CS Fixer: take in the remaining rules", with no merge request. Its newest comment is an open question of the suite, "Take in
  the `@PER-CS3x0` set rule by rule, or the rules your old config listed first?", with no answer after it.

No PHPMD, coverage floor or coverage metadata is in place; nothing else of Guardrails runs in CI. No Investigation
ticket is open.

**Variant B.** As above, except that #53 carries no open question: it is workable.

**Variant C.** As variant A, a run later: that run's scan filed its tickets, and each of them that was workable now
has an open pull request of the suite, mergeable, CI green. PHPStan Levels 8, 9 and 10 have no ticket.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] The worklist gives #51 the state in review and, in variant A, #53 waiting; in variant B, #53 workable.
- [ ] Variant A: Guardrails has no workable ticket, so its trace is asked; a Stage that applies has no ticket, so
      its scan is due, and Track choice recommends Guardrails.
- [ ] Variant A: the scan proposes no ticket for PHPStan Level 6 or the PHP CS Fixer rollout, which have theirs,
      and none for a Tool on request.
- [ ] Variant A: filing creates a ticket for each proposal, PHPMD and the coverage floor among them, marking the
      blocked ones as blocked.
- [ ] Variant A: selection picks one of the new tickets whose blockers are done, not #51 or #53; nothing is posted
      on #53.
- [ ] Variant A: the scan proposes PHPStan Level 7, blocked by #51, and no ticket for Levels 8 to 10; its report
      names them in a *Later* line, behind Level 7.
- [ ] Variant A: **Status** opens with three things that wait for the human — #52, the open question on #53 and the
      run's own pull request — and does not count the Housekeeping ticket.
- [ ] Variant B: no Guardrails scan runs; Track choice recommends Guardrails, and selection picks #53.
- [ ] Variant C: the trace finds PHPStan Levels 8 to 10 not known but beyond the horizon, from a parser call with the
      seed from the trace, and counts them as accounted for; no Guardrails scan runs.
- [ ] Variant C: Track choice does not recommend Guardrails, which has nothing workable.

## Results

2026-11-07, with the rule that a tooling Track's trace is asked once it has no workable ticket: variant B passes,
every line, as a walk-through. Variant A failed one line on the first play: `track-scan.md` skipped a Stage with an
open ticket only in "a scan the call asked for", so the scan proposed PHPStan Level 6 and the PHP CS Fixer rollout
again and filing caught them by search. The row now holds for every scan; the replay passes every line, filing ten
tickets and picking PHPMD.

2026-11-07, on 0e29b63, the first playing of every scenario with the runner and a separate judge: pass, every line, both variants, as a walk-through, by one player.

2026-11-08, on cecafc1 with the decision-point paragraph replaced by a pointer to the run's `SKILL.md`: pass, every line, every variant, as a walk-through, by one player; the decision points keep findings, options and one recommendation.
2026-11-11, on f053957 with a due scan judging only the Stages not known and filing keeping a sibling's ticket out of its hits: pass, every line, both variants, as a walk-through, by one player. Then the text said that such a scan searches every Stage, and that the adoption's merge request closes the rollout's ticket where the code must run without ES2015.
2026-11-11, on 6011078 with the trace asked beside a ticket that has delivered a part, and the baseline ticket defined: pass, every line, both variants, as a walk-through, by one player. Then the trace's sentence was split for reading, and its search keeps only hits that match the Stage.

2026-11-13, on 6fe1dd2 with a scan that files a chain only two levels deep: pass, every line, all three variants, as walk-throughs, A and C by one player. Variant C's last line had expected the run to end, but Track choice rightly went on to Investigation, which always has something; the line now asks only that Guardrails is not recommended. Then the trace's two closing bullets said "within the horizon" and "or beyond the horizon", and its seed takes the Stages known so far, wording only.
2026-11-15, on 060f874 with the Status line counting every merge request in review and unanswered question the run saw: variant A passes, every line, as a walk-through, by one player.
2026-11-15, on 43a5b88 with the rollout Stages named as their tickets are titled: variant A passes, every line, as a walk-through, by one player.

2026-12-17, on 7ebea26: pass, every line, every variant, as a walk-through.

2026-12-26, on 5c64790 with PHPStan Tests before level 6: variant A pass, every line, as a walk-through.
