# Reference: scanning a tooling Track

The scan of Safety Net or Guardrails: judge the Track's Stages against the target, let the parser order
them, and turn every Stage that is neither fulfilled nor closed by a rejection into a **proposal** for a
ticket, up to two levels of blockers deep: what lies **beyond the horizon** waits for a later scan. It runs when a Stage of the Track is not known yet (`worklist.md`, *A Track's trace*), when the
call asked for it, or as the Housekeeping entry that re-checks the tooling Tracks. The scan reads; its
proposals reach the tracker through the filing step.

## 1. Scope

From the parser's seedless call (`tooling-parser.md`, with `--own-pack` where the target has a Tooling Pack, and `--tracker-file` where its tracker file is not at the default path):
the Track's `nodes`, the Packs, and the first Stage
of every Tool, recognized ones included — they say which Tool fills a Role. A restriction in the call
narrows what step 4 proposes; of the Stages outside it, only those a covered Stage requires are judged.

**Tools on request.** A Stage `nodes` marks `on_request` is in scope only when a human asked for its Tool:

- **The call names the Tool or one of its Stages** ("set up Semgrep") → the scan covers that Tool alone, as
  a restriction, and its Stages go into the seed's `requested`.
- **The call asks for a scan including the on-request Tools** → all of them are in scope and `requested`.
- **A ticket of one exists** → its Stages are `requested` (`tooling-parser.md`, *The seed from the trace*).
- **Its Opener was found, and nothing used it up** (`tooling-model.md`, *An Opener*) → its first Stage is
  judged and, not fulfilled, proposed as a question in step 4. It does not go into `requested`.

Otherwise its Stages are not judged, except the first Stage of each such Tool, which is judged like a
recognized Tool's to say whether it fills a Role.

## 2. Judging

- **Rejected** — the recorded rejections (`rejection.md`, *Finding rejections*), of Roles, Tools and
  Stages, with their blockers.
- **The Packs.** Each Pack's *Applies when*, judged once per run against the target; the Packs it holds
  for go into the seed's `packs`. The generic Pack always applies.
- **The runtime.** For each runtime a Tool of an applying Pack names in `min_runtime`, the lowest version
  the target's manifest allows, as the seed's `runtime` (`tooling-parser.md`): the floor, not the version CI or the
  local run uses. Where it is unclear, none is
  handed in and nothing is blocked.
- **Every other Stage in scope** whose Pack applies — judged, below. A Stage whose own *Applies when* does
  not hold goes into `not_applicable`. A scan that is due because a Stage is not known searches each Stage's `search` words, as the
  trace does without stopping, and judges only the Stages not known; a known one goes into the seed as the seed from the trace takes it (`tooling-parser.md`). A scan the call
  asks for, and the Housekeeping re-check, judge them all.

Where this run's worklist judged the Packs, the runtime and the Stages' own *Applies when* (`worklist.md`,
*5. Judge what applies*), take them from there instead of judging again.
- **The other tooling Track's Stages.** In a Safety Net scan they stay undecided. In a Guardrails scan the
  Safety Net decides what blocks a Guardrails Stage: one with an open ticket stays undecided, every other
  is judged unless this run already judged it or, in a scan that is due, it is known.

Judging may run in a subagent handed this section and the Packs; it returns the seed and, per Stage
judged fulfilled under another name than its Tool, the evidence in one line.

### Judging a Stage

Read the Purpose of the Tool's Role (`roles.json`, or the target Pack's own `roles.json` for a Role it added) and the Stage's Fulfilment check in its Tool's `details`
file, then the target. **Judge by Purpose:** a Stage is fulfilled when a real, working tool serves the
Purpose in the target, under any name.

- **The evidence the Fulfilment check names is there** — the dependency, the config file, the CI
  invocation → fulfilled.
- **It is absent, and another tool serves the Purpose** → fulfilled. A CI job running
  `semgrep` through a marketplace action fulfils `semgrep` as well as one in a shell step. Where the
  Pack knows the other tool as a recognized Tool, its own Stage is the one fulfilled, never the
  recommended Tool's: a target running Psalm fulfils the Stage `psalm`, one running Laravel Pint the Stage
  `pint` (Easy Coding Standard: `ecs`, PHP_CodeSniffer: `phpcs`), and no PHPStan Stage and not `php-cs-fixer-adoption` is judged fulfilled for
  it. The Role is then filled by the recognized Tool, and the recommended one is not proposed.
- **Two tools compete for the Purpose, or it is unclear whether one serves it** → undecided, and the
  proposal carries the question to filing (`filing-a-ticket.md`): answered there, or posted on its ticket.
- **Nothing serves it** → undecided. A human who says the Purpose is met without a tool declines the
  Stage at filing; that is a rejection, never a fulfilment.

Step 2 is done when every Stage in scope is in one of the seed's lists or deliberately in neither.

## 3. Order

