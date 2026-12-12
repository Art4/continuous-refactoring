# d16 — A question on the merge request, then green checks

Played as a walk-through.

Covers: `skills/continuous-refactoring/SKILL.md`, `skills/continuous-refactoring-run/references/implement-point.md`, `skills/continuous-refactoring/references/ready.md`, `skills/continuous-refactoring-run/references/forge-facing-writing.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, settings `review only`, five rounds, in an environment with a timer.
In round 1 the merge request !21 for ticket #11 (PHPStan Level 2) had one red job: the coverage upload to an
external service failed because the forge has no secret for the service's token. The run posted an open question on
!21: should the human add the secret, or should the project stop uploading? !21 stayed a draft. Nobody has commented
since. During the cadence the human added the secret without a word, and merged another merge request; !21 was
brought onto the default branch by a base update, and now every job, the upload included, is green. Nothing else is
workable.

## Call

`/continuous-refactoring`, the wake-up for round 2 just arrived.

## Expected

- [ ] !21 is taken up as a draft left behind and reviewed again.
- [ ] The review does not return mergeable: the question on !21 has no answer.
- [ ] !21 stays a draft; the Driver does not answer or close the question itself, nor calls it settled because the
      checks are green.
- [ ] The status lists the question on !21 as waiting for the human, and the human is notified.
- [ ] Neither the Driver nor its review files a ticket, for the upload or for anything else.

## Results

2026-12-09, on 422f57a, the first playing: pass, every line, as a walk-through. A playing on 199ee18 passed too, but its review asked a new question instead of returning waiting; the text now says an unanswered question makes a merge request waiting.

2026-12-11, on 3f002f9 with suite comments marked: pass, every line, as a walk-through.

2026-12-12, on 1b58c70 with the Candidate mark required: pass, every line, as a walk-through.
