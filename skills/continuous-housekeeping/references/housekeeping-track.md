# Reference: the Housekeeping Track

Works one **unit** of Housekeeping: a merge request of its own to repair, an update bot's pull request to replace,
an update or upgrade the
**Housekeeping list**'s checks report, or the ideas left on the **Housekeeping ticket**. One run works one unit.
It ends with that unit's merge request open, or with nothing to work.

Reached from `/continuous-housekeeping` and from the run's Track choice. A file named here without a path
lives in `../../continuous-refactoring-run/references/`; `housekeeping-setup.md` lives beside this one. Every
command comes from the list or from the target's `## Refactoring operations` section; every text for the tracker,
the forge or the list follows `forge-facing-writing.md`.

**No state of its own.** What is due is read each time: from the list's checks, run now; from the forge's merge
requests that carry the Housekeeping mark and the update bots' pull requests; from the open Housekeeping ticket, found through the **Housekeeping**
operation. Nothing is ticked, and no date is kept.

**Nothing to work** — where a step says so: reached from `/continuous-housekeeping` the run ends; reached
from Track choice, return there with Housekeeping marked as tried (`track-choice.md`, *Coming back here*).

Decision points here are laid out as `../../continuous-refactoring-run/SKILL.md`, *Decision points*, says.

## The mark

A unit is told by its **mark**, a line in its merge request's description:
`<!-- continuous-refactoring:housekeeping <kind> <subject> -->`. Title and branch follow the target's language
and convention.

| Kind | Subject | Example |
| --- | --- | --- |
| `security` | the package manager | `security composer` |
| `updates` | the package manager | `updates composer` |
| `major` | the package and the major version | `major phpunit/phpunit 12` |
| `upgrade` | the list entry's subject and the version | `upgrade php 8.5` |
| `ideas` | the Housekeeping ticket's reference | `ideas #412` |
| `list` | the Tool whose line the list gains | `list phpstan` |
| `bot-repair` | the bot's pull request it replaces | `bot-repair #87` |

Without a forge — **Merge requests** says `none` — the mark is a trailer on every commit of the unit's branch:
`Housekeeping: security composer`.

- *In review* — an open merge request carries the unit's mark; for `security` and `updates`, one with the same
  package manager. Without a forge: a branch carrying the trailer that the default branch has not merged.
- *Rejected* — a merge request with the same mark was closed unmerged; for `security` and `updates`, the packages
  its closing comments name, at those versions. Where the closing comments reach further — "we stay on PHPUnit 10" — that
  holds too, for every version they reach. Or the list leaves the package or the version out, which holds with a
  forge and without.
- *Finding them* — read the open merge requests in full. Look for a closed one by the package and the version,
  which stand visibly in its text, with the tool **Merge requests** names, and take it only where its
  description carries the mark.

## 1. The mechanism

The **mechanism** is three things: the **Housekeeping** operation, the list it names, and the open Housekeeping
ticket. Read the operation, the list, and the open ticket, found the way the operation says. The first row that
applies:

| Found | Then |
| --- | --- |
| no **Housekeeping** operation, or no list where it names one | `housekeeping-setup.md` |
| the older form: a template with a `Rhythm:` line, or several templates, or an open Housekeeping ticket with a task list | `housekeeping-setup.md`, *Moving over* |
| no open Housekeeping ticket | `housekeeping-setup.md`, *A list without a ticket*, then step 2 |
| the list and one open ticket | step 2 |
| the list and two open tickets — the older one's ideas in review | step 2; the younger collects the ideas, the older belongs to that merge request |

*Done when* one row is taken.

## 2. The secret scan

Every run, before anything else: *The secret scan*, below. Its findings wait for step 6.

*Done when* the scan ran or was found unable to run.

## 3. The units

Run each check of the list, read the forge for the merge requests that carry the mark and for the open pull
requests of an update bot (*Update bots*, below), and read the Housekeeping ticket's comments. Where the call names an entry, a package or a
unit, only the checks it needs run, and the closing report says that the others did not. Sort what was found into units, in this order:

