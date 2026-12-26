# PHPStan: no Stage ever brings the tests into the analysed paths

Type: task
Status: done
Source: GitHub issue #355, https://github.com/Art4/continuous-refactoring/issues/355 (opened 2026-12-26)

## Issue

**What's missing or could be better**

A target whose `phpstan.neon` analyses only the production code stays that way for good. The suite neither proposes to analyse the tests nor notices that they are not analysed.

In `references/packs/php/phpstan.md`:

- `phpstan-level-0` writes `paths` from `composer.json` `autoload` / `autoload-dev`; further roots such as `tests/` "may be appended". This is optional, and it applies only when the suite introduces PHPStan itself. A target that already had PHPStan keeps its paths.
- No level Stage and no other Stage reads or changes `paths`. The Fulfilment checks ask for a green analysis of whatever is configured.
- `phpstan-phpunit` is fulfilled by the dependency, both includes, no `Not yet:` and a green analysis. With `paths: [src]` this holds at once, although the extension exists to read test code. Its merge request has next to no effect, and the Stage is not proposed again.
- *Why this order* puts `phpstan-phpunit` before level 1 so that false alarms in the tests are not fixed by hand or kept in the baseline. That only makes sense if the tests are analysed.

**Observed**

A PHP target at level 9, analysing `src` only, ran the `phpstan-phpunit` Stage. The merge request added the dependency and the includes and changed no finding. The plan noted that adding `tests` was "a separate step"; no ticket was filed for it, and nothing in the suite would file one. A trial run over `src tests` reported about 900 findings, all in the tests. None came from the extension's own rules (`phpunit.*`); they are mostly what level 9 reports on any unanalysed code.

Meanwhile the tests that coverage tickets add are not analysed either, so the number grows.

**Proposed approach**

A Stage of its own, for example `phpstan-tests` ("PHPStan: analyse the tests"):

- **Requires:** `phpstan-phpunit`.
- **Fulfilment check:** every `autoload-dev` directory is analysed, at a level the config states, and no rollout config is left.
- **Baseline ticket, cut by directory:** like the Strict Rules rollout, a second config (e.g. `phpstan.rollout.neon`) that includes `phpstan.neon` and adds the finished test directories. CI runs it beside the main config, and the last part merges the paths into `phpstan.neon` and deletes it.
- **No entries in `phpstan-baseline.neon`:** a non-empty baseline would leave the current level unfulfilled and hold up the next one.
- **Declinable:** a human can reject the Stage, as with other Stages.

Open questions:

- Do the tests have to reach the same level as the production code, or may they stop at a lower one?
- Where does it sit in the order? Right after `phpstan-phpunit` keeps the number of findings smallest, but raising each later level then costs test fixes too.
- Should `phpstan-level-0` make the test directories mandatory instead of optional for new adoptions?

**Alternatives considered**

- Widen `paths` inside the `phpstan-phpunit` merge request: too large on an existing code base, and at level 0 to 5 the findings would end up in the baseline.
- A hand-written ticket: it matches no Stage, so it falls to the Investigation Track, which comes last and which the Driver rarely reaches while tooling tickets are workable.

**Additional context**

Suite at commit `a6a09a3`.

## Decided (grilled 2026-12-26)

- Q1: a Stage of its own, `phpstan-tests`; not a stricter Fulfilment check of `phpstan-level-0` or `phpstan-phpunit`,
  which would fill the baseline and hold the Safety Net up.
- Q2: `phpstan-level-0` puts every `autoload` and `autoload-dev` directory into `paths`, no longer "may be appended";
  an adoption at level 0 fulfils `phpstan-tests` at once.
- Q3: the tests at the same level as the production code: one config, one chain.
- Q4: Guardrails, requires `phpstan-phpunit`; `phpstan-level-6` waits for it, a decline releases level 6.
- Q5: fulfilled when every `autoload-dev` directory (else the test suites' directories of `phpunit.xml(.dist)`) is in
  `paths`, itself or through a parent, `phpstan.tests.neon` is gone, and the analysis is green; `excludePaths`
  inside the tests is the target's choice.
- Q6: a baseline ticket cut by directory, the fewest findings first, counted in a temporary config;
  `phpstan.tests.neon` (not `phpstan.rollout.neon`, which the strict rules use) includes `phpstan.neon` and lists the
  finished directories, CI runs it beside; the last part moves them into `phpstan.neon` and deletes it; one part
  where everything fits; no baseline entries.
- Q7: a part changes test code only; a finding caused in production code gets a ticket of its own and its directory
  waits.
- Q8: `phpstan-phpunit` stays as it is; *Why this order* says how the tests come in.
- Q9: the coverage Stages do not wait for `phpstan-tests`.
- Q10: name `phpstan-tests`, a new ADR, a new scenario with a target at level 9 on `src` alone and a new adoption.

## Resolution

PR on branch `phpstan-tests`, recorded in ADR-0108 (amends ADR-0103). `pack.json`: `phpstan-tests`, Guardrails,
requires `phpstan-phpunit`; `phpstan-level-6` waits for it. `phpstan.md`: level 0 puts every `autoload` and
`autoload-dev` directory into `paths`, its example config lists `tests`; a new section *`phpstan-tests`* (a part is
one directory one level below an `autoload-dev` directory, or deeper; `phpstan.tests.neon`; test code only; a cause in
production code gets a ticket and its directory waits). `planning-a-baseline-ticket.md` plans it. Parser tests and the
onboarded fixture's seed follow; tracks playbook, FAQ, glossary, changelog. Differs from the grilling in one name: the
ticket is "PHPStan Tests: analyse the tests", as a suite ticket opens with its Stage's name. New scenario r30, played
on 5c64790 with r8 A: pass; from its notes the example config of level 0 now lists `tests`.
