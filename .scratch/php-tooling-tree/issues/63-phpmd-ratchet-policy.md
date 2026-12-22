# Document PHPMD ruleset / baseline / ratchet policy

Type: task
Status: done
Source: GitHub issue #173, https://github.com/Art4/continuous-refactoring/issues/173 (opened 2026-10-19, closed 2026-10-19)

Pulled in from GitHub after the fact; the issue text and its comments stand below as they were.

## Issue

### Summary

Capture how we configure and run PHPMD so continuous-refactoring runs treat the ruleset as the ratchet, the baseline as a small allowlist, and codesize debt as something to fix then tighten—not dump into the baseline.

### Context

PHPMD gives us three levers:

| Lever | Role |
|---|---|
| **Ruleset** (`phpmd.xml`) | Rules, path excludes, rule properties (exceptions, thresholds). **Codesize ratchet lives here.** |
| **Baseline** (`phpmd.baseline.xml`) | **Allowlist** of intentional exceptions—not a debt dump. |
| **Invocation** | Analyze `src/` with the ruleset and baseline file (e.g. Composer/`make` script). |

No separate committed “debt report” file. Peaks are visible from (a) threshold comments in the ruleset (`recommended` vs current peak) and (b) a local run with tighter thresholds and an empty baseline.

### Ruleset policy

**Rule sets:** `cleancode`, `codesize`, `naming`, `unusedcode` (skip controversials / coupling unless explicitly adopted).

**Stack noise belongs in the ruleset (not the baseline):**

- Path excludes aligned with static analysis (plus generated/migration paths where appropriate).
- `MissingImport` with `ignore-global=true` when global FQCNs (`\Override`, `\DateTime*`, etc.) are idiomatic.
- `StaticAccess` exceptions for language/stack statics (DateTime factories, Doctrine `Criteria`, result/DTO factories, known value helpers). New service-locator statics should still fail.
- Naming exceptions for framework-required short names (e.g. migration `up`/`down`).
- `ExcessiveParameterList` exception for `__construct` when DI / readonly DTOs are the norm.
- Per codesize rule, set `maximum` to today’s repo peak and document the target:

```xml
<!-- recommended: <PHPMD default>. Current peak: <value> (<location>). -->
<property name="maximum" value="<current peak>"/>
```

`recommended` = tighten toward this. `maximum` = what CI still allows today.

### What may go in the baseline

**Only intentional exceptions** that are a poor fit for thresholds or rule properties, for example:

- `UnusedFormalParameter` required by framework/entity callback signatures.
- `ErrorControlOperator` where `@` is deliberate (e.g. best-effort file/YAML reads).

**Must not go in the baseline:**

- Codesize debt (cyclomatic complexity, NPath, class complexity, method length, etc.) → absorb via ruleset thresholds, then ratchet down after fixes.
- Anything expressible as a rule property or `exclude-pattern` → ruleset.

**Baseline operations:**

- Day-to-day: `--update-baseline` (shrink after fixes).
- Avoid routine `--generate-baseline` (it recreates a dump).
- Optional short XML comment stating allowlist-only policy (do not put `--` inside XML comments).

The baseline format stores only `(rule, file[, method])`—no metrics. Numbers live in ruleset comments or a measurement run.

### How to tighten the ratchet (procedure)

1. **Measure locally** with recommended defaults and an empty baseline; rank peaks and second place per rule.
2. **Pick the hotspot** that sets the current `maximum` (confirm method vs class—NPath often sits on one method).
3. **Refactor without behavior change** — pin with existing tests first; split methods and/or extract a collaborator so NPath / weighted method count drop. (Class complexity is the sum of method complexities; lowering it often requires moving logic to another type.)
4. **Measure again** — the old peak must no longer be # 1 and must sit at or below the previous second place (or the intended new ceiling).
5. **Lower `maximum`** to that new ceiling; refresh `recommended` / “Current peak” comments.
6. **Verify locally** (PHPMD + full project QA). Do not treat remote CI as the primary proof while iterating.
7. Touch the baseline only to drop allowlist entries (`--update-baseline`).

**Hard rule:** never weaken a check to go green (do not raise thresholds to hide debt). Tightening = lower `maximum` after the code meets it. Human approval is required for new baseline allowlist entries.

### Acceptance criteria

- [ ] Policy documented for agents (skill reference or equivalent): ruleset vs baseline vs ratchet steps above.
- [ ] Ruleset comments use `recommended` + `Current peak` for each ratcheted codesize rule.
- [ ] Baseline header/policy states allowlist-only; no codesize debt entries by convention.
- [ ] Procedure forbids casual `--generate-baseline`; prefers `--update-baseline` after fixes.

### Out of scope

- Committing generated hotspot reports or custom metric scripts (use PHPMD-native means only).
- Changing product behavior under a “refactor” label.

### One-liner for the skill

> PHPMD: ruleset = style + ratchet thresholds with recommended/current-peak comments; baseline = allowlist of valid non-codesize exceptions; reduce debt by refactoring the peak driver, then lower the threshold to the previous second place; measure and QA locally; shrink the baseline—never regenerate it as a dump.

## Resolution

Fixed by PR #174 (merge b93ae22, 2026-10-19), recorded in ADR-0081. The issue was taken as an experience
report, not a spec; the grilled policy differs from it:

- The metric limits are the ratchet. At adoption every metric rule the code breaks gets its limit set to
  today's peak, with a `recommended` / `Current peak` comment. Limits only fall.
- No baseline: it stores only rule, file and method, and `--update-baseline` drops comments, so it can hold
  neither a value nor a reason. Deliberate exceptions are suppressed at the code with a reason; metric rules
  are never suppressed. An existing baseline gets one "PHPMD: replace the baseline" merge request.
- Lowering rides with structural work (a *Ratchet* slice in the implement point); Housekeeping lowers limits
  the code already came under and handles rules a PHPMD update adds.
- The candidate search runs PHPMD at default limits.
- Rule sets `cleancode`, `codesize`, `design`, `naming`, `unusedcode`; a target may omit one with a comment.
  Fulfilment also requires no baseline file and a CI job once `ci-runner` is fulfilled.
- Follow-up commits in the same PR: rules with too many findings wait instead of being given up; uses the tool
  cannot see are checked before a fix deletes code; the measurement may run in a subagent.
