# Reference: the onboarding interview

Asks where a target's tickets live and how the **Refactoring operations** work there, and writes the answer
as the `## Refactoring operations` section of the target's tracker file (`refactoring-operations.md`, *The
tracker file*). That file is the interview's only write, besides creating and setting the **Candidate** mark
and, where the human agrees, setting Housekeeping up (steps 5 and 6). `refactoring-operations.md` names the operations and their fallbacks,
`tracker-file-templates.md` the templates; read both before step 1.

Run the interview inline, where the human can answer. Seven steps, in order: Explore, Ask, Check, Summarize,
Housekeeping, Write, Report. The commands are checked before the summary, so the one confirmation covers a section that
works.

**Speaking to the human.** Call what is being set up the "skill suite" and one call of it a "run"; use the
forge's own word for a merge request (pull request on GitHub).

**On record.** An answer the target's files already state is on record: it is taken as it stands, shown in
the summary as "already recorded", and asked about only if the human wants it changed there.

## 1. Explore

Read-only. Note each of these as found or not found:

- **The tracker file**, as the Ready step found it: whether it exists, which tracker its title or text
  names, whether it has a `## Refactoring operations` section, and which bold operation names that section
  carries.
- **The forge.** `git remote get-url origin`: `github.com` → GitHub, `gitlab.com` → GitLab, another host or
  no `origin` → no match. On a match, run one reachability check (`gh repo view` / `glab repo view`); a
  failing check or a missing command-line tool softens the wording of the recommendation and changes
  nothing else.
- **Signs of another tracker**, when the tracker file is missing: `AGENTS.md`, `CLAUDE.md` or
  `CONTRIBUTING.md` naming one, or ticket numbers in commit messages that match no ticket on the forge.
- **Marks already in use** for **Candidate**, **Priority** and **Rejected**: labels on a reachable forge
  that plainly mark refactoring work or priority (`gh label list` / `glab label list`), a mark the tracker
  file or the repository's docs name for either, and an `.out-of-scope/` folder at the repository root.
- **Housekeeping**: a **Housekeeping** bullet in the section, and the older form of Housekeeping — a template with
  a `Rhythm:` line.

Then name the case the rest of the interview follows:

| The tracker file | Case |
| --- | --- |
| has the section with **Search**, **Done**, **Merge requests** and **Candidate** | **Complete** — tell the human the target is onboarded and end the interview here |
| has the section, a required operation is missing | **Incomplete** — the tracker and every bullet present are on record |
| has no section, or does not exist | **New** |

Step 1 is done when each of the five is noted and the case is named.

## 2. Ask

Open with one sentence saying what happens, for example "This repository is not set up for the skill suite
yet. I have a few questions about where your tickets live, then I write one file." — or, for
**Incomplete**, "The skill suite's section in your tracker file lacks **Candidate**, how its tickets are marked.
I'll add it."

Then say in plain prose what Explore found and which questions remain — both sentences are messages in
the conversation, posted before the first question. Ask the questions one at a time: a title,
two to four concrete options, one recommendation drawn from Explore — a single-question call of the
environment's multiple-choice question tool (see Decision points in `SKILL.md`) where the agent has one,
the same content as numbered prose in the last message otherwise — and wait for the answer before
the next. In an autonomous run each recommendation is taken as the answer, and a question that has none
stays open.

**Where do the tickets live?** On record in the **Incomplete** case, and when the tracker file's title is
`# Issue tracker: GitHub`, `GitLab` or `Local Markdown`.

- **GitHub** / **GitLab** — offered when Explore matched that forge.
- **<Name>, as `<the tracker file>` describes it** — offered when the tracker file describes
  another tracker.
- **Another tracker, described here** — offered when there is no tracker file: the human names it and how
  an agent creates, reads, comments on and closes a ticket there.
- **Local Markdown** — always offered: tickets as files inside this repository. An existing tracker file
  stays as it is; only the skill suite's tickets are local.

Recommendation, first match: the described tracker; another tracker described here, when Explore found
signs of one; the matched forge, worded with the reachability finding; Local Markdown.