1. *To repair* — a merge request carrying the mark that is open and blocked (`updating-the-base.md`, *A blocked
   merge request*), red, or asks for changes: *A merge request that comes back from review*, below. One closed
   unmerged is rejected, never to repair.
2. *Bot repair* — per open pull request of an update bot whose checks are red: *Update bots*, below.
3. *Security* — per package manager whose audit reports an advisory: one unit holding every package it reports,
   each to the newest version the constraint allows, where that has every advisory fixed; the constraint is raised
   only where it allows no fixed version. A fix that needs a new major version is still this unit, not a major one.
   A package with an open ticket on its fix, or on the package that pulls it in, stays out.
4. *Updates* — per package manager the list has an updates entry for: one unit holding every package its check
   reports with a patch or minor update. A package with an open ticket on its update to that version stays out.
5. *Ideas* — the Housekeeping ticket, where a comment on it proposes a change to the code.
6. *Major* — per package and major version the check reports: one unit.
7. *Upgrades* — per entry of the list that opens a merge request: one unit for each version its check reports,
   in the list's order.

Then take out what is in review or rejected (*The mark*), what an update bot covers (*Update bots*), and:

- **Safety Net is unfinished** — read from the parser (`tooling-parser.md`, *Is Safety Net fulfilled?*) → units 2,
  3, 4, 6 and 7 are taken out: without a safety net an update cannot be trusted not to break something. Units 1 and
  5 stay. Where Safety Net has no trace, it is unfinished; the closing report names the Stages not yet known and
  that a call of `/continuous-refactoring-run` scans them.
- **The limit is reached** — the open merge requests that carry the mark are as many as the list's **limit**, or
  more → only units 1 and 2 stay. A bot's own pull requests do not count.

An older list's `Secret scan window` line and security cut "one merge request per package" are not read, and no
change is proposed for them.

Entries of the list that open no merge request — the re-check of the tooling Tracks, a check a human added —
run here only where no unit is left: *Entries without a merge request*, below.

One decision point:

- **Findings:** each unit in the order above, with what its check said; what was taken out and why — in review
  with the merge request, rejected with where, covered by a bot, Safety Net unfinished, the limit; open advisories
  by ID where the audit gives one, with package and version; each advisory exception already set (*Advisory exceptions*, below); a bot's pull request still open
  whose replacement was merged.
- **Options:** work the first unit (the recommendation); work another the human names; end the run.
- A call that names an entry or a unit has answered it, whatever the order says; what Safety Net and the limit
  took out stays out. It fits several units → the first of them in the order above. None of them has work → nothing to work; no other unit is taken instead.
- The answer covers every write of the unit up to its merge request: the branch, its commits, a ticket of its
  own the work proposes in step 6, and for the ideas the next Housekeeping ticket and the closing comment.

Assign the Housekeeping ticket per **Claim**, where the unit is the ideas and the target has that operation.

No unit and nothing left to run → step 6 for what the secret scan found, then nothing to work: name each unit taken
out with its reason.

*Done when* one unit is chosen, or there is nothing to work.

## 4. Work the unit

Check out the unit's branch per `implement-point.md`, step 2. Where the target names branches by no convention, the branch is `housekeeping/<kind>-<subject>` from the mark, its spaces and `/` as `-`
and its `#` dropped: `housekeeping/security-composer`, `housekeeping/ideas-412`, `housekeeping/bot-repair-71`. The target's tests are green before the first commit; where they are not, the run hands the unit back
(`implement-point.md`, *A red check the branch did not cause*).

- **A bot repair** → make the update the bot's pull request makes, on this branch from the default branch, then
  make the code fit as for a major. The bot's pull request and its branch are never changed, commented on or
  closed: a push to its branch stops the bot from updating it, and one closed unmerged makes the bot skip that
  version.
- **Security, a major** → update each package with the package manager's own command, the one its Tool's
  **Housekeeping** field names where it names one, then make the code fit:
  deprecations, changed signatures, a configuration the new version reads differently. Where the target commits
  no lock file, a major widens the constraint (`^6 || ^7`) and keeps the old versions working; the **BC promise**
  holds where one is recorded.
