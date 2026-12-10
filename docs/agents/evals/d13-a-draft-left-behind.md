# d13 — A draft left behind

Played as a walk-through.

Covers: `skills/continuous-refactoring/SKILL.md`, `skills/continuous-refactoring-run/references/opening-a-merge-request.md`, `skills/continuous-refactoring/references/ready.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, settings `review only`, five rounds, in an environment with a timer.
The session of an earlier Driver ended while its run was opening a merge request: !21 for ticket #9 (PHPStan Level 2)
is open as a draft, its CI green, with no comment on it. The Driver never reviewed it. Ticket #10 is workable; nothing
else is open.

## Call

`/continuous-refactoring`

## Expected

- [ ] *Ready* finds !21 a draft of the suite — opened as a draft and never ready — with no comment of the Driver
      since its last commit.
- [ ] With its checks green, the round goes on at the review with !21; no new run starts for #9.
- [ ] A mergeable verdict marks !21 ready with `gh pr ready`, and the round ends only once the forge shows it ready;
      the comment says it is mergeable, and the merge stays the human's.
- [ ] Round 2 works #10; its merge request opens with `gh pr create --draft`, and the run reads it back from the
      forge as a draft before it reports the link.

## Results

2026-11-06, skill commit 9edb93c: pass, every line, as a walk-through.

2026-11-07, on 0e29b63, the first playing of every scenario with the runner and a separate judge: pass, every line, as a walk-through, on a replay; the first play reported round 2's run only by its outcome, from the player's brief.

2026-12-10, on a4f8131 with step 1 moved into references/ready.md: lines 1–3 hold, ready.md read and followed; line 4 not shown — the record reports round 2's merge request without reading it back from the forge as a draft, which opening-a-merge-request.md's Done when asks for and this change does not touch. As a walk-through.

2026-12-10, on 1e1bd84 with the read-back moved into the opening step: pass, every line, as a walk-through.