**Where do merge requests live?** On record when Explore matched a forge (that forge) or found no `origin`
(none). Asked only for another host: the human names the forge and the tool that reaches it, or chooses
"none — the prepared branch is handed to me".

**How do the operations work there?** GitHub, GitLab and Local Markdown take their template, and this
question is answered. For any other tracker, go through **Search**, **Done**, **Candidate**, **Linked merge request**,
**Claim** and **Blocked by**, in that order. An operation the tracker file or
the repository's own docs already answer is on record. Each remaining one is one question, its
recommendation drawn from what those files say about the tracker; for an optional operation "not
available" is an answer, and its bullet is left out. In the **Incomplete** case a missing **Candidate** is taken
from the tracker's template where there is one, and asked otherwise.

**Which marks does the target already use?** Asked only when Explore found one, and only about those:

- a mark for refactoring work → proposed as **Candidate**, in place of the template's label; one for priority → as
  **Priority**;
- an `.out-of-scope/` folder → proposed as **Rejected**, in place of the template's bullet.

**How does CI run, and how is a ref checked?** Asked only on a hint in the repository, and only about it:

- a CI configuration whose merge-request jobs start only by hand (GitHub: `workflow_dispatch` alone; GitLab:
  `when: manual`), or an instruction file saying agents never start it → **CI**, recommended `started by hand`;
- a command that takes a ref and runs the project's checks in isolation — a script, a make target, a Composer
  script → **Check a ref**, recommended that command.

Recommendation: take what is in use. A mark Explore did not find is left out without a question, and so is
**Housekeeping**, which step 5 proposes on its own. **Ready after plan** and **Tooling Pack** are never asked about either; the closing "Left out" line names it, and a human who keeps a Pack of their own adds the bullet.

Step 2 is done when every operation in the reference is in one of four states: answered, on record, taken
from a template, or left out with its fallback noted.

## 3. Check

Run **Search** once, exactly as its bullet would be written, with any word. The tracker answering counts,
with zero hits too; on Local Markdown that includes `grep` ending without a match and a tickets folder
that does not exist yet. Where **Merge requests** names a tool, list one merge request with it
(`gh pr list --limit 1`, `glab mr list --per-page 1`).

A command that fails → look for a variant that answers, for example from the installed tool's own `--help`,
and run it. Then show the human the error and ask, the way step 2 asks: **the variant that answered**
(recommended, when one was found), **a corrected bullet** from the human (checked the same way), or **keep it
as written** (it goes into the summary and the report as "not verified").

- Autonomous run → a variant that answered is taken. Without one, the operation counts as unanswered,
  which step 4 handles.

**The tickets to mark.** Only in the **Incomplete** case, where the section had no **Candidate**: find the open tickets the worklist
found by their subject before the mark was required: run the parser without a seed (`tooling-parser.md`), run
**Search** with each Stage's Name and each Name of `worklist.md`, *Dropped Stages*, narrowed to the open tickets,
and keep each hit that matches a Stage as `worklist.md`, step 1, says — whoever wrote it — and each open ticket
such a hit names as its blocker. Closed tickets are not looked for. A target with no section at all has never run
the suite, so it has no tickets to mark, and none are looked for.

Step 3 is done when each command answered, or each failure has one of the three answers or none, and the tickets
to mark are found where the paragraph above asks for them.

## 4. Summarize

A **decision point**. Post this summary as a message of its own, with the section as it would be written
below it, before the question is asked:

> Tracker: <GitHub | GitLab | Local Markdown | the name given>.
> <Pull requests | Merge requests>: <the forge and its tool | none — you land the prepared branch>.
> Operations: <one line per bullet, each with its source: template, read from `<file>`, your answer, or
> already recorded>.
> Checked: <each command of step 3 — answered, answered after a correction, or not verified with its
> error>.
> Left out: <each absent optional operation and what the skill suite does without it>.
> Removed: <**Bookkeeping**, **Filed date**, **Comment author and time** — only where an existing section carries them>.
> File: `<the tracker file>`, <created | section appended | section completed>.
> Mark: <the mark to create, if any; where **Candidate** is new to the section, the open tickets to be marked, found in step 3>.

