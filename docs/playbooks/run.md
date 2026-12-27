# Playbook: A Run

The playbook for humans. The skills do the work; this document explains how you steer a run — what you can say in the call, what you decide along the way, and how a run ends.

## What a run is

One call of `/continuous-refactoring-run` is one **run**; [`/continuous-refactoring`](driver.md) calls them one after another for you. It leads from your project's open refactoring tickets to one opened merge request:

```
reconcile → choose a Track → scan (only when needed) → file tickets → select a ticket → design → implement → merge request
```

A run ends when the merge request is open. More work is another call, not a longer run — so a weekly rhythm and a spontaneous call both work, and they run the same chain.

The suite keeps nothing between runs. Each one searches your tracker and your forge afresh: what is open, what is in review, what was merged, what you declined. If you closed a ticket by hand, merged something outside the suite or set a tool up yourself, the next run simply finds it that way.

On a project the suite has not seen, the run begins with a short **onboarding**: where your tickets live and how a few operations work there. The answer is written as one section into your tracker file, `docs/agents/issue-tracker.md` unless your `AGENTS.md` or `CLAUDE.md` names another; commit that file. The run ends there: it reports the onboarding as complete, points out the changes in your working tree and recommends committing them and calling the skill again. Before it writes, it proposes setting Housekeeping up as well — its list, its ticket for ideas, a line for your `AGENTS.md` — which you may decline. One of the operations is the mark the suite's tickets carry — on GitHub and GitLab the label `refactoring`, unless you use a label of your own. A project onboarded before the mark was required is asked for it once: the run adds it, marks the open tickets the suite worked so far, and ends the same way.

The onboarding also asks whether your project promises stability to code outside it — your package's users, your application's addons — and where that promise is written. A project onboarded before this question existed is asked once at the start of its next run, and the run goes on. The answer decides whether the suite may delete an old API it replaced, or must keep it and mark it deprecated the way your promise says.

## The call

Say what you want in your own words after the command. The suite says back in one sentence what it understood.

| You say | What it does |
|---|---|
| nothing | an interactive run over everything |
| "do it yourself", "without asking" | an **autonomous** run: every decision takes the suite's own recommendation |
| a Track — "work on Guardrails" | that Track, whatever the suite would have recommended; the run ends when that Track has nothing to work on |
| a ticket — "ticket 42" | exactly that ticket: the run looks at no other ticket, reconcile included, and ends if it turns out not to need work |
| a restriction — "only the Rector tools" | scan, filing and selection stay within it |
| a goal — "until PHP 7.4 to 8.5 is supported" | like a restriction to what leads there; where no open ticket leads further, the run files the next step as a ticket and works it, and once only merge requests in review are left, it ends and says so |
| "scan again" | the Track is scanned although it was scanned before |
| a Pack of your own — "a Pack of its own for Deptrac" | no worklist and no Track choice: the suite builds the [Pack](own-tool.md), checks it, and ends with one merge request |
| a tool on request — "set up Semgrep" | that tool is scanned and proposed, though the suite never offers it unasked; "scan including the tools on request" judges all of them |

These combine: "do Guardrails yourself, only the security tools".

## Decision points

At each link of the chain the suite lays out three things: what it **found**, the **options**, and the one it **recommends**, with the reason in a few words. Nothing is written to your tracker, your forge or your repository that did not follow from one.

- In an **interactive** run you answer. "Yes" takes the recommendation.
- Say "carry on yourself from here" at any point and the run is autonomous from the next decision on. That is the way to attend only the decisions you care about.
- In an **autonomous** run the suite still writes down what it found at each decision, then names the recommendation it took. Nothing is asked, but the conversation reads the same as an interactive run — so you can see afterwards why it went the way it did.
- If a run was started without the autonomous hint and nobody answers, it ends at that decision point. What you find afterwards is the report — findings, options, recommendation — and nothing was written. An unattended call is therefore safe by default; say "do it yourself" in the call to let it work.

One change always waits for you, in an autonomous run too: an edit to your project's `AGENTS.md`.

## What you decide in a run

| Decision point | What is laid out | Recommended |
|---|---|---|
| Onboarding (only when the tracker section is missing or incomplete) | the tracker, where merge requests live, each operation and where its answer came from, and whether its search and merge-request commands answered | write the section |
| Housekeeping at onboarding (a project new to the suite, Housekeeping not set up) | the list in full with its path, the Housekeeping ticket, the line for your `AGENTS.md` | set it up, left in your working tree beside the tracker file |
| Reconcile | merge requests of open tickets that were merged or closed, and declined work whose blocker is now met | close the ticket of a merged one, or name it and keep it open where it delivered only a part; record a rejection where the comments say the change is not wanted; keep the ticket where they name a defect; ask you where a merge request was closed without a reason |
| Track choice | per Track how many tickets are workable, in review, blocked, waiting | the first Track in the fixed order with something to work on ([Track playbook](tracks.md)) |
| File tickets (after a scan) | one proposal per tool that is neither in place nor declined, blocked ones included up to two steps ahead, each with existing tickets on the subject; a tool found in place with no ticket gets one closed at once as done | file them all, each with its open question on the ticket where one is left; you may file some, none, or decline a tool for good |
| Select | tickets whose tool turned out to be in place already, tickets that cannot be worked and why, the rest in order | close the first group with a note, work the first of the rest |
| Who plans, who implements | the skills your project offers for it | your project's own; the suite's procedure only as a fallback, and first for a ticket worked in parts, since it knows how a part is cut. Autonomous, the suite plans unless your call names a skill |
| The plan | the plan in full: what changes, the slices, the commands that show it is done, and for a structural ticket the test that holds today's behaviour first | post it on the ticket; where your tracker section says how a ticket is marked ready for implementation, the suite does that right after, unless an open question follows |
| Comments on an open merge request (only when you name a ticket in review) | each comment with what the suite makes of it: fix, dismiss, ask | go on as sorted; a person's comment is never dismissed by the suite, and a bot's comment about security, data or permissions is asked, not dismissed |
| The merge request | branch, commits, the checks that ran, title and description | push and open it |
| The review of a run alone | the verdict on the opened merge request and its reasons | follow it — mark it ready, rework once, or leave it a draft — or mark it ready all the same |

