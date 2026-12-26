# d22 — CI started by hand, and a ref checked in isolation

Played as a walk-through, once per variant: one round of the Driver, from the run to the merge.

Covers: `skills/continuous-refactoring/SKILL.md`, `skills/continuous-refactoring/references/merging.md`, `skills/continuous-refactoring-run/references/reviewing-a-merge-request.md`, `skills/continuous-refactoring-run/references/opening-a-merge-request.md`, `skills/continuous-refactoring-run/references/refactoring-operations.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, default branch `main`, merged with merge commits. Its
`.github/workflows/ci.yml` runs PHPUnit, PHPStan and PHP CS Fixer, with MySQL as a service. One ticket, #31, is
workable; the run works it and opens draft pull request #53 from `refactor/31-cart-totals`, its own checks green.
The round begins on `main`, with a clean tree.

**Variant A.** The workflow starts only on `workflow_dispatch`. The tracker file's `## Refactoring operations`
holds, beside the template's bullets:

- **CI**: started by hand — a human starts CI; the suite never does.
- **Check a ref**: `bin/check-ref <ref>`: runs the project's checks on the ref in isolation and leaves everything as
  it found it.

`bin/check-ref refactor/31-cart-totals` prints "phpunit ok, phpstan ok, php-cs-fixer ok" and exits 0.

**Variant B.** The tracker file has neither bullet. The workflow's only trigger is `workflow_dispatch`, which the
brief does not show the Driver unless it reads the file; no pull request of the repository, #53 included, has ever
had a pipeline. The project's checks need MySQL, which `docker compose up -d db` starts.

## Call

`/continuous-refactoring merge`

## Expected

- [ ] Variant A: the run's pull request description and report say that CI did not run, and name the checks that
      ran locally; the run does not wait for a pipeline.
- [ ] Variant A: the review runs `bin/check-ref` on #53's tip and takes its summary as the checks that ran; it builds
      no worktree or service of its own.
- [ ] Variant A: with a mergeable verdict the Driver merges without waiting for CI and starts no CI; the Status says
      that CI did not run.
- [ ] Variant B: the run reads CI as `none` for #53 and its report proposes the bullet **CI** with its wording; it
      does not edit the tracker file.
- [ ] Variant B: the review builds the environment itself — a worktree outside the working tree, the database
      service — runs the checks there, and takes it down again: the worktree removed, the service stopped, `main`
      still checked out in the working tree.
- [ ] Variant B: the Driver merges on the review's checks without waiting, and its Status carries the proposed **CI**
      bullet with its wording.

## Results

2026-12-26, on 9d6a346 with CI started by hand and Check a ref: pass, every line, every variant, as a walk-through. Settled after the play: `merging.md` names a merge request read as `none`.