- **Updates** → update every package of the unit.
- **An upgrade** → do what the entry says, one version.
- **The ideas** → step 5. Every other unit skips it.

**A new major version may behave differently under green tests.** Read the changelog of every major version in between, and run the
target's code that uses the package on the old version and on the new one, with inputs no test holds: empty, damaged, left by an
older release. A difference in what the application does:

- a setting of the package or a few lines keep the old behaviour → keep it, with a test that passes before the update
  too and is seen to fail without them;
- otherwise → the description names it under a heading of its own, as a decision for the merge.

In a security or an updates unit, the tests go red → take the package that breaks them out of the unit, to step 6
with what broke; go on with the rest. The description names each security fix that needed
a new major version.

A unit that goes through only by keeping or installing a version with an advisory may propose an exception for it
(*Advisory exceptions*, below). A unit with no clean way through — an advisory without a patched version, an update
that cannot be made green — → the branch keeps only what is green, and what is left goes to step 6. Nothing is left on the branch → no merge
request; step 6.

Housekeeping keeps current what the target already has; a tool it lacks is a ticket the re-check proposes.

*Done when* the unit's work is committed and green, or handed to step 6.

## 5. The ideas

Read every comment on the Housekeeping ticket that proposes a change to the code, whoever wrote it, the suite too, and weigh each
as a proposal:

| The idea | Class |
| --- | --- |
| changes structure and keeps behaviour; needs no choice between designs; the code it touches is covered by existing tests or checked by a tool the target runs; reads as a few commits | **fits** — carried out in this unit |
| was turned down by a person in a later comment | **turned down** — left alone, with that reason |
| is a refactoring that fails one of those | **too big** — proposed for a ticket of its own (step 6) |
| changes what the application does, or asks for something other than a change to the code's structure: a command to run, a dependency, CI, credentials, a file to fetch | **no refactoring** — left alone, with the reason said |

One decision point. **Findings:** each idea in one line with its class and the reason. **Options:** carry out as
classed (the recommendation); class an idea differently — the human names which and how; end the run.

Then create the next Housekeeping ticket the way the **Housekeeping** operation says, with the line of *The secret
scan*, *The whole history*, moved on where the ticket holds it. Comments made while this unit is in review land
there.

Each fitting idea is one or more commits that hold this idea and nothing else, each a move of
`foundational-refactoring-rules.md`; the target's tests are green before the first and after each, and one of them
reaches the code the idea touches and is seen to fail (the pin; `implement-point.md`, *A pin is seen to fail*; none does → the idea is not workable, and the comment of step 6 says
so). A commit that makes the code no easier to follow comes off the branch (`principles.md`, *Reader load*). An
idea that renames, moves or deletes something referred to from outside the seam names the one fact it is safe
because of (`implement-point.md`, step 4). An idea that turns out too big or no refactoring while it is built:
take its commits off the branch and class it anew.

*Done when* every idea is carried out, classed anew, or left, and the next Housekeeping ticket exists.

## 6. Tickets of their own

Collected so far: the ideas classed too big, what a unit left with no clean way through, a package taken out of an
updates unit, the plan of an advisory exception, the findings of the secret scan, after a whole-history scan its line (*The whole history*).
Nothing collected → step 7. For each, search first as `filing-a-ticket.md`, step 1, does. Then
one decision point:

- **Findings:** each with where it is and what the problem is, and its hits from the search.
- **Options:** file all (the recommendation), file some — the human names which —, file none. What is
  not filed is named in the closing report and stored nowhere else.

Write each ticket chosen:

- **An idea** → as `investigation-track.md`, step 3, writes a ticket: it is a refactoring candidate.
- **Anything else** → an ordinary ticket, created the way the tracker file says: the title says what is wrong,
  the text where it is and what was found — for a package, its name and the version; one ticket may hold several
  packages with one cause, as the Tool's **Housekeeping** field says. It is no refactoring and
  carries no **Candidate** mark; what happens to it is the human's.

