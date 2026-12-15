# 01 — Three more PHPStan Stages: strict rules, PHPUnit, dead code

Type: task
Status: needs-triage
Blocked by: —

Decided 2026-12-15: three Guardrails Stages in `packs/php/phpstan.md`, beside `phpstan-deprecation-rules`, from level
5 on, the same shape: the extension installed, its baseline entries regenerated, then shrunk by baseline tickets.

- `phpstan-strict-rules` (`phpstan/phpstan-strict-rules`).
- `phpstan-phpunit` (`phpstan/phpstan-phpunit`): understands PHPUnit's mocks and assertions; fits the strict PHPUnit
  Stage (`../../test-quality/issues/01-phpunit-strict-stage.md`).
- A dead-code Stage: the tool is open, `shipmonk/dead-code-detector` for one; check its health and how it treats
  code reached only by a framework before choosing. Relation to Rector's dead-code Stage and PHPStan level 4 to settle.

Open: order among the three and against the level chain; which apply to a library and which to an application.
Source: notes from a training with Sebastian Bergmann (PHPStan plugins: dead code, strict, PHPUnit), in the hub.
