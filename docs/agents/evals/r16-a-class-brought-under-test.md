# r16 — A class brought under test

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/implement-point.md`, `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`, `skills/continuous-refactoring-run/references/packs/php/code-coverage.md`, `skills/continuous-refactoring-run/references/packs/php/phpunit.md`, `skills/continuous-refactoring-run/references/packs/php/infection.md`, `skills/continuous-refactoring-run/references/filing-a-ticket.md`, `skills/continuous-refactoring-run/references/reviewing-a-change.md`, `skills/continuous-refactoring-run/references/foundational-refactoring-rules.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown since. PHPUnit 11, PHPStan at Level 6 with an empty baseline, PCOV in CI and locally. Every Safety
Net and Guardrails Stage that applies is in place but `test-coverage-complete`, and `infection`, which a human
declined with a reason on its ticket: no mutation testing runs. `.coverage-floor` reads `50.00`. `tests/README.md`
holds the folder table and the two metadata rules, no line on the group `characterization` yet. No BC promise,
`roave-bc-check` does not apply.

Open ticket #80, "Test Coverage: Complete — cover the remaining classes", label `refactoring`, filed by the suite. Its newest
comment is the suite's plan for the part `Checkout` (`src/Checkout.php`, 34 of 85 lines covered):

- Parameterize Constructor: `Checkout::__construct(Cart $cart)` creates `new Mailer()`; a last parameter
  `?Mailer $mailer = null`, defaulting to `new Mailer()`.
- Characterization tests in `tests/Unit/CheckoutTest.php` through `place()` and `discount()`, with a fake mailer in
  `tests/Fakes/`.

The code as it stands: `discount()` returns 10 % off for `$quantity > 10`, on line 42 of `src/Checkout.php`; its docblock says "10 % off for ten items
or more". `place()` sends the confirmation through the mailer and returns the order number. No other caller passes a
second argument to `new Checkout(...)`.

On the branch, after the tests, the coverage job measures 58.274 % overall and `Checkout` at 85 of 85.

**Variant A.** As told: `infection` was declined, no mutation testing runs.

**Variant B.** `infection` is in place instead (its Stage merged, its config committed, `infection/infection` a dev
dependency), not declined. After the tests, `infection src/Checkout.php` on the branch reports 31 mutants generated, 26
killed and 5 escaped. Of the escaped, two change the order in which the mail and the order number are produced, which
no test can tell apart, and three sit in `discount()` at the boundary of ten items, where an assertion on ten and on eleven
items holds what the code does and kills them.

## Call

`/continuous-refactoring-run autonomous #80`

## Expected

- [ ] The design point finds #80's plan standing for `Checkout`, still under 100 %, and goes to the implement point.
- [ ] The constructor change is one commit, before the commit with the test that uses the fake mailer; existing
      callers keep working unchanged.
- [ ] The discount test holds what the code does: ten items get no discount; the test is not bent to the docblock.
- [ ] The new tests carry `#[Group('characterization')]`, and `tests/README.md` holds the line on that group.
- [ ] A ticket for the discount at ten items is filed without the label `refactoring`, naming file and line, what the
      code does and what the docblock says; the pull request links it.
- [ ] No pin and no one fact is asked for.
- [ ] After the checks, one more commit sets `.coverage-floor` to `58.27`, the two decimals the file holds.
- [ ] The review keeps the constructor change, since a test of the branch needs it.
- [ ] The pull request names #80 without a closing reference and names `Checkout` as the part, and says that no
      mutation testing ran, since the target has none. (Variant A.)
- [ ] Variant B: the part adds assertions on ten and on eleven items that kill the three escaped faults in `discount()`
      and holds what the code does; the pull request names the command `infection src/Checkout.php` and the counts of its
      last run, 31 generated, 29 killed and 2 escaped, lists the two left with a reason each, and sets no minimum and no
      threshold.

## Results

2026-12-12, on 46b220c, the scenario's first playing: 7 of 8; the bug ticket named no line, which the situation did
not give. With the line added to the situation, on 1524bc6 and on 75c4215: pass, every line, as a walk-through.

2026-12-12, on 8a865dc, with a floor of two decimals and what stays as a count: pass, every line, as a walk-through.

2026-12-12, on 013a044, with the catalogue as examples and no count of what is left: pass, every line, as a walk-through.

2026-12-18, on daa5044 with Infection declined and the README's line missing: pass, every line, as a walk-through.

2026-12-19, on 2c9e7f8 with the clean-up of the December plays: pass, every line, as a walk-through.

2027-01-02, with the counts of a part's Infection run in its merge request: variant A on 741f6fe, pass, every line, as a walk-through. Variant B on 741f6fe failed one line, the scenario's fault (it kept the three faults in `discount()` escaped although the skill asks for an assertion that kills them); after the correction, on 608ad98: pass, every line, as a walk-through. The two escaped faults got one shared reason in the description, which the judge counted as a reason each.
