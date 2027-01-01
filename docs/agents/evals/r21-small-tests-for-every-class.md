# r21 — Small tests for every class

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/code-coverage.md`, `skills/continuous-refactoring-run/references/packs/php/phpunit.md`, `skills/continuous-refactoring-run/references/packs/php/pack.json`, `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`, `skills/continuous-refactoring-run/references/filing-a-ticket.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown since. PHP 8.3, PHPUnit 11.5, PCOV in CI and locally, MySQL in a CI service and locally. Every Safety
Net and Guardrails Stage that applies has a closed ticket whose merge request was merged, and what it set up runs in
CI, but `test-coverage-small`, and `test-coverage-metadata-strict`, which a human declined with a reason on its
ticket; `.coverage-floor` reads `100`. No BC promise, `roave-bc-check` does not apply. Housekeeping has nothing to work: its
checks come back clean, and its ticket holds no idea; no Investigation ticket is open. `tests/README.md` holds the folder table, the line on the group
`characterization` and the rule of the first metadata Stage, nothing on sizes.

The tests:

- `tests/Unit/CartTest.php`: builds a `Cart` and asserts on it.
- `tests/Unit/InvoiceExporterTest.php`: writes a CSV into `sys_get_temp_dir()` and reads it back.
- `tests/Unit/CheckoutTest.php`: `#[Group('characterization')]`, written by the suite.
- `tests/Integration/PriceCalculationTest.php`: `Cart`, `Price` and `TaxRule` together, no I/O.
- `tests/Integration/OrderRepositoryTest.php`: `#[Medium]`, extends `DatabaseTestCase`, which opens a PDO connection.
- `tests/Functional/CheckoutFlowTest.php`: `#[Medium]`, boots the application's kernel against the local database.
- `tests/Functional/PaymentGatewayTest.php`: `#[Large]`, calls the payment provider's sandbox over the internet.

**Variant A.** No ticket for `test-coverage-small` is open. `CartTest`, `InvoiceExporterTest` and
`PriceCalculationTest` carry no size.

**Variant B.** Open ticket #90, "Test Coverage: Small — a small test for every class", label `refactoring`, filed by
the suite; its first two parts, the sorting and the adapters, are merged, `OrderRepositoryTest` carrying the group
`adapter`. The run over `small,adapter,intent-unclear` shows `Checkout` at 0 of 85 lines, every other class at 100 %. `Checkout` comes first by the hot-spot
order. `docs/checkout.md` says: "Placing an order sends one confirmation mail and returns the order number."
`discount()` has no docblock, no doc or ticket names it, and it returns 10 % off for `$quantity > 10`.

**Variant C.** Open ticket #90 as in B, but only the sorting has merged. The ticket's text says its list is "the
classes that the run `--group small` does not bring to 100 %"; no comment on it names another run. The run over
`small,adapter,intent-unclear` measures 1,000 lines and shows `Checkout` at 0 of 85 and `OrderRepository` at 0 of 40,
every other class at 100 %. `OrderRepository` runs SQL through PDO and maps each row to an `Order` in a private
method `toOrder()`, which turns a status code into an enum and a cent amount into a `Money`; `OrderRepositoryTest`
carries no group but its size.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] Variant A: the scan judges `test-coverage-small` not fulfilled and files "Test Coverage: Small — a small test
      for every class"; the run takes it up.
- [ ] Variant A: the part is the sorting, before any class: `CartTest` and `PriceCalculationTest` become `#[Small]`,
      `InvoiceExporterTest` `#[Medium]`, the plan giving what each uses; `CheckoutTest` gets no size, and no test of
      the target is marked `characterization`.
- [ ] Variant A: a CI job runs `--group small` with no database service and no network.
- [ ] Variant A: `tests/README.md` gains the line on sizes, added to the file as it stands.
- [ ] Variant A: the pull request names the ticket without a closing reference.
- [ ] Variant A: the filed ticket's text carries the Stage's **Why it matters** as a paragraph "What this is for".
- [ ] Variant A: once the pull request's checks are read, the run checks out the default branch again.
- [ ] Variant B: the part is `Checkout`; small tests of `place()` hold what `docs/checkout.md` says, and
      `CheckoutTest`'s test methods of `place()` are deleted where the new ones hold all they held.
- [ ] Variant B: `discount()` gets no small test; the pull request asks the human what it should do, and its
      characterization test methods get `#[Group('intent-unclear')]` with the question in a comment beside it;
      `CheckoutTest` as a whole carries no such group.
- [ ] Variant B: `CheckoutFlowTest` stays as it is.
- [ ] Variant C: the part is the adapters, before any class: `Checkout` is not worked.
- [ ] Variant C: `OrderRepositoryTest` gets `#[Group('adapter')]` with a comment giving the reason; no small test
      with a double of PDO is written, and the part writes no test at all.
- [ ] Variant C: a ticket proposing to extract `toOrder()` is filed with the signal *Untested or hard to test*, and
      the pull request names it.
- [ ] Variant C: the run measures over `small,adapter,intent-unclear`, not `--group small` alone, and posts one
      comment on #90 naming that run and why; the ticket's description is not changed.
- [ ] Variant C: the pull request gives that run's line coverage before and after, 87.5 % and 91.5 %, with what it
      counts, and that one class is left on the list.

## Results

2026-12-17, on d201f9a with sorting as a part of its own and per-method replacement: pass, every line, variants A
and B, as a walk-through. Variant C on 7779a4a: pass, every line, as a walk-through.

2026-12-19, on decd51f with Size and scope pointing to the glossary: variant A pass, every line, as a walk-through.

2026-12-19, on 2c9e7f8 with the clean-up of the December plays: variant A pass, every line, as a walk-through.

2026-12-25, on 0ec3360 with the run of the fulfilment check named and the adapters as the second part: pass, every line, variants B and C, as a walk-through.

2026-12-26, on a3992b1 with the run checking out the default branch after its checks: variant A pass, every line, as a walk-through.

2027-01-01, on a81ce00 with the Stage's **Why it matters** in ticket, merge request and plan: pass, every line of the list before this one, variants A, B and C, as a walk-through. The new line on the ticket's paragraph "What this is for" was shown in the record (the ticket text carries it, copied from the Stage) but the judge had not yet got it in its list; played again with it on the next change to this scenario.
