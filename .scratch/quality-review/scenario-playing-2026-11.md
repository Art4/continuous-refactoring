# Playing every scenario once (ticket 05)

The first full playing with the runner `.claude/skills/play-scenarios/`, on the skills of `main` at c982762 and
later (no change to `skills/` since). Records, briefs and verdicts live in the session's scratchpad, not here.

## Plan

Played one block at a time, on the maintainer's go, so the cost stays visible. Variants of one scenario share one
player; plays of different scenarios never do. Judges take several records each.

| Block | Plays | State |
|---|---|---|
| 1 | judges for d1, d2, d3, d4, d5-a, d5-b, d6, d7, d8, d10 (records played 2026-11-07) | done |
| 2 | d11, d12: play and judge | done |
| 3 | d13, d14 | done; d13 replayed with the fixed brief |
| 4 | p3 (walk-through), p1 and p2 (live, on fixture copies) | done |
| 5 | r1, r2 | done |
| 6 | r3, cases A–C in one player | done |
| 7 | r4, r5, r6 | done; r6 replayed with both calls |
| 8 | r7 and r8, each scenario's variants in one player | done |
| — | d9 needs a real top-level session: for the maintainer | open |

## Cost

- A player: about 50k–115k tokens, most of it reading the skill texts (block 2: d11 85k, d12 81k).
- Block 3: d13 63k, d14 64k, judge about 50k.
- Replays: d13 83k, r6 89k, judge about 55k.
- In all, about 2.2M tokens for the blocks and replays, besides the aborted first attempt.
- Block 8: r7 (A and B) 102k, r8 (A and B) 118k, judge about 60k.
- Block 7: r4 107k, r5 111k, r6 72k, judge about 55k.
- Block 6: r3, three cases in one player, 119k (three players would have cost about 300k); judge 53k.
- Block 5: r1 115k, r2 118k, judge 58k.
- Block 4: p3 63k, p1 live 96k, p2 live 77k, judge (with the live folders) 69k.
- A judge: about 13k tokens per record of ~2,000 words (block 1: two judges of five records, 64k and 68k).
- The first attempt started all plays at once and hit the limit of 20 concurrent subagents; it was stopped on the
  maintainer's word. Ten records survived and were judged in block 1.

## Results

| Scenario | Result |
|---|---|
| d1, d2, d3, d4 | pass |
| d5, both calls | pass |
| d6, d7 | pass |
| d8 | pass; one line only loosely: the comment leaves the correction to the human, without naming a normal merge request as the way |
| d11, d12 | pass |
| d14 | pass |
| r2 | pass |
| r3, cases A–C | pass |
| r4 | pass |
| r7, r8, both variants each | pass |
| r5 | **fail, the scenario against the design**: "The run works the ticket and posts a `Plan` comment." The design judged escaping the output a change of behaviour and posted an open question instead, as r3 allows ("or, where it judges the fix a change of behaviour, in an open question"); the Opener line holds — none |
| r6 | **fail** on the replay, one line: "One comment on !40 … asks which order to keep" — the comment says what each side changes, but asks where the voucher step belongs, with three options. The second-call line, missed by the first play, now holds |
| r1 | **fail**: "The worklist finds the Opener through **Search**" — the player took the tracker's search to cover a ticket's title and text only, so **Search** missed the line in #14's `Plan` comment; it found the Opener through the merge request search instead, and the scan was due as expected |
| p1, p2 (live), p3 | pass; the judge checked the live folders' branches and commits too |
| d13 | pass on the replay. The first play failed from the brief: it showed round 2's run only by its outcome |
| d10 | **fail**: "It ends the timer explicitly before its closing message, with the call the environment has for that." The player made no call and relied on setting no new wake-up |

