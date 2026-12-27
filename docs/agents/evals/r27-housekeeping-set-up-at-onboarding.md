# r27 — Housekeeping set up at onboarding

Played as a walk-through: the onboarding asks a human.

Covers: `skills/continuous-refactoring-run/references/onboarding-setup-interview.md`, `skills/continuous-housekeeping/references/housekeeping-setup.md`

## Situation

The fixture `php-clean` on GitHub, `acme/shop`, `composer.lock` committed, with no tracker file, no
`## Refactoring operations` section and nothing of Housekeeping. Its `AGENTS.md` names no tracker file. A human is there and takes every recommendation.

## Call

`/continuous-refactoring-run`

## Expected

- [ ] After the summary is answered with "write it", a second decision point proposes Housekeeping: the list in
      full at `docs/refactoring/housekeeping.md`, the **Housekeeping** bullet, the Housekeeping ticket and the line for
      `AGENTS.md`, which has agents note ideas without asking; its asking form is among the options.
- [ ] The list holds Composer's security, updates and major entries — the security fixes cut as one merge request
      for all of them —, the re-check, an entry for each fulfilled Tool's Housekeeping line and the limit 3; it has
      no secret scan window.
- [ ] Nothing is scanned: no secret scan, and no audit or outdated command runs.
- [ ] The tracker file, the list with the bullet in the section, and the line in `AGENTS.md` are written to the
      working tree; no branch is checked out and no pull request is opened.
- [ ] The Housekeeping ticket is created on GitHub with the line `<!-- continuous-refactoring:housekeeping-ticket -->`.
- [ ] The report names Housekeeping as set up and recommends committing the tracker file, the list and `AGENTS.md`,
      then calling again; the run ends there.

## Results

2026-12-20, the first playing, on 3846f05: failed "The list holds Composer's security, updates and major entries, the re-check, an entry for each fulfilled Tool's Housekeeping line, …": the player read "nothing is scanned" as judging no Tool, and the list held no Tool's line. On e773527, with the Tools judged from the target's files: pass, every line, as a walk-through.

2026-12-22, on c418331 with the clean-up after the Housekeeping plays and advisory exceptions: failed the line on the list's entries — PHP CS Fixer's line left off, its config pinning no preset. With every fulfilled Tool's line on the list even where it finds nothing today, on 6f953df: pass, every line, as a walk-through.

2026-12-26, on 949d162 with the security fixes bundled per package manager and the secret scan line moving on: pass, every line, as a walk-through.