Options: **write it** (recommended), **change an answer** (back to that question, through step 3 again
when it touches **Search** or **Merge requests**, then this summary again), **stop** (nothing is written).

- Autonomous run → the recommendation is taken when every required operation has an answer. A required
  operation without one ends the interview with a report naming the open question, and nothing is written.
- Nobody answers, here or at a question of step 2 or 3, and the run is not autonomous → the interview ends with
  this summary as its report, and nothing is written.

Step 4 is done when one of the three options is chosen, or the interview has ended.

## 5. Housekeeping

A second **decision point**, reached in the **New** case when step 4 chose **write it** and Explore found no
**Housekeeping** bullet and no older form of Housekeeping; otherwise the step is skipped, and Track choice proposes the setup, or
the move to the list, later. `../../continuous-housekeeping/references/housekeeping-setup.md` holds what this step
uses: read the target as its step 2 says, with the tracker just answered for how a ticket is created and listed;
lay the decision point out as its step 3, with the same findings and options. Its fulfilled Tools are judged from
the target's files, as `track-scan.md`, *Judge by Purpose*, says, and none is proposed or filed. No secret scan runs
here: the first Housekeeping call scans the whole history.

- Autonomous run → **set it up as laid out** is taken; the line in the instruction file is written only where a human
  agreed, as the setup says.
- Declined, or nobody answers → the tracker file is written without Housekeeping; Track choice proposes it later.

Step 5 is done when the answer is taken, or the step is skipped.

## 6. Write

The tracker file, and Housekeeping's parts where step 5 agreed to them; say one status line for each file written. In every case the
**Merge requests** bullet states the forge Explore read from the remote.

| Situation | What is written |
| --- | --- |
| No file, GitHub or GitLab | The title (`# Issue tracker: GitHub` / `GitLab`), one sentence naming the remote, and that template's section |
| No file, Local Markdown | The content of `local-issue-tracker-template.md` |
| No file, a tracker described here | The title (`# Issue tracker: <Name>`), a `## Conventions` list from what the human said about creating, reading, commenting on and closing a ticket, and the section built from the answers |
| File without the section | The section, appended; the rest of the file stays as it is |
| **Incomplete** | The missing required bullets, placed in the reference's order; the **Bookkeeping**, **Filed date** and **Comment author and time** bullets removed; every other bullet left as written |

**The mark.** Two writes beside the file, both in an autonomous run as well: where the **Candidate** bullet says to
create its mark once, create it; then set it on each ticket step 3 found to mark. The report names the mark created
and every ticket marked.

**Housekeeping.** Where step 5 agreed: the list at its path, the **Housekeeping** bullet in the section in the
reference's order, and the line in the instruction file where a human agreed to it; then create the Housekeeping
ticket as the bullet says, in an autonomous run as well. No branch and no merge request: they stay in the working
tree beside the tracker file, to be committed with it.

Read the file back. Step 6 is done when the section carries **Search**, **Done**, **Merge requests** and
**Candidate** exactly as the summary showed them, and none of **Bookkeeping**, **Filed date** and **Comment author
and time**, the mark is set where the paragraph above asks for it, and the list, the bullet and the ticket exist
where step 5 agreed to them.

## 7. Report

Tell the human, in plain prose:

- **What was written** — the file, and whether it was created, extended or completed; what was already
  there and left alone; the mark created and the tickets marked.
- **Housekeeping** — set up: the list, the ticket created, and whether the line in the instruction file was
  written; or left out, and that Track choice proposes it later.
- **Commit it.** The tracker file is shared like code, and so are the list and the instruction file. They are left
  uncommitted in the working tree for the human to commit.
- **What the skill suite does without** each operation that was left out, one line each.
- **Not verified** — each command of step 3 that failed and was kept as written, with its error.
- **Taken as recommended, not confirmed by you** — in an autonomous run, every answer that was a
  recommendation.

The interview ends with this report, and step 7 is done when every bullet that applies is in it. The run
ends here: the report says the onboarding is complete, names the changes in the working tree
(`git status --porcelain`) and recommends committing them and calling the skill again. It offers no
choice about the working tree and does not go on.
