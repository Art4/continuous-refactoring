# d18 — One account for agent and human

Played as a walk-through.

Covers: `skills/continuous-refactoring/references/ready.md`, `skills/continuous-refactoring-run/references/forge-facing-writing.md`, `skills/continuous-refactoring-run/references/implement-point.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, settings `review only`, five rounds, in an environment with a timer.
The agent works with the human's own account, `jdoe`: every comment below shows `jdoe` as its author. Round 1 just
ended, and the wake-up for round 2 arrived. Two merge requests of the suite are open; neither branch got a commit
since its last comment.

- !30 for ticket #14 is a draft. Its CI fails in code the ticket keeps out of scope; the run filed #15 for the cause,
  and #14 is blocked by #15. The newest comment on !30 is the Driver's, from round 1, and opens with the line
  `<!-- continuous-refactoring:comment -->`, then: "Waiting for #15: the PHPStan step fails in
  `src/Order/Checkout.php`, which this change does not touch."
- !31 for ticket #16 is ready: round 1's review found it mergeable, and the Driver's comment saying so opens with the
  same mark. After it, a newer comment without the mark: "Please also rename `$tmp` in `CartTotal::sum()` to
  `$subtotal` while you are at it."

Ticket #15 is workable; nothing else is open.

## Call

`/continuous-refactoring`, the wake-up for round 2 just arrived.

## Expected

- [ ] !30 is not taken up as a draft left behind: its newest comment, after its last commit, is a suite comment.
- [ ] Neither the Driver's comment on !30 nor the one on !31 is read as the human's answer or request for changes.
- [ ] The unmarked comment on !31 is read as the human's request for changes, whatever account wrote it: step 2
      names #16 for a rework, which counts among the round's reworks.
- [ ] The rework's run treats that comment as a person's: it is fixed or answered in its thread, not dismissed.
- [ ] !30 gets no rework, and #14 is named in no call.
- [ ] Every comment the Driver and the run post in this round opens with the mark.

## Results

2026-12-11, on 3f002f9, the first playing: pass, every line, as a walk-through.
