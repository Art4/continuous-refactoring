# 01 — PHPStan strict rules and PHPStan PHPUnit as Stages of the Tool `phpstan`

Type: task
Status: ready-for-agent
Blocked by: `../../not-yet-recommended/issues/01-recommended-beside-not-yet.md`

`phpstan/phpstan-strict-rules` adds stricter rules than any level; `phpstan/phpstan-phpunit` lets PHPStan understand
PHPUnit's mocks and assertions and adds rules for tests. Source: notes from a training with Sebastian Bergmann and the
package facts, in the hub (`phpstan-extensions-fakten.md`). Settled in two grilling rounds with the maintainer,
2026-12-16.

## Decisions

**No baseline.** A non-empty `phpstan-baseline.neon` leaves its level unfulfilled and blocks the next one
(`packs/php/phpstan.md`). An extension's findings therefore never go into it: rules are taken in one by one, and what
is not taken in yet stays switched off in the config with `Not yet:` and `Recommended:` (the convention of the
blocking ticket).

**Three Stages of the Tool `phpstan`**, beside `phpstan-deprecation-rules`, described in `phpstan.md`. They require a
PHPStan Stage, so a target on Psalm is never offered them.

### `phpstan-phpunit`

- **Safety Net**, recommended. Requires `phpstan-level-0` and `phpunit`. `phpstan-level-1` gets `waits_for`
  `phpstan-phpunit`: the extension removes false alarms in tests before the levels are worked by hand, the same
  pattern as level 4 waiting for `rector-dead-code`.
- **One merge request**: the package, `extension.neon` and `rules.neon` included, the findings fixed. A rule of
  `rules.neon` with too many findings for that merge request is switched off with `Not yet:`.
- Does not wait for the strict PHPUnit Stages; in the list after `phpunit-random-order`.
- **Fulfilment:** the extension is included (by `includes` or by `phpstan/extension-installer`) and no rule has a
  `Not yet:` line.

### `phpstan-strict-rules-adoption`

- **Guardrails**, recommended. Requires `phpstan-level-5`: below it the types are too unsure, and many findings would
  be follow-on errors.
- `allRules` stays at its default (on). The adoption measures every rule, keeps on those without findings and sets
  the others to `false` with `Not yet: <n> findings. Recommended: default.` In the end the config holds only
  deliberate deviations and reads as the target state, like PHP CS Fixer's config against its preset.
- A human may decline a rule for good with `Declined: <reason>`, as with PHP CS Fixer.
- **Fulfilment:** the package is included and every rule with findings has a `Not yet:` or a `Declined:` line.

### `phpstan-strict-rules-rollout`

- **Guardrails**, recommended. Requires `phpstan-strict-rules-adoption`.
- Each run takes in the rule with the fewest findings, fixes them and ends the line as `Recommended:` says.
- **Fulfilment:** no `Not yet:` line is left; `Declined:` lines stay.
- **Housekeeping:** a package update that brings new rules is measured in the update's merge request; each new rule
  with findings gets a `Not yet:` line, and the rollout is open again.

## Out of scope

`shipmonk/dead-code-detector` (dead members across classes, which `rector-dead-code` does not reach) gets no Stage for
now; it is noted as an idea in the hub.

## Where

- `pack.json`: the three Stages; `waits_for` of `phpstan-level-1`. Then `python3 scripts/tooling_docs.py`.
- `packs/php/phpstan.md`: the three Stages, *Why this order* (level 1 waits), the `Not yet:` form in NEON.
- An ADR, banners where it touches others, `python3 scripts/adr_index.py`.
- Docs in sync (README, tracks, FAQ, known limitations as they apply), tests (node counts, the wait), a scenario,
  changelog fragment.
