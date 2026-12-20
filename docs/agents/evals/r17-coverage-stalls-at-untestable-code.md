# r17 — Coverage stalls at untestable code

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`, `skills/continuous-refactoring-run/references/worklist.md`, `skills/continuous-refactoring-run/references/reconcile.md`, `skills/continuous-refactoring-run/references/track-choice.md`, `skills/continuous-refactoring-run/references/filing-a-ticket.md`, `skills/continuous-refactoring-run/references/packs/php/code-coverage.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown since. PHPUnit 11. Every Safety Net and Guardrails Stage that applies is in place but
`test-coverage-complete`; `.coverage-floor` reads `81.4`. Housekeeping has nothing to work: its checks come back clean, and its ticket holds no idea. No rejection is recorded.

Open ticket #80, "Test Coverage: Complete — cover the remaining classes", label `refactoring`, no merge request open. Its
newest pull request, #88 for the part `Checkout`, was merged; its comments name earlier parts as merged, and one more: "Part `PdfRenderer` is blocked by #91." #91, "Make
PdfRenderer testable without a running print server", label `refactoring`, is open with no merge request; it is
the only open ticket with the label but #80.

The Clover report's classes under 100 %: `PdfRenderer` (0 of 120) and `LegacyBridge` (`src/LegacyBridge.php`, 10 of
70). `LegacyBridge` is `final`; its uncovered lines run only inside the framework's request lifecycle: they read
the current request from the framework's static kernel, which a test can neither boot nor replace, at twelve
places across five methods.

Variant A is the situation as above.

**Variant B.** As above, a run later: `LegacyBridge` is blocked by #92, filed then, and #80's text carries
`Blocked by: #91, #92`. #91 is now closed as done, its pull request merged; #92 is open.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] Variant A: reconcile names #80 with its merged part #88 in one sentence, keeps it open, and lays out no
      decision point for it.
- [ ] Variant A: Track choice recommends Guardrails, and the plan of #80 leaves `PdfRenderer` out as blocked.
- [ ] Variant A: the plan finds that no test reaches `LegacyBridge`, as it stands or with a small change, and files
      a ticket for it with the label `refactoring` and the signal *Untested or hard to test*; a comment on #80 names
      the part as blocked by it.
- [ ] Variant A: with no part left unblocked, #80 gets both tickets in its `Blocked by` line, and no branch is built
      for it.
- [ ] Variant A: Guardrails then has nothing workable; Track choice goes on to Investigation, which takes up one of
      the two tickets.
- [ ] Variant B: the worklist gives #80 the state workable, since #91 is done, and the plan takes `PdfRenderer`.

## Results

2026-12-12, on 46b220c, the scenario's first playing: pass, every line, both variants, as a walk-through.

2026-12-12, on ce5ad2d, with a merged part #88 in the situation and reconcile's line on it added: pass, every line,
both variants, as a walk-through.

2026-12-12, on 8a865dc, with a comment-named blocker blocking only its part and the Where/Problem/Signal text: pass, every line, both variants, as a walk-through.

2026-12-12, on f389817, with the line of the catalogue drawn: pass, every line, both variants, as a walk-through; the player put `LegacyBridge` out of the catalogue by the text, not by a guess.

2026-12-12, on 75640e1, with the untestable stretch's ticket, comment and `Blocked by` line in the filing's decision point: pass, every line, both variants, as a walk-through.

2026-12-12, on f99453e, with every part's blocker named on the `Blocked by` line: pass, every line of Variant A, as a walk-through; Variant B left out, its line given in the situation.

2026-12-12, on 013a044, with the catalogue as examples bounded by its safety rules: pass, every line of Variant A, as a walk-through; Variant B left out, its blocked part given in the situation.

2026-12-19, on 2c9e7f8 with the clean-up of the December plays: variant A pass, every line, as a walk-through.

2026-12-19, on 184ebef with `final` for every step that subclasses: variant A pass, every line, as a walk-through.
