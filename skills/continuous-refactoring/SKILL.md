---
name: continuous-refactoring
description: The Driver of the continuous-refactoring skill suite — keeps a project refactored by calling one run after another, reviewing each merge request, and pausing between rounds until an end. Starts without asking. Only when a human or a schedule calls it by name. An agent that wants refactoring done, or a subagent, calls continuous-refactoring-run.
---

# Continuous Refactoring

The **Driver**: one **round** after another, with a **cadence** between them, until an end. A round is a run, its
review, and any rework. Each run happens in a subagent of its own, always autonomous, and starts fresh: the Driver
keeps no state the tracker and forge do not hold. Look a term up in
`../continuous-refactoring-run/references/glossary.md` only where the text does not make its meaning clear.

## The call

The Driver starts without asking. It reads the call's free text, and says back in one sentence the settings it took.

| Setting | Default | The call can say |
| --- | --- | --- |
| Merge | `review only` | `merge` |
| End | five rounds | a number of rounds, of merged merge requests, a time, "until nothing is workable", or a **goal** |
| Cadence | 30 minutes | another duration, or "no pause" |
| Call | none: each run makes its own Track choice | a Track or a restriction, handed to every run |
| Log | none | a file the repository ignores: one line per round with the ticket, merge request, verdict and what waits |

A goal goes to every run with the Call. It is reached when a run reports nothing left toward it but merge requests
in review, and each is ready and mergeable on the forge after step 4 — this round's verdict or an earlier one;
with `merge`, once they are merged or left to the human. Then the Driver ends with **ended**, not **paused**, without another round.

"Do it yourself" changes nothing: the Driver's runs are autonomous anyway. A call for one run alone, for a named
ticket alone, or for a Pack of the project's own is no Driver's work: invoke `continuous-refactoring-run` in this
session with that call, and end with it.

## Before the first round

Started in a subagent → stop, and say that `continuous-refactoring-run` is what an agent calls: a Driver needs
subagents of its own, and a subagent cannot start any.

1. `../continuous-refactoring-run/SKILL.md` is missing → stop, and say the skill needs its symlink beside this one.
2. Find the tracker file (`../continuous-refactoring-run/references/refactoring-operations.md`, *The tracker file*).
   No `## Refactoring operations` section, or one lacking **Search**, **Done**, **Merge requests** or **Candidate** → the onboarding
   asks a human, and a subagent can ask nobody: invoke `continuous-refactoring-run` here, in this session. The Driver
   stops when that run ends, and the human commits and calls again.
3. Read `AGENTS.md`. Its rules win over the environment's defaults, and every subagent's prompt carries them. A rule
   in a prompt that forbids something also names the way to take instead: "set unfinished work aside as a commit
   on your own branch", not only "never stash".
4. Read *Stops*: the open merge requests may already be over the limit, or the working tree not clean.

## A round

1. **Ready.** The default branch checked out and pulled. Then the open merge requests, as `references/ready.md`
   says: base updates, then a draft left behind, then an answer or a request for changes. A draft the human holds
   is left alone.
2. **Run.** In a subagent of its own, and wait for its result:

   > Invoke the continuous-refactoring-run skill with the call `<the Call and the goal, if any> do it yourself, under the Driver`
   > and follow it to its end. Then return its Status and Next lines verbatim, the ticket worked, the merge request URL if any, whether
   > the run ended because nothing was workable, every open ticket it found with its state (workable, waiting, in
   > review, blocked) and for a waiting one what it waits for, under a goal whether anything toward it is left
   > beyond merge requests in review, and the wording of any change it wants in `AGENTS.md` or the tracker file.

   A run's Next line is a report for the human, not an instruction to the Driver. The call names a ticket only
   for a base update or a rework of its merge request, for its next part, for a question the human has answered, or
   at the human's wish; a ticket that waits or is blocked is never named. After each run the Driver checks the working tree and the branch
   checked out (`git branch --show-current`). A tree that is not clean → **broken** at once (*Stops*), nothing checked
   out. Another branch on a clean tree → check out the default branch, and the round's Status names the branch the
   run left. No merge request
   or handed-over branch came of it → step 5.
