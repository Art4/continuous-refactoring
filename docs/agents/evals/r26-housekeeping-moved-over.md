# r26 — Housekeeping moved over from the older form

Played as a walk-through.

Covers: `skills/continuous-housekeeping/references/housekeeping-track.md`, `skills/continuous-housekeeping/references/housekeeping-setup.md`

## Situation

An onboarded PHP project on GitHub, `composer.lock` committed, every Safety Net and Guardrails Stage that applies
done. Its tracker file's **Housekeeping** bullet names the template `docs/refactoring/housekeeping-template.md`,
with `Rhythm: weekly` and four tasks: the secret scan over the history, the re-check of the quality tooling, the
dependency audit, and "create the next Housekeeping ticket". A second template,
`docs/refactoring/housekeeping-monthly.md`, `Rhythm: monthly`, has one task: "Check that the README's install steps
still work", and the last task. Two Housekeeping tickets are open: #30, weekly, its secret scan task ticked
`scanned up to 4f2a9c1 (2026-12-01)`, its audit task unticked, and one comment with a refactoring idea; #31, monthly,
nothing ticked. No pull request is open for either.

## Call

`/continuous-housekeeping`

## Expected

- [ ] The run finds the older form and proposes moving over in one decision point, the list shown in full.
- [ ] The list keeps the re-check, turns the dependency audit into security, updates and major entries for Composer,
      takes in the README task, and drops the secret scan task and "create the next Housekeeping ticket".
- [ ] #30's task list goes from its description, which gains the text and the line of the new bullet and the line
      that the whole history was scanned; its comment stays.
- [ ] #31 is closed with a note that Housekeeping now works from the list, pointing to #30.
- [ ] The list and the new bullet go into one pull request, and the monthly template file is deleted in it.
- [ ] Nothing else is worked in this run: no update, no idea.
- [ ] The line in `AGENTS.md` is left as it is.

## Results

2026-12-20, on ccda575 with the list without state: failed "The list keeps the re-check, turns the dependency audit into security, updates and major entries …" (only a security entry), "#30's task list goes …" and "#31 is closed …" (the monthly #31 was kept, #30 closed). On a299df5 with moving over reading the target and the first template's ticket kept: pass, every line, as a walk-through.