**Tally:** 29 plays, 25 pass, 4 fail — d10 (a gap in the Driver's text), r1 (possibly a gap: **Search** and
comments), r5 (the scenario against the design, see *r5 against r3*), r6 (the comment's question, see below).

The `## Results` lines go into the scenarios on the maintainer's go.

## Findings for later

**Confirmed gap (d10).** The Driver's *Stops* asks it to end the timer explicitly "with the call its environment
has for that", but names that call for no environment; *Between rounds* names `ScheduleWakeup` for setting it. Players
of d5-b, d7, d8 and d10 each stumbled on it independently; d10 failed. It makes a required step fall away, so it is
worth a fix: name the Claude Code call (`ScheduleWakeup` with `stop: true`), in a PR of its own, not in ticket 05.

**Unclear places several players named** (to weigh; none forced a wrong decision on its own):

- The Driver has no Status/Next closing lines of its own; players borrowed the run's (d1, d2, d7, d10).
- *Stops* has no row for ending without a timer (d7) or after the onboarding (d6), so their closing form is open.
- Notifications: which tool in Claude Code, whether one goes out when nothing waits, and whether step 5's and the
  stop's are one message or two (d1, d2, d4, d5-b, d8).
- "Ending a timer that was never set, or whose one wake-up has already fired" (d1, d2, d4, d5-a, d5-b, d7, d8, d10):
  the same gap as above, seen from the other side.
- Base updates "once more" before a stop, when step 1 of the same round just found nothing blocked (d1, d4, d5-b,
  d10).
- "The merge requests of this Driver" against "open merge requests of the suite's tickets" (d1, d4).
- "More than three" lets a fourth merge request open, so the ceiling is four (d4): as designed, but worth a word.
- The Log is "a line in the Log" every round, yet off by default (d5-a, d5-b).
- d8: a forge that deletes the head branch on merge removes it before the child is retargeted; nothing says to look
  for children before merging.
- d6: which call text the onboarding run gets from the Driver; step 2 hands over before step 3 reads `AGENTS.md`.
- d3: no third rework is only implied (glossary *Round*), not stated in step 4.

**From block 2** (d11, d12; none forced a wrong decision):

- The Driver's run prompt has no slot for the ticket a rework or base update names (d3, d11).
- A human's request for changes on a merge request the review marked ready: who sets it back to draft, and when
  (d11); `under the Driver` keeps it a draft, the base update keeps draft or ready as it was — which wins (d12).
- After a rework, whether the merge request's description is updated, and whether the review checks that the
  human's request was met (d11).
- A base update by rebase: which side is "the default branch's", how a tool's rerun replaces a commit mid-rebase,
  and what happens to commits that depend on it, such as a PHPStan baseline (d12).
- The suite's commits and the human's cannot be told apart by author when both use one account (d3, d12).
- Reconcile's "In review" line: a finding that needs a decision point or not (d11, and r7/r8 earlier).

**About the runner's brief (d13).** The Driver's plays were told "a subagent you would start, you describe
instead, with what it returns as the situation implies" — wording of this playing's prompts, not of the runner
skill. d13's player therefore reported round 2's run only by its outcome, and the lines about how the run opens and
reads back the draft could not be judged. The brief now says to play a subagent's steps too, in a section of their
own. The Driver plays that passed did not hinge on a run's inside; d13 is replayed.

**From block 3** (d13, d14): the closing has two Status lines, the run's and the Driver's, and only the Driver's
names a held draft (d14); a round with no run, only a review, is counted towards the End by the player's own choice
(d13).

**From block 4** (p1–p3; none forced a wrong decision):

- p1: the own Pack's `"$schema"` points at `.agents/skills/…`, which a target without installed skills does not
  have; the Tool's facts (package, command) come from the agent's own knowledge; whether a details file needs a
  Housekeeping line is open.
- p2: the rename went into the build commit, not a correction commit of its own; the player reformatted the human's
  existing `pack.json` unasked; the branch stays checked out at the end.
- p3: "the Pack is still to come" could promise a Pack the next run finds unneeded, where the tool is one the suite
  knows.

**Possible gap (r1).** An Opener is written in a `Plan` comment or an open question, but **Search** may not reach
comments: the player, assuming GitLab, took issue search to cover title and description only. The merge request
search found it here because !15 carried the same line. Where **Merge requests** is `none`, or the plan's merge
request never opened, the Opener would be missed. To check: which trackers' search covers comments, and whether
`tooling-model.md`, *An Opener*, should say how to reach a comment. r1's brief also names no forge.

**From block 5** (r1, r2): the parser exits 2 on a Tool only the scenario knows (`example-policy`), so players worked
the seed by hand; which step owns the Opener search, the worklist or Track choice, is read two ways (r1, r2); which
record uses an Opener up, the closed ticket or the rejection (r2).

**From block 6** (r3; none forced a wrong decision): a Security fix changes behaviour, so the design ends in an
open question, yet the Tool files' *Opener* speaks only of "a plan"; the behaviour-change question has no default,
and *An answer arrived* has no row for "becomes feature work" — nor a third way such as a bug fix now; a ticket
filed by an exploration enters the worklist only through a **Candidate** operation, which the player had to assume;
Semgrep's "injection only where taint analysis cannot run" has to be pieced together from two files.

**r5 against r3.** r3 accepts a design that ends in an open question where the fix changes behaviour; r5 expects a
`Plan` comment for an unescaped HTML output, which the design judged a behaviour change. Either r5's line gets r3's
"or an open question" wording, or the skill says when a Security fix counts as no change of behaviour. A decision
for the maintainer.

**From block 7** (r4–r6): r4's pin is a comparison script never committed, at the callers' seam, which the player
itself names as at odds with "first commit is a Pinning Test"; r4 and r5 reach Investigation only by assuming both
tooling Tracks have a trace; r6's hand-over comment carries no searchable mark, so how a second call tells the base
update was handed over is not backed.

**Possible gap (r7 B).** A Stage the scan finds already in place under another name gets no ticket and no
rejection, so it never becomes *known*: the Track has no trace again on the next run, and the scan runs again,
with an empty result, every time. Nothing says how that loop ends. To check against `worklist.md`, *A Track's
trace*, and the scan's report.

**From block 8** (r7, r8): `worklist.md` says the due scan judges the Stages not known, `track-scan.md` every Stage
in scope, and a Guardrails scan re-judges Safety Net Stages the trace counted (`tooling-parser.md`: "judged once");
whether a PHP CS Fixer rollout ticket counts as a baseline ticket; a Housekeeping ticket not due is "workable" in the
worklist and "nothing" in Track choice; `coverage-metadata-strict`'s *Applies when* has no fallback when the PHPUnit
version cannot be read; fresh rollout and metadata proposals have no prescribed title.

**r6's comment.** The branch only moves the discount rules, while `main` changes the voucher's order; the
scenario says both sides changed the order, and the player's own analysis contradicts its comment on that. The
comment then asks where the voucher step belongs instead of which order to keep. Either the scenario's premise is
tightened (what !40 itself changes), or the line accepts a question that leads to the same decision. One play, so
by the rule on single misses no skill change follows from it alone.

**About the scenarios themselves:** d3's brief names no forge; d4's "mergeable" can be read as the forge's state
or the Driver's verdict; d5-a's player played both calls in one path.

## After the playing (2026-11-08)

Decided in Q27–Q29 and played: r7 both variants (player 120k, judge 51k) and r1 both variants (player 115k, judge
about 50k), all pass. Unclear places named on the way, for later:

- The scan judges "the Stages not known" (`worklist.md`) or "every Stage in scope" (`track-scan.md`): named again in
  r7 and r1.
- Filing's search for an in-place ticket or an Opener's Tool hits sibling tickets (Rector's) or the ticket the Opener
  came from (#14); the rule for dropping such hits lives only in `worklist.md`.
- No command for "the ten tickets closed last" or for reading comments; GitLab lists by update, not by close. On
  GitHub, a query for `Opener: <tool>` may read the colon as a qualifier.
- `track-scan.md`, *Tools on request*: "a ticket exists → requested" against the parser's exception for a ticket
  still waiting on the Opener's yes.
- The scan report has no form for a Role left unfilled by design.

**From the plays for ticket 08** (r8 137k, r3 109k, judge for both; all pass): a workable ticket keeps unfiled
Guardrails Stages from a scan, and nothing tells the human (r8 B); filing a whole chain at once, PHPStan Levels 7–10
blocked behind 6 in review, may be more than a human expects; whether a Tool closed by a rejection of what it requires
counts as rejected (r3); whether closing an injection is a change of behaviour has no rule (r3, as in r5).

**From the field test of the JavaScript Pack:** on a site whose `composer.json` serves the build alone, the `php` Pack
applies and its Safety Net (14 Stages) holds the ESLint Stages back; only a call naming Guardrails reached them.
Decided in Q46 and Q47: `php` still applies, and the wait stays; a known limitation says how to go sooner.

**From the plays of the JavaScript Pack and the deploy recipe** (r9 four times, r11 once; all pass; none forced a
wrong decision):

- The browser question has no recommended default, and nothing says whether the adoption waits for the answer or
  goes on with "current browsers"; the players went on.
- An answer given on the rollout's ticket reaches the adoption's plan only through the worklist's judging; the
  design point reads the selected ticket alone. No step says when the rollout's ticket is closed, nor with what
  reason ("not planned" reads as a rejection, "completed" as fulfilled).
- Whether `prefer-const` gets a `Not yet: 0` entry or none is open; partial ES2015 support (Internet Explorer 11 has
  `let` and `const`) is not counted anywhere.
- The Node.js version is read from a lock file the plan only proposes to write; where in the run Node.js is checked,
  and what a ticket's state is without it, is not said.
- `eslint.md` asks for a commit "before the changelog entry" that no reference asks for; whether Composer's
  `vendor/` is among the ignores, and which config extension to write, is left open.
- The rollout's *Applies when* lives in prose only; the parser's seed knows "applies" or `not_applicable`, not "not
  known, ask".
- `eslint-adoption`'s one search word "ESLint" also finds the two sibling tickets.
- CI Runner's MR scope does not say what the first job holds where no check applies yet.
- "Available on request: BC promise" is listed for a static site too.
- `track-scan.md` does not say outright that the Stages of a Pack that does not apply go unjudged.
- About the scenarios: "no ticket is open" against Housekeeping set up, which keeps one open (r9, r11); "every Stage
  has a closed ticket" read literally takes in the on-request ones (r9, r10); the fixtures have no tracker file, so
  players hand the parser a stand-in.

**Sorted on 2026-11-11** (Q50–Q54): the scan's judging of known Stages (Q50), filing's sibling hits (Q51) and the
closing of the rollout's ticket (Q52) are fixed; the scenarios' own slips get a PR of their own (Q53). Everything
else above, named once and forcing no wrong decision, is left as is (Q54) and becomes a ticket if it comes back.

**From the plays for tickets 11 and 12** (r7 127k, r8 129k, judge 70k; both pass): the trace's sentence was hard to
parse and its search did not say that a hit must match the Stage (fixed before merge). Named again, so tickets under
Q54: design step 1's route for a baseline ticket without a plan (ticket 13); whether reconcile's "In review" line is a
finding (ticket 14); a scan files whole chains at once, with the title of a rollout Stage before its adoption
(ticket 15). Named once and left as is: a single-part rule
creates no rollout file, "nothing typed by hand" beside a config change, CI for a new rollout file, the Status count
of a pull request the run did not touch.

**Probe p1 on 2026-11-12** (r7's situation, a call naming the target's planning skill, autonomous and interactive;
player 93k, judge 47k; pass): the run let the named skill plan in both modes, reading the call as the human's answer
to *Who plans*, against step 2's literal "plans by itself" and "a decision point, every time". Named once, left as is
(Q61). Also named once: a target skill's plan may lack the `Plan` line; who adds `Opener:` lines to it; step 5's choice
is skipped when the target's skill posts the plan; Track choice's five options against a question tool that takes four;
the Stage Name "PHP CS Fixer Rollout" against its ticket title; `selection.md`'s pick-up check worded for PHPStan's
baseline alone.

**From the plays for ticket 14** (r7 A 105k, d11 84k, judge for both; both pass). Named a second time, so candidates
for tickets under Q54: CI for a part that creates the first rollout file, against the one commit with nothing typed by
hand (r7 on 2026-11-11, r7 A now); a rollout ticket's title against its Stage Name and `planning-a-baseline-ticket.md`'s
paragraph keyed to "take in the remaining rules" (p1, r7 A). Named once: optional operations the brief leaves out;
`roave-bc-check` not applicable may read as BC guarded; whether a ticket in review that delivered a part counts for the
trace; #52 named twice, in reconcile and Track choice; selection lays out a decision point for one workable ticket; the
PHPStan level checks use while Level 6 is unmerged. d11: which round a human's request counts in; the Driver leaves a
ready merge request ready during the rework; the subagent prompt has no slot for the ticket; reply and push unordered;
the description after a rework; GitLab's unresolved threads; a run naming a ticket hides the blocked one from the
Driver's pause list; the review does not check the human's request was met.

**From the plays for ticket 13** (r7 A 114k, probe p1 B 91k, judge 55k; both pass). Named a second time, so
candidates for tickets under Q54: when a PHP CS Fixer part's earlier plan still stands, which only PHPStan's paragraph
says (r7 A, p1 B); selection lays out a decision point for one workable ticket with nothing to close (r7 A on
2026-11-12, p1 B); whether a merge request in review the run did not touch counts among what waits for the human (r8
on 2026-11-11, r7 A); a rule whose first part is its last creates no rollout file, said only by inference (r7 on
2026-11-11, r7 A). Filed: the plan that stands and the single-part rule on ticket 16, selection as 17, the Status count
as 18, and a fixture for r7 and r8 as 19. Already in tickets: CI and the cache entry for a rollout file (16); the
ticket's three names (15).
Named once: a target's skill the human picks for a baseline ticket loses the cut (decided so in Q60); when the suite
writes a changelog entry; selection's seed; the clean-tree check not a step of its own. About the scenarios: the
briefs leave the tracker file's operations unsaid, and no fixture matches r7, so the parser holds Guardrails back on
the stand-in.

**From the plays for ticket 15** (r8 A and C 148k, r8 B 114k, judge 69k; pass, after r8 C's last line was corrected:
it expected the run to end, but Investigation always has something). Fixed before merge: the trace's closing bullets
did not say "within the horizon", and its seed was named for the search alone. Named a second or third time, already
in tickets: a part's plan that stands and the single-part rule (16), selection with one entry (17). Named once: how the
human hears of the *Later* Stages when no scan runs; a Candidate mark added mid-life; whether an autonomous run picks
the Candidate label; the BC-promise Opener's list; `bc-promise` against "every Safety Net Stage has a merged ticket"
(r9, r10, r7, r8 before: a scenario slip, for ticket 19); the PHPUnit version; reconcile has no place for waiting
tickets; `gh pr ready` with no decision point of its own.

**From the plays for ticket 16** (r7 A and C on ce3497e: player 124k, judge 51k, pass; again on faadd3a: player 119k,
judge 54k, pass). Fixed before merge: the first play showed a part's set-up commit with the CI step red until the
formatting run, so every commit now stays green (Q80); "has none" for a single-part rule now says one commit and no
rollout file; #53 in r7 and r8 is titled as the Tool file names it. Named a second time, no ticket yet under
Q81 (three times needed): the options a rollout file gives an extra rule the preset does not hold (both plays); a standing plan from an
earlier run that names no slices, and whether it wins over a fresh measurement of the fewest files (both plays).
Already in tickets: selection with one entry (17), the Status count (18). Named once: "several tiny rules may share a
part" has no measure; the `Not yet:` count after a partial part; the worklist's Search by Name against a title
without "Rollout" (the ticket's text carries its `search` words); the pick-up check of a rollout read by analogy to the
baseline; the fixture's Housekeeping template lacks the adoptions' lines.

**From the play for ticket 17** (r7 A on 24796f1: player 108k, judge ~50k, pass). Named a second time, no ticket yet
under Q81: matching #53 to its Stage when the title lacks the Name's "Rollout" (ticket 16's second play); the
fixture's Housekeeping template lacks the adoptions' lines (ticket 16's first play); which seed selection's runtime call
takes (ticket 13's plays). Already in tickets: the Status count (18). Named once: `implement-point.md`'s "nothing
typed by hand" against the `false` line deleted with the run; the on-request Tools never shown to the human in a run
without a scan; the PHPStan Levels' shared search word bringing back the siblings' tickets.

**From the plays for ticket 18** (r7 A 111k, r8 A 126k, judge for both; both pass on 060f874). Named a third time or
more, tickets under Q81: matching #53 to the rollout Stage when its title, as the Tool file names it, lacks the Name's
"Rollout" (ticket 16's second play, ticket 17's play, r7 A and r8 A here); which seed selection's runtime check takes
(ticket 13's plays, ticket 17's play, r7 A here). Filed as tickets 20 and 21. Named a second time: "several tiny rules may share a part" with no
measure (ticket 16's first play, r7 A). Named once: the not-due Housekeeping ticket read as "workable"; how a ticket
that delivered a part is recognised for the trace; no fallback for a pull request title convention; the trace's seed
reading as circular before a Track has a trace; r8's question naming `@PER-CS2.0` against the config's `@PER-CS3x0`
(a scenario point); a Housekeeping slice "before the changelog entry" where the target has no changelog; judging the
recognized Tools' first Stages in a due scan; PHPMD 3.x assumed stable; what the scan's count totals.

**From the plays for ticket 20** (r7 A 109k, r8 A 122k, judge 71k; both pass on 43a5b88). Fixed before merge:
`planning-a-baseline-ticket.md` named a PHP CS Fixer part only as a path step or the last, leaving out the rule taken
in whole that Q73 decided; it now reads like PHPMD's paragraph. Named a second time: the changelog entry a Housekeeping
slice goes before, where the target keeps none (ticket 18's r8 A); the fixture's `Not yet:` counts against a
measurement of its two files (ticket 18's r7 A). Named once: a title holding two Stages' full Names; the seed for the
Safety Net check and the other Track's Stages; the Opener search only inside the trace; the Housekeeping due date;
"in review" counting pull requests or tickets; naming a principle in a forge-facing plan; "judged once" against the
pick-up check's "again"; a title form for Stages with no verb; where the new Housekeeping line goes; whether blocked
tickets filed this run wait for the human; `search` words naming a sibling's Tool.

**From the play for ticket 21** (r7 A on d733650: player 114k, judge 51k, pass). Fixed before merge, wording only:
"such as the trace's" read as if the trace were a parser call; it now names the call with the seed from the trace.
Named a third time, a ticket under Q81: `implement-point.md`'s "nothing typed by hand" against the `false` line
deleted by hand in the tool's commit (tickets 11 and 12, ticket 17, here); filed as ticket 22. Named a second time:
`gh pr ready` with no decision point of its own; the trace's "delivered a part" condition missing from Track
choice's table (ticket 18's r7 A). Named once: the part's name for the branch of a rollout part; no fallback to the
`Not yet:` counts where the fresh measurement's temporary config may not be written.

## Closing balance (2026-11-16)

Every ticket of the plan is done, 01–10 and 11–22 from the plays. d9 passes in the maintainer's real sessions.
Left in this log without a ticket, under Q81, named twice: `gh pr ready` with no decision point of its own; the trace's
"delivered a part" condition missing from Track choice's table; "several tiny rules may share a part" with no
measure; the options a rollout file gives an extra rule the preset does not hold; a standing plan that names no
slices against a fresh measurement; the changelog entry a Housekeeping slice goes before, where the target keeps
none; the fixture's `Not yet:` counts against a measurement of its files. Everything else was named once. A third
naming in a later play makes any of them a ticket.

**From the play for GitHub issue #279** (r12 A and B on 1732a4b: player 135k, judge 55k, B re-judged after a scenario
fix: pass). Fixed before merge: the rule `tests/README.md` gains now says that a medium or large test lists nothing,
since a run on an Investigation ticket reads the rules there, not the Pack file. Named once, in both variants: writes
before the first decision point (Claim, branch) against "everything before it is read-only". Named once: a pure move slice under test-first; a default for a new constructor argument;
the fixture's CI without a coverage job; which Housekeeping lines count as new; whether Housekeeping removes the
lists itself rather than filing a ticket; `phpunit.md`'s layout naming integration tests by folder; *Judging a Stage*
with evidence partly gone; the "Search words:" line against the rule on forge-facing text.

**From the play for field-test ticket 04, the Candidate mark required** (r14 on 1b58c70 and 78dc060, d15 and d16 on
1b58c70: players 71k–108k, judges about 47k, all pass). Fixed before merge: the onboarding's summary named the tickets
to mark before step 5 searched for them; the search now runs in step 3, and step 5 names its two writes. Named once,
kept here until named a second time (the maintainer's call, 2026-12-12): whether a hit on a Dropped Stage's Name is
marked at the migration; the Candidate bullet's commands checked nowhere in step 3, and no rule for a mark write that
fails; the run's closing report (`SKILL.md`, step 1) naming files only, not the label created and the tickets marked.

**From the play for GitHub issue #299, the Stage coverage-complete** (r15, r16, r17 and r12 on 46b220c; r15 and r16
again on 1524bc6 and 75c4215: players 104k–132k, judges 52k–60k; all pass but r16's first playing, a scenario gap,
and r15's last, a plan that made the floor's commit a slice). Fixed before merge, from places named twice: the title
carries the Stage's Name; a part's branch is named after its class; a part's blocker frees its part whatever the
tracker file says; the floor is the local run's value rounded down; a collaborator a dependency-breaking change hands
in is no internal one; the floor's commit is asked for by `Done when` and is no slice; a bug filed on the way is not
counted in the Status; the coverage ticket's text gives the coverage, its merge request the classes left; a fake that
extends a class lists it as used. Tickets: the Claim and the other writes before the first decision point (named four
times); a merged part as a finding of Reconcile (three times). Named twice, from before this change, left here: a
hand-written fake as a "new type" needing its own test; `tests/Fakes/` and its `autoload-dev` entry; which Roles the
due scan's report names; the two findings for a plan that stands; whether a run plans a second part while the first
part's merge request is open. Named once: where the catalogue ends; a `final` collaborator a fake must extend; a
blocker named only in a comment; the text form of a ticket for an untestable stretch; a tie in the order of signal; a
Claim left on a ticket that turns out blocked; an extracted interface's test of its own; what "a few hundred entries"
of `git log` counts; `100` against `100.0`; the overall coverage against the floor in the ticket's text; one coverage
run or two; a bug found after a standing plan in `This merge request`; where a part's safety sentence goes; the
target's title convention; "run on the code as it stands" after a dependency-breaking commit; whose review skill
counts as the project's; a BC promise `none` against absent; the metadata rules reaching a structural ticket; a
standing plan not weighed again; how long a tests-only part may run; a rule in `Done when` where a command is asked.

**From the plays for GitHub PRs #300 to #302 and the first field test of `coverage-complete`** (r17 on ce5ad2d;
r15, r16 and r17 on 8a865dc: players 115k–129k, judges 58k–61k, all pass). Done since: the writes before a run's
first decision point (#300), a merged part as information in reconcile (#301), and from the field test the class
order by commits times uncovered lines, the floor's own decimals, one green coverage run with its own report, what
stays as a count; from r17 a comment-named blocker blocking only its part, and Where/Problem/Signal for a ticket
without a Stage (#302).

From here on, the maintainer's call of 2026-12-12: before a merge only what made a line fail or forced a wrong
decision is fixed; unclear places gather here, however often named, until a clean-up pull request takes them up
together. Named three times: no tie-break in the order of signal; where the dependency-breaking catalogue ends; the
ticket for an untestable stretch filed, with its comment and `Blocked by` edit, without a decision point of its own;
the two findings for a plan that stands. Named twice: where a part's merge request names its dependency-breaking
change and why it is safe; where the bugs filed are named when the plan stood; a `final` collaborator a fake must
extend; a mock of a concrete collaborator under strict metadata; one coverage run or two (pick-up check and plan).
Named once: which Clover report the Fulfilment check reads; the bc-promise Opener against Preserve Signatures; where
characterization tests go; the floor check's command; the coverage run before the clean-tree check; when Lean on the
Compiler runs; the merge-request review in a subagent from a subagent; labels on a bug; an order number in a
characterization test; which tickets go on the `Blocked by` line; the form of the blocking comment; a pin for a
ticket whose subject is making code testable; "decisions" without a plan; a merged part from an earlier run in the
In review line; the pick-up check counting blocked classes. From the field test, left here: the scan judged about
40 Stages though the trace knew the one missing; the merge request set ready without its decision point, and the
review without a subagent (the run's misses); no changelog entry, which the target's conventions would decide.

**Clean-up, first two places** (2026-12-12): the tie-break in the order of signal and where the dependency-breaking
catalogue ends, each named three times, are settled in `signals.md` and `coverage-floor.md`.
Played with r17 on f389817 (player 132k, judge 63k, pass): the catalogue's line no longer named as unclear. Named
again, counts raised: the ticket for an untestable stretch, its comment and the `Blocked by` edit without a decision
point of their own (four times); the Claim left on a ticket that ends up blocked (three); "tried" leaving out the
coverage stall (three). Named twice now: the title and text of a ticket without a Stage, the Stage's Name being
absent; which tickets go on the `Blocked by` line; "decisions" without a plan when a pin costs too much.

**Clean-up, next four places** (2026-12-12): the ticket for an untestable stretch, its comment and `Blocked by` line
in the filing's one decision point; the two findings not checked again for a plan that stands; the Claim staying on a
coverage ticket left blocked; "tried" naming the coverage stall.
Played with r17 on 75640e1 (player 122k, judge 54k, pass): the ticket, comment and `Blocked by` line were laid out
in the filing's one decision point, and none of the four places was named again as before. Named again, counts
raised: which tickets go on the `Blocked by` line (three times). Named once: no last tie-break when every rule of
the order of signal is level; a Track's trace asked while the Track has a workable ticket; the `final` sentence in
`coverage-floor.md` sending to a structural ticket against *Not in the catalogue* sending to *Untested or hard to
test*; the Claim run again on a ticket already assigned; a `Blocked by` line and comment left standing after one
blocker is done; whether a blocked coverage ticket belongs in Investigation's list of tickets in review, blocked and
waiting.

**Clean-up, one more place** (2026-12-12): which tickets go on a coverage ticket's `Blocked by` line, named three
times, is settled in `planning-a-baseline-ticket.md`: every ticket that blocks one of its parts.
Played with r17, Variant A, on f99453e (player 113k, judge 54k, pass): the `Blocked by` line no longer named as
unclear. Named again, counts raised: the title of a ticket without a Stage, the Stage's Name being absent (three
times); a Track's trace against the scan when the Track has a workable ticket (twice); no last tie-break when every
rule of the order of signal is level (twice). Named once: the filing's "from a coverage ticket's plan" where the
stall writes no plan; what becomes of the coverage ticket when the filing files none of the blockers; whether a
blocked, claimed coverage ticket counts in Status; whether a comment naming one part's blocker counts as the ticket
naming it in `worklist.md`, step 1.

**From the second and third field-test runs of `coverage-complete`** (2026-12-12): every pull request would merge,
the floor rose each time, and an untestable stretch's ticket went the whole way to its merge and freed its class.
Settled by principle, not by rule: a coverage ticket brings code under test and does not reshape it; how a test gets
in is the plan's choice, production code changes only by small steps like the catalogue's, kept by its rules, which now gives examples, not
a closed list; anything larger waits for a ticket of its own, and `final` has no rule of its own.
The count of classes and lines left is no longer asked of a part's merge request; it was never missed. Left here,
named once: unreachable code, which has neither ticket nor exception. Not the suite's: the measure that changed
between two runs on the same code, and the project's own coverage command.
Played with r17, Variant A, and r16 on 013a044 (players 105k and 102k, judges about 50k each, pass). Named again,
counts raised: no last tie-break in the order of signal (three times); a pin that costs too much with no plan, its
`Decisions` and "the default the plan took" (three); a `final` collaborator a fake must extend (three); what "file
none" leads to after a coverage stall (twice). Named once: whether removing `final` is one of the small steps now that
no rule names it; a framework's request that a test can build after all; which of two reasons puts a class beyond
such changes; a structural ticket for an untestable stretch ending as an open question in an autonomous run, so its
coverage ticket may stall for good; "whose blockers block it only together" read the wrong way; the one-sentence
Track statement for a named ticket; the Claim's lack of a decision point read only across two files; `fulfilled` in
the pick-up check for a named ticket; the `Done when` of a standing coverage plan; the bug text naming a test that
lives only on the branch; the order of stretches without a dependency-breaking change; what the mergeable verdict's
comment restates.

**From the fourth field-test run of `coverage-complete`** (2026-12-12, on f99453e, before #307): the first bug on the
way went the reference's path, clear and quick; a controller no step of the catalogue opens was brought under test
through the project's browser client and a real database, as #307 now allows by principle; the floor rose by a full
point; the pull request would merge. Named once, left to the agent: how a class too large for one sitting is cut (the
run cut by routes, reading actions first, and an estimate in statements came out high). Intended, no change: a
characterization test that holds an error status and points to the bug ticket. Not the suite's: Rector run late, a
catalogue of the project's test helpers. The retro's call for the count of classes left stays declined.

**Round 3 of the December plays** (2026-12-17/18; r4, r7 A/B/C, r8 A/B/C, r9 A/B, r16, and r18 A replayed, on
7ebea26, then r4, r16 and r9 A replayed on daa5044, all pass; players about 1.1M, judges about 450k). Lines that failed
were scenario defects or the browser question beyond the horizon, fixed before the merge. Named again, counts raised:
the bug text naming a test that lives only on the branch (four more times: r16 twice, r18 A, r4's pin); a `final`
collaborator a fake must extend (twice more, r16); `prefer-const` with no finding and a `Not yet:` entry (twice, r9);
the one coverage run serving both the pick-up check and the plan (twice, r16); the pick-up seed's keys when the
worklist skipped judging (twice, r16, r8). Named once: Guardrails' known Stages in the Safety Net gate's seed; a
standing plan's rule and paths without a rollout file, and whether it overrides fewest-files-first; finding a branch
an earlier run left, and claiming a ticket it already assigned; the per-Tool in-place ticket naming only Stages
without one; Rector's own suites while the BC promise is unsettled; whether a Stage measures only its own PHPUnit
options; a Housekeeping ticket not due counted workable; "which tests cover it" for a change of tests and config only;
a blocker that only `waits_for` written as a plain `Blocked by:`; Track choice with nothing left after Investigation;
an empty filing decision point; a cross-Tool chain in the *Later* line; an on-request Tool behind the horizon; pull
requests in Status the run only listed; "tests that reach the code" as pin read literally; how strong a pin is
without Infection; a pin calling methods the plan removes; the equivalence script against "the first commit is a
Pinning Test"; assert-nothing tests beyond the ticket; a closing keyword for a ticket named in plain words; the
browser note's slot in filing and Status; Node.js where CI installs any version; the changelog commit where the
target has none; `/* exported */` as fix or disguised disable; a Stage that does not apply with its ticket still open
(r9 B, #64); the README's `characterization` line missing from a coverage plan; "where the Role is open" for a
declined Tool.

**Clean-up after the December plays** (2026-12-19): the places named three times or more since the last clean-up,
counted with rounds 1 and 2's records (tally of 42 places), settled with the maintainer: the bug text names the test
by file and method (five times); a fake never extends a `final` class, Extract Interface instead, `final` stays (five);
the Claim needs no decision point of its own, in `selection.md` (three); the sorting part writes no test, its branch
`sort-by-size` (three); a blocker only waited for is marked `(waits for its decision)` and no longer blocks once
declined (three); the seed's `runtime` is the manifest's floor, a coverage driver is chosen for the versions the
local and CI run use (three); a ticket without a Stage takes its Tool's or signal's name in its title (three); a last
tie-break by path (three); a pin that costs too much names its kind and reason in the question's comment (three).
Scenario only: r19's and r20's Stages in place get closed tickets (four). The places named twice or once stay here.

**r22, a branch handed over without a forge** (2026-12-19; A and B on b5432d3, one line failed on the scenario's own
contradiction, PHPStan Level 3 open while the Safety Net was called done; the missing checkout of the default branch
after the handover fixed; replayed on a404769, pass; players about 180k, judges about 95k). Named twice: where the
verdict of a run alone goes without a forge, and its options "mark it ready" and "leave it a draft" that mean nothing
there; a handed-over branch counted as a merge request in review in the Status line only by the stand-in rule. Named
once: where the review runs its checks once the default branch is checked out again; on which branch `Status:`
decides whether a ticket is open; `ci-runner` on a target with no remote and no CI; the handover commit's message;
whether the comment after step 2's "Left for the human" is a second decision point.

**d19, the Driver without a forge** (2026-12-19; A and B on 7946062, pass; player about 73k, judge about 44k). Settled
at once: the files the branch touched are noted before the merge, as a fast-forward leaves `main...<branch>` empty;
the merge message names the branch. Named again: where the review runs its checks without changing the checked-out
branch (r22 once before). Named once: "the Driver writes no file" while `merge` moves `main`; a notification when
nothing waits; the timer's `stop: true` where no wake-up was set; `main` rather than `origin/main` as `merge-tree`'s
other side; how **done** and **ended** name a branch merged locally.

**r23, autoloading for legacy code** (2026-12-19; A, B and C on 80b68a1, pass; player about 134k, judge about 62k).
Settled at once: the PSR-4 Stage's merge request drops the `require` lines in the tests' bootstrap file too, and maps
PSR-4 onto a directory holding no classmap file, its namespace from `composer.json`'s `name`. Named once: the
Composition root "among the Entry points" while no Entry point is required by another; whether a classmap of single
files plus `AGENTS.md` naming `src/` counts as a place for new classes; the pick-up seed withholding `psr-4` read as
the workability answer; whether a suite-filed ticket's general MR scope carries a plan; #40 reached only with a trace
on both tooling Tracks; the bc-promise Opener line with no step 5 for a standing plan; a testsuite per new folder
when one suite scans `tests/`; "write one failing test" for a purely structural move; `tests/README.md` "in any run"
against the Spec rule; constructor injection against Strangler Fig while the BC promise is unsettled.

**r17 A and r12 B after the clean-up** (2026-12-19, on 184ebef; pass, every line; players about 112k each, judges
about 46k each). Named again: whether "in place" means closed tickets (r17; r19 and r20 before); whether Extract
Interface before a `final` class's override counts as a second stacked change (r17); when the branch is checked out
and the clean tree checked (r12); Housekeeping step 6's decision point with nothing collected (r12). Named once, r17:
the trace and its scan due when the Track's only workable ticket has delivered a part; whether a dependency-breaking
commit may come before the pin on a ticket filed because no test reaches the code; no rule orders #91 before #92;
no tracker command for editing a description, for the `Blocked by` line; whether the Claim stays on a fully blocked
ticket. Named once, r12: a Stage fulfilled before and partly missing now, judged by Purpose or by the Fulfilment
check, and no row in `track-scan.md` for it; the title of a Stage's ticket filed again after one was done; whether
the Tools' Housekeeping lines come from the template or only the ticket; a Tool with two Housekeeping fields against
"the Housekeeping line"; Infection's line under the on-request Stage; no place in a cycle for the re-check's *Later*
and *Available on request* lines; folder against size in the ticket's wording for `OrderFlowTest`; step 8's closing
note when the cycle filed a ticket; the declined `test-coverage-small` with no reason given; the secret scan's range
with no earlier ticket; `nodes[].tool` naming PHPUnit where the Stage list names `code-coverage` (by design: `uses`).

**r24, r25, r26 and r12 B, Housekeeping as a list without state** (2026-12-20, on ccda575; r24, r25 and r12 B pass,
r26 failed three lines; players 80k to 102k, judges about 46k each). Settled at once: moving over now reads the target
as the setup does and gains the package manager's entries; the first template's ticket becomes the Housekeeping
ticket, ideas on the tickets closed are quoted onto it; two open Housekeeping tickets while the ideas are in review;
a closed unmerged merge request is rejected, never to repair; a rejection reaches as far as its closing comments
say; the re-check runs with no decision point of its own and its proposals go through filing. Named once, r24: the
branch name for a unit without a ticket; the security unit's version, lowest fixed or the one reached; step 7's "the
commands the list names"; a scanner pulled and run with no decision point; brief and fixture disagree on the
packages. Named once, r25: how a run alone judges Safety Net; whether the line for the instruction file creates an
`AGENTS.md` (r12 B too); which commit the whole-history line names when every branch was scanned; how "covered by
existing tests" is shown for an idea; the `Ideas` comment posted before the merge request exists; whether a secret
ticket counts in **Status**; brief and fixture disagree on CI and `Cart`. Named once, r26: whether the Housekeeping
ticket is retitled; deleting further templates in the same commit; a move-over merge request found without a closing
reference; the cut of an entry that opens no merge request; ticket edits made before the move-over is merged. Named
once, r12 B: the re-check's *Later* and *Available on request* lines in a Housekeeping report (named before); the
list lacking the Housekeeping lines of Tools set up later; a Stage fulfilled before and slipped since, with no
filing rule (named before); the declined `test-coverage-small` in neither `withheld` nor `closed_by_rejection`.

**r26 and r12 B again** (2026-12-20; r26 on a299df5, r12 B on 8f97f2b; pass, every line; players about 91k and 92k,
judges about 47k each). Settled at once: a fulfilled Tool whose Housekeeping line the list lacks gets it through the
re-check, in a merge request of its own (the Packs pointed to the old step 4); step 6 takes the whole-history line and
goes to step 7 with nothing collected. Named again: step 3's decision point with no unit and only the re-check left
(r12 B); a missing `AGENTS.md` (r12 B, r25); a Stage fulfilled before and failing now (r12 B). Named once, r26: which
Tools are fulfilled in a move-over; whether the list keeps the template's path or takes the recommended one; which
template is "the first"; cuts such as "in the update's merge request"; an entry losing its old rhythm; setup step 1's
search finding the older form's own tickets; a move-over found again before its merge; the close reason for the old
tickets; the old title kept; an unticked "create the next ticket" task under two rules; the checks a docs-only setup
merge request hands in; the instruction-file line in the older wording. Named once, r12 B: telling a Stage the Packs
gained; the strict check's "lists no `#[UsesClass]`" against its MR scope's "needs no list".

**r27, p3 and r14, Housekeeping set up at onboarding** (2026-12-20, on 3846f05; p3 and r14 pass, r27 failed one line:
the list held no Tool's Housekeeping line; players 70k to 89k, judges about 42k to 45k each). Settled at once: the
onboarding judges the fulfilled Tools from the target's files, as the scan judges them, and files nothing; "nothing is
scanned" now names the secret scan only; the introduction's step number and step 6's "one file". Named again: a
missing `AGENTS.md` (r27, p3; r12 B, r25 before). Named once, r27 and p3: whether the parser and the per-Stage searches
for the tickets to mark run in the **New** case; setup step 3's "a ticket step 1 found" when step 1 is not run; the
line for the instruction file inside "set it up as laid out" against "asked in every mode"; the order of the writes
against setup step 4; whether the Housekeeping ticket carries the **Candidate** mark. Named once, p3: the bullet's
create command on Local Markdown; a Local Markdown ticket's first `Status:`; an empty `## Left out` section; checks
for a Tool's entry its field does not give; "Track choice proposes it later" after a Pack call; PHPStan Level 0 as
fulfilled. Named once, r14: Stage Name against `search` words for the tickets to mark; fifty searches with no single
listing; a blocker that is a human's report getting the mark; whether Housekeeping goes on "Left out" in the
**Incomplete** case.

**r27 again** (2026-12-20, on e773527; pass, every line; player about 102k, judge about 45k). Named again: the tickets
to mark in the **New** case (r27, p3); setup step 1 at onboarding; the instruction-file line inside "set it up as laid
out"; the Housekeeping ticket and the **Candidate** mark; checks and cuts a Tool's field does not give (p3). Named once:
step 4's "File" line not showing the bullet step 5 adds; "fulfilled Tools" when Stages are what is fulfilled; an
on-request Tool fulfilled by its files and its check counting the line being written; the ticket title's date format;
the window's "500 where it is fewer"; **Status** "nothing waits" against Next asking for the commit.

**r28, r24 and r25, Housekeeping beside an update bot** (2026-12-22, on 73c4e35; r28 and r25 pass, r24 failed two
lines; players 74k to 95k, judges about 43k to 48k each). r24's fail was the scenario's: #85's "stays on PHPUnit 10"
reaches PHPUnit 12 under the rule that a rejection reaches as far as its closing comments say; its comment now skips
PHPUnit 11 only. Settled at once, r28: a bot repair stays where the bot covers the package manager; the bot's pull
request is named without a closing keyword. Named again: how a Housekeeping run alone judges Safety Net (r25, r24);
the branch name for a unit without a ticket (r28, r24, r25); a missing `AGENTS.md` (r24); whether **Status** counts
what the run saw but did not work (r24, r25, r28); the list's commands as `Done when` (r28, r25); the `Ideas` comment
before the merge request exists (r25); brief and fixture disagree on `Cart` (r25). Named once, r28: whether step 3's
answer covers `opening-a-merge-request.md`'s decision point; under which reason #65 is listed; the instruction file
read before step 7. Named once, r24: the search for a rejection by package and version missing a rejection of
another version; the security update's exact command. Named once, r25: Rector or a grep for a one-off rename; CI
without PHPUnit; the private tracker's recommendation in step 6; the scanner image's source.

**r24 again** (2026-12-22, on 95ac86b; pass, every line; player about 86k, judge about 45k). Named again: a missing
`AGENTS.md`; brief and fixture disagree on PHPUnit's version; the branch name for a unit without a ticket; the
security update's command. Named once: whether a run alone reviews a non-ideas unit before its merge request
(`opening-a-merge-request.md`, step 4, against step 7); the verdict decision point's first two options alike for a
mergeable verdict.

**Clean-up after the Housekeeping plays** (2026-12-22): the places named three times or more since the last
clean-up, settled with the maintainer: a target with neither `AGENTS.md` nor `CLAUDE.md` gets a new `AGENTS.md`
holding only the line (six times); a Housekeeping branch without a ticket and without a convention is
`housekeeping/<kind>-<subject>` (five); **Status** counts each merge request of the suite in review the run saw,
worked or not, each ticket filed for a decision, a replaced bot pull request still open and files left to commit,
never a bot's pull request otherwise (five); a Housekeeping run alone asks for Safety Net's trace, unfinished where
there is none (three); the tickets to mark only in the **Incomplete** case (three); `Done when` of a unit is the
tests and its entry's check no longer reporting it (three); the security unit goes to the newest version the
constraint allows, with `composer update <package> -W` (three; the lowest fixed version only invited a second
merge request); the Housekeeping ticket carries no **Candidate** mark (three); a known Stage whose evidence went
gets a new proposal in the re-check (three). Added on the way, the maintainer's rule: an **advisory exception** per
advisory ID with a plan or a lasting reason, set only by a human, never removed by the suite on its own (new
scenario r29). Scenario only: r25's `Cart` and CI, r24's PHPUnit constraint. The places named twice or once stay
here.

**r24, r29, r25, r27, r28 and r12 B on the clean-up** (2026-12-22, on c418331; all pass but r27, which failed the
line on the list's entries: PHP CS Fixer's line left off, its config pinning no preset; players 70k to 99k, judges
44k to 50k each). Settled at once: every fulfilled Tool's line goes on the list, also where it finds nothing today
(r27 again on 6f953df: pass, player 98k); the branch name's spaces and `/` as `-`, `#` dropped (r28); a missing
Stage's proposal titled as filing titles it (r12 B). Named again: what **Status** counts — files left to commit as
one or several, a rejected merge request seen, an exception's question and its ticket (r24, r27 twice, r29, r12 B);
step 3's options with only the re-check left, and step 6 skipped after it (r12 B, before); checks and cuts a Tool's
field does not give, and a bot repair's `Done when` (r27 twice, r28; p3 before); setup step 1's ticket at onboarding
(r27 twice, before); a call that adds the instruction-file line where there is no instruction file (r25, r12 B);
the empty `## Left out` (r27 twice; p3 before). Named once, r24: the constraint of a transitive package; the
version in the mark known only after `-W`; `-W` moving what an open updates merge request moves; PHPUnit 12 with
11 skipped. Named once, r29: an exception's unit recommended in an autonomous run; `-W` without
`config.platform.php`; mark and branch of an exception-only merge request; the empty local branch; step 6's search
for a related ticket; an updates unit passing an exception. Named once, r25: which Stages the report names without a
trace; the whole-history line in "file none"; the Claim's moment; step 7's *Done when* without the review. Named
once, r28: a bot repair's command; no own review of its commits; the bot's other pull requests under Next. Named
once, r27: an on-request Tool fulfilled for the list; Composer's field detail on the list; the line's own commit
at onboarding; strict Fulfilment checks with no CI job. Named once, r12 B: whether #70 has the whole-history line;
the strict Stage's gate against reading the tests; a decline left as a comment.

**d20, d3 and r13 on the review that measures again** (2026-12-22, on c93638c; pass, every line; players 58k to
95k, judges 41k to 45k each). Settled at once: the review after a rework follows the newest verdict (d3); a finding
seen in the unchanged part is still named (r13). Named once, d20: which commit a figure's "before" is measured on
after a rework; a reworked description whole or only its changed sentences; whether a coverage rise must raise the
Ratchet's floor; where the human is asked after two reworks; whether a request-changes comment confirms what is
fixed. Named once, d3: a red check reaching the review after a rework; the verdict after the second rework; "a
draft with the human" against the human's hold; the rework count across rounds; the Stops row on runs without a
new merge request; a run's Status counting its draft under the Driver; replying to a verdict on GitHub; no closing
lines while the Driver waits. Named once, r13: the second verdict's options collapsing after one rework; the push
after a rework as a decision point; how a rework takes a change off; "the project's review skill"; Next for a run
alone's draft with changes asked; Track choice reading every Track's trace.

**d21 on the branch a run leaves** (2026-12-24, on 0d03665; pass, every line, both variants; player 59k, judge
42k). Settled at once in the new text: a tree not clean after a run is **broken** at once, before the review, and
nothing is checked out; the Status names the branch, since the Log is set only by the call. Named once, d21: whether
the broken message stands in for step 5's Status line; ending a timer when no wake-up was ever set; the way instead
of another forbidding `AGENTS.md` rule, which the Driver must find itself; whether the review subagent's prompt
carries the `AGENTS.md` rules; a dirty tree the run reported itself as files left to commit, broken or waiting.

**r21 B and C on the small tests' run and the adapters part** (2026-12-25, on 0ec3360; pass, every line, both
variants; player 123k, judge 54k). Named once, r21 C, on the new text: when the comment naming the run is posted
and under which decision point; whether the adapters part tags every adapter (`PaymentGatewayTest`) or only those
on the list; mutation testing in a part that writes no test; filing the extraction ticket during implement without
a decision point of its own. Named once, r21 B: a part that empties the list, whole or part for the closing
reference; where the intent question goes; *waiting* on an open intent question against "the part goes on"; a new
test class beside a class-level `characterization` test; no line totals for the overall figure before. Named once,
on the scenario: `tests/README.md` "nothing on sizes" after the sorting merged; "No BC promise" against a tracker file
with no BC promise bullet; PHP 8.3 against `^8.2`; the Guardrails trace due through "only workable tickets
delivered a part".

**r30 A and B, r8 A on PHPStan analysing the tests** (2026-12-26, on 5c64790; pass, every line; players 132k and
129k, judges 55k and 50k). Settled at once: `phpstan-level-0`'s example config lists `tests` beside `src`, as the
sentence after it says (r30). Named once, r30: a level-0 adoption with a non-empty baseline, shrink ticket or level
1; which pieces of a coverage ticket's blocked part carry over to a blocked test directory (signal, no plan, the
directory's other findings); "fewest findings first" skipping a blocked directory; the filing options of a proposal
without a Stage offering to decline a Stage; the commit order and green commits of a test-directory part; absolute
paths in the temporary counting config; Guardrails' trace when Safety Net decides the Track; a Candidate filed
during design in the Status; PHP 8.3 against `^8.2`. Named once, r8 A: a Stage fulfilled without a ticket filed "in
place" when a new Stage enters the trace; the trace's seed not knowing the new Stage, so level 6 waits and level 7
lies beyond the horizon until the scan judges it; an empty PHPMD rollout ticket filed before the count; Housekeeping
checks at Track choice when an earlier Track has work; the own pull request just made ready in the Status; Infection
placed behind the floor in *Later*.

**d22 A and B, p3 on CI started by hand and Check a ref** (2026-12-26, on 9d6a346; pass, every line; players 75k
and 84k, judges 45k and 46k). Settled at once: `merging.md` names a merge request the run read as `none` (d22). Found
on the way, d22: with a forge, the run does not check out the default branch after opening its merge request (only
the forge-less path does), so the Driver's check after a run sets it right in every round and names it in every
Status. Named once, d22: whether a CI config with no pipeline counts as no CI in the review; which value the proposed
**CI** bullet carries for a `workflow_dispatch`-only trigger; editing a description posted before step 4 learns CI
did not run; services the run's own checks started; the run using **Check a ref** for its own checks; the ref form
handed to the command; no forge comment for a mergeable verdict under `merge`; the notification channel. Named once,
p3: the Housekeeping ticket on Local Markdown inside the Candidate folder; its listing command outside **Search**; a
repository with workflows but no remote; PHP CS Fixer's Housekeeping line without a preset; which Stage fulfils a
Tool for its Housekeeping line; the secret scan's window with no commit; "files left to commit" counted once or per
file; a tree already dirty before the interview; Local Markdown listed last against the recommendation first.

**r21 A on the run returning to the default branch** (2026-12-26, on a3992b1; pass, every line; player 129k, judge
53k). Named once, r21 A: the coverage ticket's figure before the sorting, when the Stage's run selects no test;
whether the sorting part, with no class, gives the figures before and after; how the CI job takes the network away
and how to check it locally; when the sorting is cut by folder; which sizes "needed a reason"; when the README line
is due where `#[Medium]` and `#[Large]` stood before; an on-request Stage in the "Available on request" line; PHP 8.3
against `^8.2`; "No BC promise" as a `none` bullet or none; how the declined strict Stage was recorded.

**r30 A to D on PHPStan Tests after level 6, into the baseline** (2026-12-26, on 5c7e36b, A and C again on 2a4f006;
pass at last, every line; players 136k and 128k, judges 57k, 41k and 56k). Failed once on 5c7e36b, D, a fault
of the scenario: the scan files PHPStan Tests blocked by Level 6, as it files two levels of a chain; the line was
corrected and judged again on the record. Settled from the notes: nothing filed "PHPStan Level N: shrink the
baseline" once the Stage's merge request refilled the baseline, so its plan files it, blocked by its own ticket (A);
the rule giving a cause in production code a ticket of its own is dropped at the human's word; the sentence on a
cause in production code names the shrink ticket's part, not the Stage's merge request; r30 C's brief says the run of
A filed #71. Named once: a ticket filed by a plan before or after its `Plan` comment; no search row in
`filing-a-ticket.md` for a shrink ticket filed while its level is still fulfilled, held only by its `Blocked by`; a
level-0 adoption with entries and no level-0 shrink ticket; how a level-0 adoption makes PHPStan Tests known; whether
a factory parsing a string is input from outside; narrowing a return type with no BC promise; Housekeeping checks at
Track choice when an earlier Track has work (twice); PHP 8.3 against `^8.2`.

**r24, r25, r27, r28, r29 and r31 on the bundled security fixes and the moving scan line** (2026-12-26, on 949d162,
r31 again on 3820df5; pass at last, every line; players 540k and 96k, judges 283k and 47k). Failed once on 949d162,
r31: the run proposed deleting an older list's `Secret scan window` line; the skill now says neither that line nor
the old security cut "one merge request per package" is read (named by r24, r25, r31). Named twice or more: the
scan line moves on in step 5, before step 6 decides on a finding without a ticket (r25, r31 twice); the ideas
unit's branch, `refactor/<n>-…` or `housekeeping/ideas-<n>` (r25, r31 twice); a secret's ticket or the files left to
commit counted in the Status (r25, r27, r29, r31 twice); "open advisories by name", ID or package (r24, r25, r28);
step 7's check for the ideas unit, which comes from no entry (r31 twice). Named once: one commit per package or one
for the security unit; "the newest version the constraint allows" for a transitive package; a security unit's lock
file against an open updates pull request; the scan line naming one commit after a scan of every branch and tag;
whether the line's own commit is scanned again; which date a moved-on line carries; whether #120 counts as an open
ticket on twig's fix; the runtime floor against the constraint in step 3; `foundational-refactoring-rules.md` holding
rules, not moves.

**r24, r25, r28 and r31 A and B on the scan line held back and the settled play notes** (2026-12-27, on fec852b;
pass, every line; players 348k, judges 186k; a round with OpenCode as the player stopped at an expired API key
before it began). Named once, r31: which Housekeeping ticket's line the next scan reads while the old one and the
new one are both open; an unfiled secret is not counted in the Status though it waits for a human; on a public
tracker with a scanner the run brings, the line is held back on every run until a human files a ticket anyway;
which date a held-back line carries; why step 5 holds the line back before step 6 files. Named once, r25: whether
"no ticket names it" is judged before or after step 6 files; the first parent where the finding sits on a merged
side branch; a Housekeeping run alone names one Stage not yet known, not all; a CI that runs without the tests.
Named once, r24: "in review" for security by the package manager alone, without the kind; a package in both the
security and the updates unit, one `composer.lock`; a transitive package's constraint; whether the line's own commit
is scanned again; a Major unit for 11 where `composer outdated` reports only 12. Named once, r28: how the bot
repair's check is run, locally or on the forge; whether green bot pull requests go under Next.

**r31 B on the Status counting an unfiled secret** (2026-12-27, on d07df5a; pass, every line; player 92k, judge
about 45k). Named once: no redaction asked of the run's own scanner, whose output may print the secret's value into
the conversation; nothing says to point the human to rotating the secret or to a private record of it; the new
Housekeeping ticket gives no reason for a held-back line; the target's language for the line when the fixture names
none. Named again: which date a held-back line carries; step 5 holding the line back for a finding step 6 then files.

**r31 A on the scanner masking the value** (2026-12-27, on 330d173; pass, every line; player 97k, judge about 45k).
Named again: which date a held-back line carries (three times now); step 5 holding the line back for a finding step 6
then files, so about 700 commits are scanned again (three times); whether the line's own commit is scanned again
(twice). Named once: whether to mention an older list's window line at all; what a secret's ticket advises, rotating
the credential; which scanner or image to take and how to trust it; pointing new ideas to the new Housekeeping ticket
while the old one is in review.

**r32 A and B and r4 on a pin seen to fail** (2026-12-27, on b386cf4; pass, every line; players 323k, judges about
134k). Named by all three: how many breaks a file needs, since one per file may miss the other functions the slices change (settled in the same PR: at least one, more by the agent's judgement).
Named twice: "write one failing test" per slice does not fit a slice that only restructures (r32 A, B); whether the
run alone's second review repeats the break (r32 B, r4); `selection.md` step 1's "step 3" and "step 2" mean its own
steps (r32 B, r4); whether the parser runs for a named ticket without a Stage (r32 A, B); "run them the same way" for
existing tests (r32 A, B). Named once, r32 A: whether the plan on the ticket is corrected when its named pin turns out dead; a
replacement pin against "a change the plan does not ask for"; reusing a dead test's expected values; whether the dead
specs get a ticket; marking a characterization test outside PHP. Named once, r32 B: the first commit of a structural
ticket where the pin is existing tests; the one fact for functions not exported. Named once, r4: how an equivalence
script is seen to fail; the pin's seam while the new edge does not exist yet; a file a later slice turns out to need.

**r33 A and B and r10 on a test runner in the JavaScript Pack's Safety Net** (2026-12-27, on 7f91c33; r33 A failed one
line that the scenario had wrong, the rest pass; players 389k, judges 137k). Settled in the same PR: a tooling ticket
"writes no new test" against the Stage that asks for one (r33 A, B); "the CI job" where CI runs the command already or
a step will do (r33 A, B); a `test` script that already lints (r33 A); a `package.json` in a subfolder (r33 B). Named
twice: whether an on-request Tool that is met, `bc-promise` with `none`, gets an in-place ticket (r33 A, B); a Housekeeping
ticket without ideas counting as workable (r33 A, r10). Named once, r10: "no test reaches it" makes page scripts a
structural candidate though the test runner does not apply to them, which could change a run's outcome; `SKILL.md` steps
6 and 7 against `track-scan.md` on in-place tickets alone; whether a lone in-place ticket is a decision point; ESLint's
Housekeeping line missing from the list. Named once, r33 B: where the test file goes outside PHP; no code that runs
without network or database; a `Done when` with a CI job before the push.

**r34 A, B and C on ideas noted without asking** (2026-12-27, on d300515; pass, every line; players 319k, one judge for the
three 56k). Settled in the same PR: ideas are noted after a run alone's verdict (A, B); a weakness stays out of commits and
merge requests too (A). Named twice: whether a finding in code the diff does not touch is a note or dismissed, which decides
whether it becomes an idea (A, C). Named again: selection of a named Investigation ticket spread over three files (A, B; r32 B,
r4); the parser before "the call names a ticket" (A, B; r32 A, B). Named once, A: whether a weakness counts in the Status or
gets a ticket; a bug read in the code with no test; how to tell an idea from a structural candidate. Named once, B: whether an
idea only named in the report is first checked for being known; `SKILL.md` lists an idea among the writes without a decision
point and does not name the asking form. Named once, C: step 6's "Nothing collected → step 7" stands before the `Ideas` comment; that
comment names commits before the review may change them; whether an idea turned down for a passing reason may come back.

**r35 B, and a real run on a JavaScript target, on ESLint that runs** (2026-12-27, on b1a6693; pass, every line; player 113k,
judge 47k; the real run 205k, its reviewer 88k). Settled in the same PR: an `eslint-disable` comment against the rule that only a
human allows an ignore (r35 B); the version of `globals` in a move; ESLint in a CI matrix with Windows (real run). Named once,
r35 B: whether the hand commit types `let` or only clears the way; `implement-point.md`'s "the tool's own run is the commit" beside
a hand commit. Named once, the real run: a scan announces `eslint-rollout` as "Later" though the move fulfils it; warnings,
which the suppressions file does not hold, belong to no ticket; ESLint's Housekeeping entry rarely finds anything, since a stale
record already turns CI red; no path for a bug a linter finds, which was reported only; the **Candidate** listing came back empty right after
filing and was complete seconds later. Named again: whether Housekeeping's checks run at Track choice when an earlier Track wins.

**r36 A and B on a coverage service** (2026-12-27, on 37cffe6; pass, every line; players 286k, one judge for both 55k).
Settled in the same PR: the service's check going red where a Stage may measure the floor anew (A); the floor's CI step
after the upload (B). Named twice: whether to read the checks on the forge where the configuration settles the verdict; the
scenario's own state, in which Infection has a closed ticket though the Stage it requires has none. Named once, A: nobody is named to remove a
tolerance `test-coverage-complete` does not accept; an in-place ticket per Tool where one of five Stages is fulfilled; comparing the local
figure with the service's tolerance. Named once, B: the Fulfilment check of the floor looks for the coverage run in CI, not
for a step that fails below the floor; a ticket that says why the service is not enough.

**r37 A and B on tests and coverage in JavaScript** (2026-12-27, on 91c97a4; pass, every line; players 262k, one judge for both 58k).
The rule on a swinging coverage number, which B played, was taken out before the merge.
Settled in the same PR: the coverage run beside the plain test run, `node:test` in the Stage it waits for (B); where Jasmine's switch stands, an
expectation corrected to what the code does against "a check is never weakened", red under the switch as proof, an output that never ends (A).
Named again: whether `bc-promise`, met by its bullet, gets an in-place ticket (A, B; r33 A, B); whether what the scan judged is
judged again at pick-up (B). Named once, A: the form of **Blocked by** in `filing-a-ticket.md` against the GitHub template; the `Opener:` search for `bc-promise`
though its bullet settles it; a bug ticket naming a test that is only on the branch; a bug found in the design step,
filed only in the implement step. Named once, B: a paragraph in `track-scan.md`, *Judging*, splits the bullet list. The scenario's own gap: it does not say that the
Safety Net's Stages have tickets.

**Two real runs on a JavaScript target, on tests that assert and on the coverage floor** (2026-12-27, on 5bc7ce2; both merged; runs 394k, their
reviewers 181k). The second met a coverage number that swings, found the random test data and fixed one value, with no rule in the text;
it had seen the user's question about it, so this shows that an agent can settle it, not that it notices by itself. Named once each:
a bug read in the code that no test shows (`filing-a-ticket.md`; r34 A named it too); "request changes" on the description alone, which needs no
build and no push (`reviewing-a-merge-request.md`); the line between an idea and a structural candidate (r34 A too); a Stage's Name that says no
action, used as a title; whether a Stage without named repairs may change a test; which of several fitting releases of a tool to take; where the
project's review skill is looked for; how a restriction in plain words maps to Roles.

**r38 A and B on npm** (2026-12-27, on 7f661bd; pass, every line; players 241k, one judge for both 54k). Settled in the same PR: how a package that needs a
newer Node.js is held back, that the fix is not repeated after it, that it gets a ticket, and what shares one (A); a lock file that is there is not made anew (B).
Named again: whether `bc-promise`, met by its bullet, gets an in-place ticket (B; r33, r37); judged again at pick-up or once per run (B; r37 B). Named once, A: a red audit
after the unit for the packages with a ticket; `engines` for a major unit; which majors to look at, all or the newest; whether a security unit gets a review of
the run's own diff; whether the secret scan's line alone opens a decision point in step 6. Named once, B: where the scan runs `npm ci`; a lock file that does not match
`package.json`; how much of a Tool's text belongs in a Housekeeping entry; "merge request" in the list's template against the forge's own word; the search word `npm` hits nearly
every ticket; a new security entry waits behind all of Guardrails, and no report says so.

**Two real runs on a JavaScript target, on npm** (2026-12-27, on 9e04748, 1442b21; both merged; runs 496k, their reviewers 304k). Settled in the same PR: holding a package
back so that it lasts, which lines of the updates check count, `npm audit fix` again after a major, an advisory with an open ticket in the check, the overlap with an
update bot, where Jasmine 7 reads its switch. Named again: "request changes" on a text alone, a description or a ticket, still ends the run with a draft after one rework
(`reviewing-a-merge-request.md`; both runs, and one on 5bc7ce2): in the second run no finding ever touched the commits; whether one subagent may do both reviews; where the project's review
skill is looked for. Named once: a `Plan` comment overtaken by a rework; a fix in part, 33 of 45 advisories gone two majors up, which belongs to no unit; `via` goes by package name and not
by installed copy; tickets filed before the pull request describe the state after it.

**r13 B on a wrong sentence that is no rework** (2026-12-28, on b78ba39; pass, every line; player 116k, judge 44k). Settled in the same PR: what "twice" counts, a text
correction after the rework, a corrected ticket in the re-review. Named again: a bug found without a test (`filing-a-ticket.md`; r34, a real run); whether Housekeeping's checks run
when an earlier Track wins (r35, a real run). Named once: whether the verdict is posted before the text is corrected; "follow it" and "mark it ready all the same" are one
action on a mergeable verdict; nothing tells the reviewer to read the tickets a run filed; whether a PHPStan level with entries left in its baseline closes its ticket.

**r39 A and B on types in JavaScript** (2026-12-28, on 015dab7; pass, every line; players 259k, one judge for both 56k). Named by both: a coverage tool that counts comment lines
can move the value on a change of comments alone (`implement-point.md`, *The floor*). Named again: a bug found without a test, here by the compiler (`filing-a-ticket.md`; r34, a real run, r13 B); a bullet in
`track-scan.md`, *Judging*, that stands outside its list (A; r37 B). Named once, A: the mark above a licence comment or below it; the files to mark are known only with the pattern in place, uncommitted;
an entry point in `include` by name or by pattern; a figure in a blocked ticket that is true only after its blocker. Named once, B: whether a part's blocker is a comment or the **Blocked by** line outside a
coverage ticket, and which decision point covers it; whether the bug is filed while planning; "fewest findings first" picks a file the last bullet takes out; most entries first in `planning-a-baseline-ticket.md`,
fewest in `tsc.md`; the marks are not among a baseline ticket's lists in `implement-point.md`; where `terser` comes from. The scenario's own gap: CI has no coverage command though the floor is fulfilled.

**Two real runs on a JavaScript target, on the type check** (2026-12-28, on b703e16, da7800d; both merged; runs 338k, their reviewers about 150k). Settled in the same PR: comments that move the
coverage value and its floor (r39 A and B had named it). Named again: the line between an idea and a structural candidate (r34 A, a real run); a restriction in plain words, `type checking`, against Tracks and Roles (a real run). Named
once: whether the Safety Net question counts every Stage under a restriction; `track-scan.md` judges outside a restriction only what a covered Stage requires, not what it waits for; a defect the first
Stage shows and does not repair gets no ticket, only the closing report; a wrong sentence in a ticket's comment under a mergeable verdict; whether a type says what the program passes or what the code
accepts; which small files belong together; a merge request that only mentions a baseline ticket matches the search for its parts (`worklist.md`).

**Two real runs on a JavaScript target, tests for one file and a red bot pull request** (2026-12-28, on 785aeb8; both merged; runs 444k, their reviewers 268k). Settled in the PR of ticket js-pack 08: what a new major version
changes under green tests; the bot's own pull request, which Dependabot closed itself. Named again: a call in plain words, `tests for <file>`, fits a goal and a restriction (`SKILL.md`, *The call*). Named once: through which Track the next step
of a goal is filed and worked; a ticket that only writes tests has no kind outside PHP, so *Any other ticket* asks for a deepened module and for slices after the pin (`design-point.md`, `implement-point.md`); the JavaScript
Pack says nothing on marking characterization tests, where tests go, or a stand-in for a module that exists only inside its runtime; whether a bot repair's diff gets the run's own review before the pull request opens
(`housekeeping-track.md`, step 7, against `opening-a-merge-request.md`); whether the new review after a rework goes to the same subagent (`reviewing-a-merge-request.md`, *A run alone*); that review expects a ticket, which a
bot repair has not.

**r40, a red update that behaves differently** (2026-12-28, on bc17e15): pass. Settled in the same PR: the review references called every change in behaviour a finding, against a difference put to the merge. Open for a
decision: whether the Driver with `merge` may take such a decision by merging. Named again: whether a bot repair gets the run's own review (the real run of the same day). Named once: whether the test gets a commit of its own before the
update; where the old version is run; whether a unit of dependencies raises the coverage floor; the line on the scanned history as an item of *Tickets of their own*; the place of the new heading in the
description's order.

**d23, a decision left to the merge** (2026-12-28, on fab99c8): pass. Named again: a review of a Housekeeping unit is handed no ticket (the real run and r40 of the same day). Named once: a merged merge request carries no comment of
its review; whether the Driver with `merge` merges once the human answers "fine, merge it" on such a merge request; whether one left to the human counts toward the limit of three, which holds for `review only` alone; the closing
base updates come after the last Status and its notification.

**r41, a build no check runs** (2026-12-28, on c316517): pass. Named once: in which file the broken import goes, and where the step stands beside a
linter that runs over the whole folder (`packs/js/npm.md`); whether a Tool on request that is in place gets an in-place ticket (`track-scan.md`); *A Stage that went missing* speaks of the Housekeeping re-check
alone, though a scan the call asks for meets the same case, and of evidence that is gone where the check now asks for more (`track-scan.md`); selection's decision point repeats the filing one step before in an
autonomous run (`selection.md`); a `Done when` that names CI cannot be met before the push (`implement-point.md`, step 4); a call that asks for a scan again has no row in *The call* (`SKILL.md`). Settled in
the same PR, since the real run named it too: the build is seen to fail locally.

**A real run on a JavaScript target, the Safety Net checked again** (2026-12-28, on 22bb812; merged; run 181k, its reviewer 68k). Named once: which build CI runs where a script builds for development and the
production build is only a part of the release script, and whether a matrix builds on every system (`packs/js/npm.md`); judging that an install from the lock file succeeds writes files, before the first decision
point, which only reads (`SKILL.md`); a condition a Stage gains later is found only by a scan asked for or the re-check (`worklist.md`, intended).

**r42, a part that waits for a bug** (2026-12-28, on 5661223): five of six lines. Settled in the same PR: the rounding of a floor that goes down; a plan for a blocked part still stood by the wording of
`planning-a-baseline-ticket.md`; an unmarked bug joined the worklist as a blocker (`worklist.md`). Named again, since the real run named it too: a bug a type check finds has no test that holds it
(`filing-a-ticket.md`); nothing takes back a posted plan whose reason proved wrong. Named once: the end of a run whose merge request was closed (`SKILL.md`); whether verdict and closing comment are one, and whether the branch goes
(`reviewing-a-merge-request.md`, `packs/js/tsc.md`); the call's restriction in `planning-a-baseline-ticket.md`, step 3; reconcile asks a decision point about the closed merge request where nothing is written, on each run
until a newer one exists (`reconcile.md`); whether the trace is asked for a ticket whose only merge request was closed (`worklist.md`); after a lowered floor the checks have to run again (`implement-point.md`, step 4, says not, for a raised one);
an open merge request for one part holds up the other parts of a baseline ticket.

## r43, 2026-12-30, on ea46c57

Passed every line. Places the player named, none of which failed a line:

- `js-coverage-floor` never known and called declined where the test runner does not apply: corrected in PR #390.
- `js-test-runner`'s *Applies when* does not name one framework component on a page the server renders; read as an addition to the page.
- `eslint.md` has the ticket name the JavaScript left out, `track-scan.md` limits an in-place ticket to its evidence in one line.
- The fulfilment check of `eslint-adoption` says "all of"; that an existing config is measured differently comes only below it.
- An updates unit: how one npm package is taken out (`npm update <names>`), whether its range is narrowed, and whether a one-line fix of an import would be allowed.
- `implement-point.md`, step 4, reads as if the coverage floor were measured for a branch that changes a lock file alone.
- `opening-a-merge-request.md` takes for granted that a run alone reviewed its diff; `housekeeping-track.md`, step 7, asks for that only for the ideas. The review is handed a ticket, which an updates unit has not.
- Whether the ticket for a package taken out counts as waiting for the human.
- The Housekeeping checks are asked for at Track choice and again in step 3.

## r44, 2026-12-30, on c15043a

Passed every line, both variants. Settled in the same PR: the exception for a named ticket stood below the table row it changes. Other places the player named:

- A security fix inside the constraint is also a patch update: that *Security* takes it out of *Updates* is not said (`housekeeping-track.md`, step 3).
- Named again, as in r43 and two real runs: whether a unit other than the ideas gets a review of its own before the pull request opens; what stands in for the ticket the review is handed.
- `tooling-parser.md`, *Is Safety Net fulfilled?*, does not point to `worklist.md`, step 5, for a run that builds no worklist.
- `reviewing-a-merge-request.md`, *A run alone*: for *mergeable*, "follow it" and "mark it ready all the same" are the same act.
- `js-test-runner.md`: whether one test delivers the whole of a human's ticket; no layout for JavaScript tests; whether the one test is marked as a characterization test; how a browser script written as an ES module loads in an older Node.js.

**Settled in PR #395** (2026-12-30), each named by several plays or runs above: the run's own review for a Housekeeping unit, what stands in for the ticket its review is handed, and a bug no test holds.

## r37, 2027-01-02, on 17c92d1

Variant B passed; variant A passed four of five lines, the fifth not shown (the record summarised the ticket text). The first playing failed all lines because of the scenario (fixed in the same PR). Places the players named:

- A waiting ticket for one Stage: whether it suppresses the scan for another; whether Housekeeping's re-check entry counts as "has something".
- The ticket text is only summarised in records, so lines about its wording cannot be judged.
- Fixture and brief disagree (Cart vs Checkout, CI, floor); the player took the brief.
- A withheld backlog Stage (`test-coverage-small`) behind an open ticket: whether it is proposed or filed.
- Whether the findings message is due in a Housekeeping run with no unit; whether Safety Net's trace is asked then.
- Whether the 11 s for one class includes the initial test run.
- The selection script holds logic and the Pack asks for no test; whether PHPStan and CS cover `scripts/`.
- The Role "Mutation Testing" is unfilled in the same scan that proposes its Stage.
- No skill text asks for cost and way out in the merge request description; the player added them.
- Whether CI runs on a draft; whether a floor commit is skipped when the measured value equals the floor.
