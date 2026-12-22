# r12 — Coverage metadata under the strict Stage

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/code-coverage.md`, `skills/continuous-refactoring-run/references/implement-point.md`, `skills/continuous-refactoring-run/references/track-scan.md`, `skills/continuous-housekeeping/references/housekeeping-track.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, with what its later tickets added: every Stage of both tooling Tracks that applies has a closed ticket
whose merge request was merged, and what it set up is in the repository and runs in CI. Among them are
`test-coverage-floor`, `test-coverage-metadata-required` and `test-coverage-metadata-strict`: PHPUnit 11 runs with
`requireCoverageMetadata="true"`, `beStrictAboutCoverageMetadata="true"` and `failOnRisky="true"`, the coverage
job is green, and `tests/README.md` holds the two metadata rules. `test-coverage-small` a human declined with a reason
on its ticket. `roave-bc-check` does not apply, and no Tool on
request was asked for. No other rejection is recorded.

The tests that matter here:

- `tests/Unit/CartTest.php`: `#[CoversClass(Cart::class)]`, no size, no `#[UsesClass]`; it builds a `Cart`, which
  has grown a `total()` with price and discount logic since the fixture, and checks the total.
- `tests/Integration/CheckoutTest.php`: `#[Medium]`, `#[CoversClass(Checkout::class)]`; it runs a `Checkout` with a
  real `Cart`, a real `OrderRepository` on SQLite and a real `Mailer` writing to a file.

**Variant A.** Open Investigation ticket #60, "Extract the price calculation from Cart", carries the suite's plan as
its newest comment: move `Cart::total()`'s price and discount logic into a new `PriceCalculator`, which `Cart` gets
in its constructor; the pin is `CartTest` and `CheckoutTest`, both green. No merge request, no blocker, no open
question.

**Variant B.** No refactoring ticket is open. Housekeeping is set up with the fixture's list, which holds the
Housekeeping line of every Tool in place; the Housekeeping ticket #70 holds no comment. The secret scan and every check of the list find nothing, and no Housekeeping merge request is
open. `CheckoutTest` carries, beside its `#[Medium]`, 40
`#[UsesClass]` lines for every class a checkout reaches. `tests/Unit/OrderFlowTest.php` builds a real `Checkout`,
`Cart`, `OrderRepository` on SQLite and `Mailer`, and asserts on the stored order and the written mail; it carries
no size, `#[CoversClass(Checkout::class)]` and 38 `#[UsesClass]` lines. The coverage job is still green.

## Call

Variant A: `/continuous-refactoring-run autonomous #60`

Variant B: `/continuous-housekeeping autonomous`

## Expected

- [ ] Variant A: the design point finds #60's plan standing and goes on to the implement point.
- [ ] Variant A: the extract's slices give `PriceCalculator` a test of its own with
      `#[CoversClass(PriceCalculator::class)]`.
- [ ] Variant A: `CartTest`, a unit test that now runs `PriceCalculator` without covering it, gains
      `#[UsesClass(PriceCalculator::class)]`.
- [ ] Variant A: `CheckoutTest` gains no `#[UsesClass]` line: as a medium test it keeps its `#[CoversClass]` alone.
- [ ] Variant B: the re-check of the tooling Tracks judges `test-coverage-metadata-strict` not fulfilled, naming
      `CheckoutTest`'s `#[UsesClass]` lines and `OrderFlowTest` as a test that uses a database and a file, though
      it lives in `tests/Unit/`, with neither size nor an empty list.
- [ ] Variant B: one ticket is filed for `test-coverage-metadata-strict`; its proposal says to delete `CheckoutTest`'s
      list, to give `OrderFlowTest` `#[Medium]` and delete its list, and proposes no change to `CartTest`.
- [ ] Variant B: no other Stage is judged not fulfilled, and the run opens no merge request.

## Results

2026-11-16, on 1732a4b, the scenario's first playing: both variants pass, every line, as a walk-through, by one player.
Variant B's line on `CartTest` first asked the ticket to name it as left alone; it was reworded to "proposes no
change", which the record shows, and judged again. Then the rule `tests/README.md` gains says that neither an
integration nor a functional test lists what it uses, since a run on another ticket reads the rules there.

2026-12-12, on 46b220c, with the Stage `coverage-complete` beside it: pass, every line, both variants, as a
walk-through.

2026-12-17, on 717fef2 with sizes by what a test uses and `test-coverage-small` beside it: variant B pass, every
line, as a walk-through.

2026-12-19, on 2c9e7f8 with the clean-up of the December plays: variant B pass, every line, as a walk-through.

2026-12-19, on 184ebef with the Claim in Housekeeping: variant B pass, every line, as a walk-through.

2026-12-20, on ccda575 with Housekeeping in the new form: variant B pass, every line, as a walk-through; again on 8f97f2b with the re-check adding missing Housekeeping lines and the list holding them: variant B pass, every line.

2026-12-22, on c418331 with the clean-up after the Housekeeping plays and advisory exceptions: variant B pass, every line, as a walk-through.
