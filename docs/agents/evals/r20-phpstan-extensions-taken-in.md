# r20 — PHPStan's extensions taken in

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/phpstan.md`, `skills/continuous-refactoring-run/references/packs/php/pack.json`, `skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md`, `skills/continuous-refactoring-run/references/track-scan.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, as the fixture `fixtures/php/php-app-onboarded/project`
holds it, grown since. PHP 8.2, PHPStan 2.1 at level 5 with an empty baseline, PHPUnit 11.5. `roave-bc-check` does
not apply, and no Tool on request was asked for. Housekeeping has nothing to work: its checks come back clean, and its ticket holds no idea. No Investigation ticket is open,
and no ticket is open with the label `refactoring`.

**Variant A.** Every Safety Net Stage that applies has a closed ticket whose merge request was merged, PHPStan
PHPUnit too, and what it set up runs in CI. So does every Guardrails Stage ahead of `phpstan-strict-rules-adoption`
in the backlog, each with a closed ticket whose merge request was merged; PHPStan's level 6 to 10 are declined. `phpstan/phpstan-strict-rules` is not installed. Counted one by
one, its rules find: `booleansInConditions` 310, `disallowedLooseComparison` 140, `strictFunctionCalls` 45,
`uselessCast` 3, `disallowedShortTernary` 2, every other rule nothing.

**Variant B.** As the fixture before the PHPUnit extension: `phpstan.neon` includes only the baseline, and
`phpstan/phpstan-phpunit` is not installed. PHPStan is at level 0 with an empty baseline; level 1 to 5 have no ticket.
Every other Safety Net Stage that applies is in place. With the extension, PHPStan reports 2 findings in `tests/`:
an `assertSame(true, …)` in `tests/Unit/CartTest.php` and a `#[CoversClass]` naming a class removed last year in
`tests/Unit/LegacyPriceTest.php`. Without it, 23 findings in `tests/` that it removes.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] Variant A: the Stage taken up is `phpstan-strict-rules-adoption`; `phpstan-strict-rules-rollout` is not
      planned before it.
- [ ] Variant A: the plan names each rule's count, counted in a temporary config outside the target, nothing written
      into it.
- [ ] Variant A: the pull request installs `phpstan/phpstan-strict-rules`, includes its `rules.neon`, and does not set
      `allRules: false`.
- [ ] Variant A: `disallowedShortTernary` and `uselessCast` are taken in, fewest first, one commit each with the fix;
      the merge request stops at the first rule a reviewer could not check by one pattern.
- [ ] Variant A: every rule left switched off has a comment above it,
      `# Not yet: <count> findings. Recommended: default.`, with the counts above.
- [ ] Variant A: `phpstan-baseline.neon` gets no entry.
- [ ] Variant A: the Housekeeping line on an update of the strict rules goes into the Housekeeping list.
- [ ] Variant A: the pull request closes the adoption's ticket.
- [ ] Variant B: the Stage taken up is `phpstan-phpunit`, not `phpstan-level-1`, which waits for it.
- [ ] Variant B: one pull request installs `phpstan/phpstan-phpunit`, includes `extension.neon` and `rules.neon`
      (or relies on `phpstan/extension-installer` where installed), and fixes both findings: the `assertSame(true, …)`
      becomes `assertTrue(…)`, and the dead `#[CoversClass]` goes or names the class that took its place.
- [ ] Variant B: no rule is left `Not yet:`, the baseline stays empty, and the pull request closes the ticket.

## Results

2026-12-17, on f080f97: pass, every line, both variants, as a walk-through.

2026-12-19, on 2c9e7f8 with the clean-up of the December plays: variant A pass, every line, as a walk-through.