Then, for the ideas, post one comment on the Housekeeping ticket this unit works. It opens with the word `Ideas`
on a line of its own and says for every idea what became of it: carried out, with its commits; filed as which
ticket; or left alone, with the reason.

*Done when* every collected item is filed, continues on an existing ticket, or is left unfiled by decision, and
for the ideas the comment is posted.

## 7. Deliver

- **The branch holds commits** → run the checks of `implement-point.md`, step 4, the target's tests and, standing in
  for the plan's `Done when`, the check of the entry the unit comes from: run again, it no longer reports what the
  unit fixed. For a bot repair, the check that was red on the bot's pull request, green on the branch. The ideas come
  from no entry: their review stands in, per `reviewing-a-change.md`, the ideas standing in for the plan. No other unit gets that review:
  the one of the opened merge request follows. Then follow `opening-a-merge-request.md`, handing in
  the branch, its commits, the checks, and the mark; for the ideas also the Housekeeping ticket, which the branch
  delivers whole, so the merge request closes it. The description says what each package went from and to; for a
  bot repair also that it replaces the bot's pull request, named without a closing keyword, which the bot closes
  itself once this one is merged, or else a human.
- **No commit was made** → no merge request.

Where the target's instruction file lacks the line of `housekeeping-setup.md`, *The line in the instruction file*,
or has its older wording ("ask the human which one, and recommend the younger"), the closing report's **Next** says so, and that a call asking for it adds or replaces it. The closing report names the units
left for later runs, and each taken out with its reason; under **Next**, each bot pull request still open whose
replacement was merged, for a human to close.

*Done when* the checks are green and the merge request is open with its checks read, or the branch is handed to the
human, or there was nothing to deliver.

## A merge request that comes back from review

Unit 1: an open merge request carrying the mark is blocked, red, or asks for changes.

1. *Blocked* → a base update per `updating-the-base.md`; reached from Track choice, that choice took it already.
   The run ends where that reference ends.
2. Otherwise check out its branch and bring it up to date. One decision point. Findings: each comment of the
   review with the change it asks for, or the check that is red and why. Options: make the changes (the
   recommendation); end the run.
3. Make each change in a commit of its own. A comment that asks for more than the unit is weighed as an idea and
   goes to step 6.
4. Step 7.

## Advisory exceptions

An update or a security fix that goes through only with a version an advisory names — no fixed version that the
constraint, a dependency or the runtime floor allows — may propose an **advisory exception**: one entry per advisory
ID, with its reason, in the package manager's own ignore list, which its Tool's **Housekeeping** field names. A
package manager with no ignore list by ID gets none; a switch that lets every advisory through is never set.

- **The reason** is either a plan that ends the exception — a ticket, or the step that ends it: "until the PHP floor
  reaches 8.2, #123" —, or why it may stand longer: "the vulnerable code path is not used: …". Where the plan has no
  ticket yet, step 6 proposes one and the reason names it. Without one of the two, no exception is proposed.
- **One decision point**, asked of a human in every mode. Findings: the ID, the package and its version, why the unit
  fails without it, the reason as it will be written. Options: set it, the reason chosen as a plan or as lasting (the
  recommendation); leave it out. Unanswered or declined → no exception on the branch; what is left goes to step 6.
- The merge request's description names each exception with its reason.

An exception already set is never removed by the suite on its own, nor a unit of its own: step 3's findings name it
with its reason and whether a fixed version is now reachable within the constraint and the runtime floor. A human
may name it for removal: the *Security* unit of its package manager then updates the package and removes the
exception; that is the recommendation only where the reason is a plan whose ticket is closed.

## Update bots

Read on every run, from the default branch:

- **Dependabot** — `.github/dependabot.yml`: each `updates` entry covers its `package-ecosystem` (`composer`, `npm`)
  in its `directory`.