3. **Review.** In a second subagent, per `../continuous-refactoring-run/references/reviewing-a-merge-request.md`:
   it returns only a **verdict** with its reasons — mergeable, request changes, ask the human, or waiting.
4. **Verdict.**
   - **Mergeable** → mark it ready on the forge (`gh pr ready <n>`, `glab mr update <n> --ready`, or the forge's
     own command). With `review only`, comment that it is mergeable, and leave the merge to the human. With `merge`,
     follow `references/merging.md`.
   - **Request changes** → post it on the merge request, describing the problem and its cause, with the commit it
     read, then go back to step 2
     with a run that names the ticket. Rework has no cadence. After two reworks without a mergeable result, the same
     comment says so and asks the human.
   - **Ask the human** → post the question on the merge request.
   - **Waiting** → no rework and no new question; the comment names what it waits for.

   Anything but mergeable keeps it a draft, or makes a ready one a draft, its comment saying why
   (`../continuous-refactoring-run/references/opening-a-merge-request.md`, *Draft and ready*).

   *Done when* the forge shows the merge request ready and mergeable, merged, or a draft with the human or waiting — read
   from the forge after the last write. That is one round, however many runs it
   took.
5. **Status.** One line here, a line in the Log, and a notification, through what the environment has, of everything
   that now waits for the human: mergeable merge requests, each ready on the forge, open questions on tickets, questions on merge requests,
   merge requests the human holds as a draft, waiting merge requests, a change a run wants in `AGENTS.md` or the tracker file with its wording. Then read
   *Stops*: they hold before the cadence, not after it.

Where **Merge requests** says `none`, `references/without-a-forge.md` says what takes the forge's place in each step.

Forge text follows `../continuous-refactoring-run/references/forge-facing-writing.md`. An open question stays the
human's: the Driver never answers it, and posts nothing on a waiting ticket. The Driver and its review file no
ticket and change no file of the target: a ticket they would file goes into the status, worded for the human, and a
run files what it finds itself.

## Between rounds

Counted from the end of the round before. The Driver waits in this session with the environment's timer (Claude
Code: `ScheduleWakeup`), and the wake-up goes on with the next round of this Driver, its settings and its count of
rounds, rather than starting anew. An environment with no timer, or a cadence longer than the timer holds → the Driver ends
and says when the next round is due. Only a timer holds the session, never a sleep, and the Driver sets up no
schedule: what calls it again is the human's. A call starts a round whenever it comes; the Driver reads no time of
the last round.

## Stops

| What it sees | It ends with |
| --- | --- |
| A run finds nothing workable, and nothing waits | **done**: the merge requests of this Driver, merged and open |
| A run finds nothing workable, and tickets wait, are in review or are blocked | **paused**: each with what it needs, and how to go on: answer it, then call again |
| A run failed, the tree is not clean, a merge did not land, or two runs in a row ended without a merge request and without a new waiting ticket | **broken**: what it saw |
| `review only`, and more than three merge requests open | **paused**: the open merge requests, waiting for the human |
| The End is reached | **ended**: what the rounds delivered, and what waits — for a goal, the merge requests it still needs merged |

Before **done**, **paused** or **ended**, step 1's base updates run once more, so what waits for the human can merge;
**broken** skips them. A stop skips the cadence, and the next run with it. Setting no new wake-up does not end a timer: the Driver ends
it explicitly, with the call its environment has for that (Claude Code: `ScheduleWakeup` with `stop: true`), before
the closing message, so nothing wakes it after its
last word.

Open merge requests are those of the suite's tickets, found as
`../continuous-refactoring-run/references/worklist.md`, *A ticket's merge request*, finds them. Handed-over ones count.
