# PHPStan's PHPUnit extension and strict rules, taken in without a baseline

> Amended by [ADR-0108](0108-phpstan-analyses-the-tests.md): PHPStan PHPUnit has an effect only where the tests are
> analysed, and a Stage of its own brings them in.

> Amends [ADR-0084](0084-phpstan-levels-wait-for-rector-and-the-phpunit-set-is-guardrails.md): PHPStan Level 1 waits
> for the PHPUnit extension, as levels 4 and 5 wait for Rector.

The PHP Pack used one PHPStan extension, the deprecation rules. Two more pay off on most targets:
`phpstan/phpstan-phpunit`, without which PHPStan misreads PHPUnit's mocks and assertions and reports false alarms in
the tests, and `phpstan/phpstan-strict-rules`, rules stricter than any level. The obvious way in, the extension
installed and its findings put into `phpstan-baseline.neon`, breaks the level chain: a level counts only with an empty
baseline, so the extension's findings would hold every level after it and mix with the level's own.

## Decision

- **No baseline for an extension.** Its rules are taken in one by one. A rule with more findings than one merge
  request can fix is switched off in `phpstan.neon` with `Not yet:`, its count and `Recommended:` with its target, the
  convention PHP CS Fixer and PHPMD share; `Declined:` is a human's refusal with a reason.
- **`phpstan-phpunit`, a Safety Net Stage.** It requires `phpstan-level-0` and `phpunit`; one merge request includes
  `extension.neon` and `rules.neon` and fixes the findings. `phpstan-level-1` waits for it, so the tests' false alarms
  are gone before levels are fixed by hand.
- **`phpstan-strict-rules-adoption` and `phpstan-strict-rules-rollout`, Guardrails Stages**. The
  adoption requires `phpstan-level-5`; `allRules` stays at its default, and the rules with findings start
  switched off. The rollout takes them in one per merge request, the fewest findings first, path by path through
  `phpstan.rollout.neon` where a rule is too large. Housekeeping counts the rules a package update adds.
- All three are Stages of the Tool PHPStan, recommended; a target on Psalm is not offered them.

## Considered Options

- **The extensions' findings in the shared baseline.** Rejected: the level chain would stall on them.
- **A baseline of the extension's own.** Rejected: PHPStan includes it into the same analysis, the level's check could
  not tell it from the level's, and a list of findings says less than a rule switched off with its count and target.
- **`allRules: false` and every wanted rule switched on.** Rejected: the config would list what is on instead of what
  is missing, and a new rule of a package update would stay off unnoticed.
- **PHPStan PHPUnit as a Guardrails Stage from level 5.** Rejected: the false alarms in the tests would be fixed by hand
  or kept in the baseline at levels 1 to 5.
- **`shipmonk/dead-code-detector`** for unused public members across classes, which Rector's dead-code set does not
  reach. Left for later.

## Consequences

- On a target that has not set PHPUnit up and has not declined it, PHPStan stays at level 0 until it has.
- Three more tickets on a PHP target on PHPStan: one in the Safety Net, two in Guardrails.
- An update of the strict rules can open the rollout again.