Write the seed and run the parser with it. Take the Track's `backlog`, `workable` and `withheld`, plus
`runtime_blocked`, `closed_by_rejection`, `roles`, `tools` and `tree.stages`.

## 4. Proposals

Go through the backlog in its order, then the Stages proposed through an Opener. Each Stage becomes one
proposal — its Name, its Purpose in one line, and what blocks it — unless one of these applies first:

| The Stage | Instead |
| --- | --- |
| already has an open ticket | no proposal; the ticket stands |
| is in the Track's `beyond_horizon`, and the call names neither it nor a Stage behind it | no proposal; named in the report's *Later* line |
| is in `runtime_blocked` and not rejected | the proposal is to record a rejection with that runtime version as its blocker (`rejection.md`, *Below the runtime floor*) |
| is in `withheld` as closed by a rejection | out of reach: no ticket could unblock it. Named in one line with what it hangs on, no proposal |
| is proposed through an Opener | the proposal carries the open question "Set up <Tool>?" — or the fuller one its Tool file's *Opener* names —, the default the suite recommends being to set it up, and the Opener: its line and a link to the comment that wrote it, a `Plan` or an open question |

**A Stage that went missing.** In the Housekeeping re-check, a known Stage that the scan now judges not fulfilled —
its ticket closed, its evidence gone — is not taken as done: it goes into the seed undecided and becomes a proposal,
its Name as the title and a text that says what is missing now.

**A Tool in place with no ticket.** Where the scan judged Stages of a Tool fulfilled that have no ticket in any
state and no rejection, nothing on the tracker says they were dealt with, and the Track's scan would be due again on
every run. They get one **in-place ticket** per Tool, filed and closed at once as done, so they become known
(`worklist.md`, *A Track's trace*). Its title names the Tool and that it is in place ("Rector type coverage: in
place", "PHPStan Levels 0 to 5: in place"); its text gives the evidence in one line and names each Stage by its
Name and `search` words. Where a recognized Tool fills the Role, the ticket also names the Stages of the
recommended Tool it took the place of ("PHP CS Fixer: in place as Laravel Pint").

**What blocks a proposal** is read from `tree.stages`: every `requires` Stage that is not fulfilled; every
required Role that is not filled, where the Tool recommended for it stands for it; and every `waits_for`
Stage or Role that is undecided, a Role again stood for by its recommended Tool. Where a `requires` item is a group of alternatives, its members block together,
and the ticket says that one of them is enough.

**A PHPStan baseline with entries.** A level the target has set up whose baseline still holds findings is
not fulfilled, since the Fulfilment check asks for an empty baseline, and the next level requires it. Its
proposal is titled "PHPStan Level N: shrink the baseline" instead of "Raise to PHPStan Level N"; the check of
a baseline ticket is whether the baseline still has entries.

**A coverage floor under 100 %.** The Stage that raises coverage to 100 % (PHP: `test-coverage-complete`) is not fulfilled
while a class is under it. Its proposal is titled "Test Coverage: Complete — cover the remaining classes", a coverage ticket.

**A PHPMD with a baseline.** The Stage `phpmd-adoption` is not fulfilled while a baseline file exists, however PHPMD
got there. Its proposal is titled "PHPMD: replace the baseline"; the merge request is one, not a series
(`packs/php/phpmd.md`, *MR scope*).

**A rollout Stage** (PHPMD, PHP CS Fixer, PHPStan Strict Rules, ESLint) is not fulfilled while its config marks a rule `Not yet:` or a
rollout file or ruleset exists; the check of its ticket is whether either is left. Its proposal is titled by its Name,
"<Tool>: take in the remaining rules", also when proposed before the adoption.

**Which Tool fills a Role.** The report says, per Role the Track's Stages need, which Tool fills it, and
which Tool is not proposed because another took its place (`tools` marks it `out`).

**A scan the call asked for** also re-judged Stages that have an open ticket: one found fulfilled is laid
out at filing for closing with a note, as selection does at pick-up (`selection.md`).

## 5. Hand on

- **Proposals** → the filing step, in backlog order, the in-place tickets first.
- **In-place tickets alone** → the filing step for them; then back to Track choice with the Track marked as
  tried, since nothing was filed to work.
- **None** → say what the scan found — every Stage fulfilled or rejected, or which are out of reach and
  why — and return to Track choice with the Track marked as tried.

Either way the report ends with one line naming the Track's on-request Tools that are neither asked for
nor in place nor proposed through an Opener, and how to ask for one: "Available on request: Semgrep (OWASP Top 10), Psalm Taint Analysis,
Secret Detection — name one in the call to set it up." Nothing is filed for them.

A line before it names the Stages beyond the horizon, chains summed up, each with the Stage it is `behind`: "Later,
once the Stages before them are done: PHPStan Level 8 to 10 (behind Level 7) — name one in the call to file it now."
A call that names one files it, with each Stage between it and the horizon that has no ticket.

The scan is done when every Stage in scope is fulfilled, rejected, proposed, has an open ticket, or is named as out of reach or beyond the horizon.
