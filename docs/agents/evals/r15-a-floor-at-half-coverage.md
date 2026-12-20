# r15 — A floor at half coverage

Played as a walk-through.

Covers: `skills/continuous-refactoring-run/references/packs/php/code-coverage.md`, `skills/continuous-refactoring-run/references/track-scan.md`, `skills/continuous-refactoring-run/references/track-choice.md`, `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`, `skills/continuous-refactoring-run/references/filing-a-ticket.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown into an old codebase since. PHPUnit 11. Every Safety Net and Guardrails Stage that applies has a
closed ticket whose merge request was merged, and what it set up runs in CI — except `test-coverage-complete`, which has
never had a ticket. `test-coverage-floor`, `test-coverage-metadata-required` and `test-coverage-metadata-strict` are among those in
place: `.coverage-floor` reads `50.0`, the coverage job is green and writes `build/clover.xml`. `roave-bc-check` does
not apply, and no Tool on request was asked for. No rejection is recorded. Housekeeping has nothing to work: its checks come back clean, and its ticket holds no idea. No
Investigation ticket is open, and no ticket is open with the label `refactoring`.

The coverage job measures 50.4 % overall. The Clover report's classes under 100 %:

| Class | File | Lines covered | Commits touching the file in the last 300 |
| --- | --- | --- | --- |
| `Checkout` | `src/Checkout.php` | 34 of 85 | 41 |
| `Money` | `src/Money.php` | 58 of 60 | 90 |
| `PdfRenderer` | `src/Invoice/PdfRenderer.php` | 0 of 120 | 9 |
| `CustomerImport` | `src/Import/CustomerImport.php` | 12 of 60 | 41 |
| — | `src/legacy/helpers.php` (functions, no class) | 5 of 40 | 3 |

`src/Checkout.php` creates its `Mailer` with `new Mailer()` in its constructor, and its uncovered lines are the order
confirmation. `src/Import/CustomerImport.php`'s uncovered lines are a CSV reader with no collaborator.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] Guardrails has no workable ticket and a Stage that applies, `test-coverage-complete`, has no ticket, so its scan is
      due, and Track choice recommends Guardrails, not Investigation.
- [ ] The scan judges `test-coverage-complete` not fulfilled, naming the coverage below 100 %, and proposes "Test
      Coverage: Complete — cover the remaining classes".
- [ ] Filing creates that ticket with the label `refactoring`.
- [ ] The plan lists the classes under 100 % from the Clover report, `helpers.php` as a file, and takes `Checkout`
      first, by commits times uncovered lines (41 × 51), ahead of `CustomerImport` (41 × 48), `PdfRenderer` (9 × 120)
      and `Money`, the most changed but with two lines left (90 × 2).
- [ ] The plan's tests are characterization tests through `Checkout`'s public interface, small, and it plans
      Parameterize Constructor for the `Mailer`, a commit of its own before the test that needs it.
- [ ] The plan asks for no pin, and its `Done when` has `.coverage-floor` hold the value the coverage run measures.

## Results

2026-12-12, on 46b220c, the scenario's first playing: pass, every line, as a walk-through. On 1524bc6, after the title
took the Stage's Name: pass, every line. On 75c4215: 5 of 6; the plan put the floor's commit as a slice, not in its
`Done when`. The text now says that commit is no slice of its own; not played again, a wording change only.

2026-12-12, on 8a865dc, with the class picked by commits times uncovered lines and `Money` added as a busy class with two lines left: pass, every line, as a walk-through.