A decision point with nothing to decide is one sentence instead of a question.

## Tickets that wait for you

Two findings at the design point stop a run instead of guessing:

- **A decision that is hard to reverse and a real trade-off.** In an interactive run you are asked. An autonomous run plans with a default, leaves the question on the ticket as a comment that opens with `Open question`, and ends.
- **The work cannot be done without changing behaviour.** A refactoring keeps what the application does. The suite leaves that finding on the ticket as an open question: decline it as refactoring, or turn it into feature work. An autonomous run never declines a ticket by its own judgement.

A third thing leaves a ticket waiting: **a fix that does not hold** at the implementation. When the same failing check or review finding comes back after two attempts, the suite stops, keeps the branch to itself without pushing it, and leaves the account on the ticket in the same way.

A ticket waits until that comment is answered. **Answer by commenting on the ticket** — any newer comment that is not another plan or question of the suite ends the wait, whoever wrote it, and the next run reads it: it lets the plan stand, plans again with the way you named, records your decline, or asks once more. There is no label to set or remove.

## How a run ends

- **A merge request is open** — review and merge it. A run alone has it reviewed once more in a subagent of its own, as a person would see it on the forge, after CI: it marks it ready on a mergeable verdict, reworks it once when the review asks for changes, corrects a wrong sentence in a description or a ticket without counting that as the rework, and otherwise leaves it a draft with a comment saying why. In an interactive run you may follow the verdict or overrule it. Under the Driver it stays a draft until the Driver's review passes it.
- **A merge request waits for another ticket** — its CI failed for a cause outside its ticket, and the run filed a ticket for that cause. Once that one is merged, the waiting merge request is brought onto the default branch and goes on.
- **A branch was handed to you** — there is no forge, or you chose to push yourself. Its name is in a comment on the ticket. Without a forge, a run alone reviews the branch first and names its verdict in the report. Where your tickets are files in the repository, that comment and the ticket's done mark are the branch's last commit: merging the branch finishes the ticket, and until then a later run sees it in review.
- **A merge request was brought up to date** — it could no longer merge; the run updated it and ended. Where a conflict needs your decision, the merge request asks.
- **An open question** is on the ticket — answer there.
- **Nothing is workable** — every open ticket is in review, blocked or waiting.
- **"Safety Net is unfinished"** — an autonomous run found nothing workable in Safety Net while Safety Net is unfinished. The report lists the Safety Net's tickets alone: in review with their merge requests, blocked and waiting with their reasons. Merge or answer them, or name another Track.
- **Nobody answered** a decision point of an interactive run.

Every run closes with two lines. **Status** opens with how many things wait for you — every merge request in review and every unanswered question of the suite the run came across, its own among them — or that none does, and says what happened and where it ended; **Next** says what you can do now, and for each thing that waits what the suite recommends and what happens if you do not answer. Where a claim could not be confirmed — CI still running, checks unreadable — the report says so.

## Running it regularly

The suite schedules nothing from outside. Point your own scheduler (a cron job, `/schedule`, `/loop`) at `/continuous-refactoring`, `/continuous-refactoring-run do it yourself` or `/continuous-housekeeping do it yourself`, as often as fits. Within a session the Driver waits its own cadence between rounds ([playbook](driver.md)).

Nothing limits how many merge requests a run leaves open. Called repeatedly, Safety Net ends at "every workable tool has a ticket and an open merge request" — from there the next step is yours: review and merge. Merge requests opened side by side may conflict with each other once one is merged. A run notices that before it picks new work: it brings the blocked merge request onto the default branch and ends with it, and asks you only where a conflict needs a decision ([known limitations](../known-limitations.md)).

## Steering what gets worked on

- **A priority mark.** Where your tracker section says how a ticket is marked as priority, a ticket so marked comes first within its Track.
- **Your own tickets.** A ticket you wrote is worked when it carries the mark your tracker section names for the suite's tickets, or when you name it in the call.
- **Focus areas and refactoring goal.** Two lines in your `AGENTS.md` — `Focus areas: order intake, billing` and `Refactoring goal: convert legacy procedural code to OOP` — say where an exploration looks first and which shape the code should move towards.
- **Declining.** Decline a tool at filing or selection and it is recorded with your reason, in the place your project names, and not proposed again. The tickets that depended on it are a decision point of their own.

## Common mistakes

- **Waiting for the suite to do more in one call.** A run ends at one merge request. Call again.
- **Starting an unattended run without saying so.** It ends at the first decision point, by design.
- **Answering an open question in the conversation of a later run.** Answer on the ticket; that is where the next run looks.
- **Expecting a scan on every run.** A Track is scanned once; after that its tickets are the record. Ask for a scan, or let Housekeeping's re-check find what changed.
- **Merging reviews into one score.** The suite's own review keeps two axes apart — does the change do what the plan says, and does it follow the project's standards — so a failure on one stays visible when the other is fine.
