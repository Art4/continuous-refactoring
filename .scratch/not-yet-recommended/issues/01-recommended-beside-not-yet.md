# 01 — Every `Not yet:` line names its target with `Recommended:`

Type: task
Status: ready-for-agent
Blocked by: —

A `Not yet:` line says that a rule is not taken in yet and how much it reports. It does not say how the line should
read when the rule is taken in. With PHP CS Fixer that is not enough when the target wants a configuration of its own:
a rule switched off for now may be meant to come back on, with an option, or simply with the preset's setting. PHPMD's
metric comment already shows the target next to today's state (`<!-- recommended: 10. Current peak: 14 (…). -->`).
Settled in a grilling round with the maintainer, 2026-12-16 (notes in the hub, `phpstan-extensions-fakten.md`).

## Decisions

- **Every `Not yet:` line names its target**, after its count: `Recommended:` followed by
  - a value (`true`, `false`, an option such as `['syntax' => 'short']`) when the line should end up as that, or
  - `default` when the preset's or the tool's default is already right; then taking the rule in deletes the line.
- **Form**, with the count and a running rollout first:
  - PHP CS Fixer: `'array_syntax' => false, // Not yet: 212 files, rolled out via .php-cs-fixer.rollout.php. Recommended: default.`
  - PHPMD: `<!-- Not yet: 212 findings. Recommended: default. -->`
  - The PHPStan extensions (`../../phpstan-extensions/issues/01-phpstan-strict-rules-and-phpunit.md`) use the same
    form as a NEON comment.
- **Taking a rule in** ends with the line as `Recommended:` names it: deleted for `default`, otherwise the value set
  and the comment gone.
- **One convention for the whole PHP Pack**: wherever the suite writes `Not yet:`, it writes `Recommended:` too.
- **Existing targets**: a `Not yet:` line without `Recommended:` does not make a Stage unfulfilled. The next run that
  touches the config anyway adds the target to the lines it leaves.
- `Declined:` lines and PHPMD's metric comment stay as they are.

## Where

- `packs/php/php-cs-fixer.md`: *Rules switched off* (markers and example), the adoption's commit list, Housekeeping
  (new preset version), *Taking in a rule*.
- `packs/php/phpmd.md`: the `Not yet:` excludes, the adoption's steps, *Taking in a rule*.
- `planning-a-baseline-ticket.md` and docs that quote a `Not yet:` line (grep `Not yet:` across `skills/` and `docs/`).
- Scenarios whose expected lines quote a `Not yet:` line get the new form.
- Changelog fragment.

## Done when

- Both Pack files describe and show `Recommended:` on every `Not yet:` line, and what taking the rule in does with it.
- No doc quotes a `Not yet:` line without it.
