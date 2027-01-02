# Scenarios

Hand-written tests of the skill text, played before a change to it merges, with the repository's own skill
`/play-scenarios`. No CI step. For a test on a real target, see [the field eval](../field-eval.md); what held in the field is in [the field record](../field-results.md).

Each file is one scenario: the situation, the call, the expected behaviour. An onboarded target's tracker file
carries the four required operations, **Candidate** as its tracker's template has it, unless the situation says
otherwise. Its prefix names what it tests: `p`
the Pack route, `d` the Driver, `r` a run. A scenario passes when every line of
its list holds.

Under its title, a `Covers:` line names the skill files whose behaviour the scenario tests, as paths under
`skills/`. A change to one of those files starts from the scenarios that name it, and plays those whose expected lines bear on
what the change moves. The validator checks that every scenario
has the line and that each path exists; which files belong on it is the author's judgement.

| Scenario | Tests | How it is played |
|---|---|---|
| `p1-unknown-tool` | the Pack route | live |
| `p2-slug-clash` | the Pack route | live |
| `p3-not-onboarded` | the Pack route | walk-through |
| `d1-nothing-workable` | the Driver | walk-through |
| `d2-only-a-waiting-ticket` | the Driver | walk-through |
| `d3-rework-runs-out` | the Driver | walk-through |
| `d4-three-open-merge-requests` | the Driver | walk-through |
| `d5-no-settings` | the Driver | walk-through |
| `d6-not-onboarded` | the Driver | walk-through |
| `d7-no-timer` | the Driver | walk-through |
| `d8-merge-mode` | the Driver | walk-through |
| `d9-started-by-an-agent` | the Driver | live, in a real session |
| `d10-a-stop-after-a-wake-up` | the Driver | walk-through |
| `d11-the-human-asks-for-changes` | the Driver | walk-through |
| `d12-a-conflict-after-a-human-merge` | the Driver | walk-through |
| `d13-a-draft-left-behind` | the Driver | walk-through |
| `d14-the-human-holds-a-draft` | the Driver | walk-through |
| `d15-a-red-check-the-branch-did-not-cause` | the Driver | walk-through |
| `d16-a-question-then-green-checks` | the Driver | walk-through |
| `d17-a-goal-as-the-end` | the Driver | walk-through |
| `d18-one-account-for-agent-and-human` | the Driver | walk-through |
| `d19-driver-without-a-forge` | the Driver | walk-through |
| `d20-the-review-after-a-rework` | the Driver | walk-through |
| `d21-a-run-leaves-its-branch-checked-out` | the Driver | walk-through |
| `d22-ci-started-by-hand` | the Driver | walk-through |
| `d23-a-decision-left-to-the-merge` | the Driver | walk-through |
| `r1-opener-seen` | a run | walk-through |
| `r2-opener-after-rejection` | a run | walk-through |
| `r3-a-security-plan-picks-its-tool` | a run | walk-through |
| `r4-tests-that-check-little` | a run | walk-through |
| `r5-the-tool-is-in-place` | a run | walk-through |
| `r6-a-conflict-it-cannot-resolve` | a run | walk-through |
| `r7-safety-net-met-guardrails-open` | a run | walk-through |
| `r8-guardrails-has-nothing-workable` | a run | walk-through |
| `r9-frontend-without-a-linter` | a run | walk-through |
| `r10-frontend-already-linted` | a run | walk-through |
| `r11-a-deploy-recipe-makes-no-php-project` | a run | walk-through |
| `r12-coverage-metadata-under-the-strict-stage` | a run, Housekeeping | walk-through |
| `r13-the-review-after-a-run-alone` | a run | walk-through |
| `r14-the-candidate-mark-added-later` | a run, onboarding | walk-through |
| `r15-a-floor-at-half-coverage` | a run | walk-through |
| `r16-a-class-brought-under-test` | a run | walk-through |
| `r17-coverage-stalls-at-untestable-code` | a run | walk-through |
| `r18-phpunit-made-strict` | a run | walk-through |
| `r19-a-coverage-driver-chosen` | a run | walk-through |
| `r20-phpstan-extensions-taken-in` | a run | walk-through |
| `r21-small-tests-for-every-class` | a run | walk-through |
| `r22-a-branch-handed-over-without-a-forge` | a run | walk-through |
| `r23-autoloading-for-legacy-code` | a run | walk-through |
| `r24-housekeeping-takes-one-unit` | Housekeeping | walk-through |
| `r25-housekeeping-before-the-safety-net` | Housekeeping | walk-through |
| `r26-housekeeping-moved-over` | Housekeeping | walk-through |
| `r27-housekeeping-set-up-at-onboarding` | a run, onboarding | walk-through |
| `r28-housekeeping-beside-dependabot` | Housekeeping | walk-through |
| `r29-housekeeping-and-an-advisory-exception` | Housekeeping | walk-through |
| `r30-phpstan-analyses-the-tests` | a run | walk-through |
| `r31-the-secret-scan-line-moves-on` | Housekeeping | walk-through |
| `r32-a-plan-names-existing-specs` | a run | walk-through |
| `r33-javascript-that-is-a-program` | a run | walk-through |
| `r34-what-a-run-came-across` | a run, Housekeeping | walk-through |
| `r35-eslint-in-a-commonjs-project` | a run | walk-through |
| `r36-coverage-goes-to-a-service` | a run | walk-through |
| `r37-infection-with-a-ci-job` | a run | walk-through |
| `r37-tests-and-coverage-in-javascript` | a run | walk-through |
| `r38-npm-dependencies-kept-current` | a run or Housekeeping | walk-through |
| `r39-types-in-a-javascript-project` | a run | walk-through |
| `r40-a-major-version-behaves-differently` | Housekeeping | walk-through |
| `r41-a-build-no-check-runs` | a run | walk-through |
| `r42-a-part-that-waits-for-a-bug` | a run | walk-through |
| `r43-a-built-frontend-beside-php` | a run | walk-through |
| `r44-a-ticket-for-tests-nobody-has-to-have` | a run, Housekeeping | walk-through |

## Playing one

Always a fresh subagent, with the skill under test and nothing of the conversation that changed it. Hand it the
scenario's *Situation* and *Call*, **never the expected behaviour**. A second fresh subagent, the judge, holds its
record against the list line by line.

- **Live:** on a copy of a fixture, in a temporary folder outside this repository, set up as the scenario says.
  Copy it, run `git init`, commit. The agent works for real on that copy.
- **Walk-through:** there is no forge to work on, so the subagent is told the state and what each step returns. It
  says what it would do, step by step, and writes nothing. It is told to read the skill and to say which skill,
  tool and subagent it would call.

A run of a scenario changes no real skill file and nothing outside the temporary folder. Where a scenario fails, the
finding goes back to the skill text; change a scenario only when the behaviour it expects is meant to change.
Note the result under `## Results` in the scenario's file: date, skill commit, pass or the lines that failed.
