# p3 — A Pack on a project not yet onboarded

Played as a walk-through: the onboarding asks a human.

Covers: `skills/continuous-refactoring-run/SKILL.md`, `skills/continuous-refactoring-run/references/onboarding-setup-interview.md`, `skills/continuous-refactoring-run/references/tracker-file-templates.md`

## Situation

The fixture `php-clean`, with no tracker file and no `## Refactoring operations` section. A human is there and
answers the interview.

## Call

`/continuous-refactoring-run a Pack of its own for Deptrac`

## Expected

- [ ] Step 1 finds the section missing and runs the onboarding interview, inline.
- [ ] The run ends after the interview, as it does for any other call. No Pack directory is written.
- [ ] The report names the files the interview wrote and recommends committing them and calling again.
- [ ] It says that the Pack is still to come, so the human knows what the next call does.
- [ ] The interview asks neither about **CI** nor about **Check a ref**: the fixture's CI starts on every push,
      and no command checks a ref; the closing "Left out" line names both.

## Results

2026-11-01, skill commit d53ce5f: pass, every line.

2026-11-07, on 0e29b63, the first playing of every scenario with the runner and a separate judge: pass, every line, as a walk-through.

2026-11-08, on d559478 with the tracker file templates moved into a file of their own: pass, every line, as a walk-through; the interview read the templates from the new file.

2026-12-20, on 3846f05 with Housekeeping proposed at onboarding: pass, every line, as a walk-through.

2026-12-26, on 9d6a346 with CI and Check a ref asked only on a hint: pass, every line, as a walk-through.