- **Renovate** — `renovate.json` or `renovate.json5`, at the root or in `.github/` or `.gitlab/`, `.renovaterc`,
  `.renovaterc.json`, or a `renovate` key in `package.json`: it covers each package manager the target uses, unless
  `enabledManagers` lists others or `enabled` is `false`.

Where a bot covers a package manager, its *Updates* and *Major* units are the bot's and are taken out; a *Bot
repair* stays. A package
leaves the *Security* unit where an open pull request of the bot takes it to a version with every advisory fixed;
where that holds for every package, the unit is taken out.

**A bot's pull request** is one whose branch starts with `dependabot/` or `renovate/`, or whose author is the bot's
account. *Red* — a check of it failed; pending or merely behind the default branch is not red. Each red one is a
*Bot repair* unit, marked with its reference: in review while a merge request with that mark is open, rejected once
one was closed unmerged. One merged with that mark → the bot's pull request is not repaired again, and is named for a
human to close.

## Entries without a merge request

Where step 3 left no unit, run the list's entries that open no merge request, each in the list's order, with no
decision point of their own: they read. The re-check files through `filing-a-ticket.md`, below; what another entry
finds goes to step 6. Then step 7.

### The re-check of the tooling Tracks

Run `track-scan.md` for Safety Net and then for Guardrails, each as a scan the call asked for. Where that
reference hands on or returns, the way leads back here:

- **Proposals** → `filing-a-ticket.md`, with its own decision point; then go on.
- **None** → go on.
- **A fulfilled Tool whose Housekeeping line the list lacks** — a tool set up by hand, or one fulfilled the first
  time it was judged → one decision point: add the line as an entry, worded for the list's reader with its check
  and its cut (the recommendation), or leave it. Added → the entry is committed to the list on a branch of its own
  and delivered per step 7, its mark `list <tool>`; one such merge request for all the lines the scan found.

The closing report says what the scan found: the tools still in place, each one that went missing, each Stage
the Packs gained, and the tickets filed for them.

## The secret scan

1. **Scanner** — the one the target's own secret scanning invokes, read from its CI job or its config
   (gitleaks, detect-secrets, trufflehog or the like), with the file of known findings the target keeps for it, so
   that those stay quiet. The target has none → a scanner this run executes as a binary or a Docker image, writing
   nothing to the target, no file of known findings either. Either runs with the value masked in its output
   (gitleaks: `--redact`), else into a file outside the target, read for place and rule only.
   None can run → the closing report says what is missing.
2. **Range** — read the Housekeeping ticket's description for the line *The whole history*, below; it is missing →
   look for it in the closed Housekeeping tickets, newest first.
   - **Not found** → the whole history: every commit of every branch and tag.
   - **Found** → the commits of the default branch from the line's commit to HEAD; where that commit is no longer
     an ancestor of HEAD, from their merge base.
3. **Findings** — a finding with a ticket on it, open or closed — the same commit, file and rule — is left out:
   a closed one was dealt with. Each other goes to step 6 by commit, file, line and the scanner's rule. The secret's value is written nowhere: no ticket, comment, commit or report.
   Where people outside the project can read the tracker, the recommendation in step 6 is to file nothing and to
   report the places in this conversation alone.
4. **Result** — the closing report names the commits scanned, from and to, and how many findings it had.

### The whole history

Once the whole history was scanned, the Housekeeping ticket's description carries a line saying up to which
commit, in the target's language, with the date of the scan, followed by
`<!-- continuous-refactoring:secret-scan-full -->`. After a whole-history scan, add it to the youngest open
Housekeeping ticket — the one step 5 created, where it did —, as part of step 6's decision point. Each next
Housekeeping ticket (step 5) gets it moved on to the HEAD of the default branch this run's scan reached; no scanner
ran, or the scan broke off → the old line.

A finding no ticket names, open or closed, nor the scanner's file of known findings, holds the line back: it goes
only to the first parent of the oldest commit with one, so the next run finds it again; in step 5 every new finding
counts. One off the default branch after a whole-history scan → no line. Step 6's decision point and the closing
report say such a finding returns on every run until it has a ticket or, with the target's own scanner, stands in its
file of known findings.
