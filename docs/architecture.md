# Architecture

How the suite is put together, for someone who wants to understand or extend it. For steering a run as a user, see the [run playbook](playbooks/run.md); for the vocabulary, [glossary](../skills/continuous-refactoring-run/references/glossary.md).

## Three skills, everything else a reference

```
/continuous-refactoring                ← the Driver: rounds of a run, its review and rework, a cadence between them
   └── references/
         └── merging

/continuous-refactoring-run            ← one run: from the open tickets to an opened merge request
   └── references/
         ├── onboarding, the operations and their templates
         ├── worklist, reconcile, Track choice
         ├── scanning a tooling Track, filing tickets, selection, rejections
         ├── the Investigation Track, the signals, the search for structural candidates
         ├── design point, implement point, review, opening the merge request
         └── the tooling tree: its parser, the model, the Packs, one file per tool

/continuous-housekeeping               ← the Housekeeping Track alone, no Track choice
   └── references/
         ├── the Housekeeping Track
         └── setting Housekeeping up
```

- **`continuous-refactoring`** is the Driver. It holds no step of a run: each run happens in a subagent through `continuous-refactoring-run`, and a second subagent reviews its merge request. It keeps no state, so a later call simply starts again from the tracker.
- **`continuous-refactoring-run`** holds the run: how the call is read, the rules of a decision point, the ten steps, and how a run ends. Each step points to the reference that carries its detail, so a run loads only what it reaches. A call for a Pack of the project's own leaves the chain after step 1, builds that Pack and ends with its merge request.
- **`continuous-housekeeping`** is a second entry point for one Track. It needs no Track choice, which is what makes it fit for a schedule. A run of `continuous-refactoring-run` that chooses Housekeeping reads the same Housekeeping reference, so there is one description of the process.

A human or a schedule starts the Driver. A run and Housekeeping may also be called by an agent, a subagent included. A step that only reads and judges — the fulfilment judgements of a scan, the exploration for structural candidates, a review — may be handed to a subagent together with its reference, so its reasoning stays out of the main conversation. A subagent asks nothing and writes nothing; every decision point stays in the conversation with you.

## One run, step by step

| Step | What happens | Ends when |
|---|---|---|
| 1 Ready | No Git repository ends the run, and so does a tracker file named outside the repository. A tracker file without the suite's section, or with a required operation missing, leads into the onboarding interview. | the section carries the four required operations |
| 2 Worklist | The open tickets are searched, each sorted into a Track and given a state: needs base update, in review, blocked, waiting, workable. Then which tool sets and tools apply to the project, and the lowest runtime it allows, are judged once for the whole run. A ticket named in the call is the worklist alone, and nothing is judged here | every ticket found has both, and what applies is judged |
| 3 Reconcile | Merge requests that were merged or closed since, and declined work whose stated blocker is now met, are laid out with what follows. With a ticket named in the call, only that ticket's merge request | every finding is acted on or left as decided |
| 4 Track choice | A merge request of the suite that the forge reports blocked comes first: the run brings it onto the default branch and ends with it. Otherwise one Track is recommended in the fixed order; the run may end here | a Track is named, or the base update is done |
| 5 Scan | Only for a tooling Track with no workable ticket and a tool never dealt with, or when the call asks: each tool is judged against the project, the tree is ordered | every tool is fulfilled, declined, proposed, or named as out of reach |
| 6 File tickets | The scan's proposals become tickets, after a search for existing ones | each proposal has a ticket or was left by decision |
| 7 Select | The first workable ticket in the Track's order; its tool is judged once more | one ticket that still needs its work is handed on |
| 8 Design | A plan is written onto the ticket | the ticket carries an implementable plan |
| 9 Implement | The plan is built on a branch of its own | the branch's checks are green |
| 10 Merge request | The branch is pushed and the merge request opened as a draft; a run alone marks it ready once CI is green, under the Driver its review does | it is open, or the branch is handed to you |

Housekeeping and Investigation replace steps 5 to 7 with their own way to a ticket; from the design point on Investigation rejoins the chain, and Housekeeping delivers through the same merge-request step.

### Decision points and the two modes

Every write to your tracker, your forge or your files follows from a **decision point**: findings, options, one recommendation. Your call counts as one for what it states: a ticket you name is chosen, and the suite assigns it to itself. So does a plan already on the ticket that still stands: the suite builds it. Everything else before the first decision point only reads; a bug found on the way is filed without one.

- **Interactive**, the default: the suite asks and waits.
- **Autonomous**, said in the call or mid-run: the suite takes its recommendation and says so in a sentence.

Autonomous is the same chain with the recommendation taken, so there is one path to maintain and nothing to configure. The mode is never stored. An interactive run that nobody answers ends at that decision point; its report is the decision point itself, and nothing was written. One write waits for a human in every mode: a change to the project's `AGENTS.md`.

### The project's own skills first

At the design point and at the implement point the suite looks at the skills on offer in the conversation and at what the project's `AGENTS.md` says about planning and implementing. It recommends what `AGENTS.md` names, else a fitting skill of the project, else a fitting skill from elsewhere, and only then its own procedure. The choice is a decision point and is made again on every run, so installing a skill tomorrow changes the recommendation tomorrow. An autonomous run uses the suite's own procedures. A skill that only you can call is not on offer to an agent; for that, a run lets you take the planning — and, once the plan is on the ticket, the implementation — into a session of your own, and ends there. A later run picks the ticket up from the plan, the branch or the merge request it finds.

The suite expects two things back: from planning, a ticket that carries an implementable plan; from implementing, a branch whose checks are green. It opens the merge request itself unless one is already open, so a run ends the same way whoever built the change. A decision worth recording becomes an ADR on the same branch — only where the project's domain docs say where ADRs are kept.

### What the suite reports

One sentence when a step starts and one with its result; one line per write, as it happens, naming the thing and where it lives. A run closes with two lines: **Status** — what it did and where it ended — and **Next** — what you can do now. A claim that something is open, fixed or green is read from the forge after the last push.

## No state of its own

| What | Where it is found |
|---|---|
| Work to do | open tickets, found by searching the tracker |
| A ticket's Track | the tool or subject its title and text name |
| What blocks a ticket | the tracker's own blocking mechanism, or a `Blocked by:` sentence in the ticket |
| Work in review | the ticket's merge request, found through the tracker's link or by searching the forge |
| A ticket waiting for your answer | an open question on it has no answer after it — a comment that is neither the suite's plan nor another open question |
| Declined work | a closed ticket or a file with the reason, where the project's operations say |
| Housekeeping: what is due, what is in review or turned down, how far the secret scan has reached | the Housekeeping list's checks, the merge requests that carry its hidden line, the Housekeeping ticket |
| Focus areas, refactoring goal | two lines in `AGENTS.md`/`CLAUDE.md`, written by you only |
| Domain language, decisions | the project's own glossary and ADRs |

A ticket the suite files names its subject in plain words — the tool's name — in title and text, so that a later search finds it. There is no hidden marker and no fixed title. Before filing, the suite searches for an existing ticket on the subject, open or closed, and continues on yours instead of filing a duplicate.

### Tracker and forge

The suite never asks which tracker a project uses. It reads named operations from the `## Refactoring operations` section of the tracker file: the file the project's `AGENTS.md` names for its issue tracker, else the one its `CLAUDE.md` names, else `docs/agents/issue-tracker.md`. Four are required: how tickets are searched, how a finished one is recognised, where merge requests live, and how the suite's own tickets are marked. The others are optional — how priority tickets are marked, how a merge request and its ticket refer to each other, how a ticket is assigned, how it is marked ready once the suite has posted its plan, how declined work is recorded, how a ticket states what blocks it, where the Housekeeping list lives, where the BC promise is written, how CI runs where it does not start by itself, how a ref is checked in isolation, and where a Pack of the project's own lives. A project whose tracker lacks one leaves it out and the suite takes the plainer route; for some of them it proposes an answer at the moment it is first needed and writes it into the section.

The tracker and the **forge** — the system that hosts the repository and its merge requests — are two things. They are the same system on a GitHub or GitLab project, and different ones where tickets live in Redmine and the code on GitLab. Onboarding writes the section: from a template for GitHub, GitLab and local Markdown files, from your answers for anything else.

Where tickets are files in the repository, the suite's writes to them travel on the branch of the work they belong to, inside its commits, and reach the default branch when it is merged; a run that changes no code commits them once on the default branch. No file names a commit of the branch it lies on: every commit would move the tip it names.

## The tooling tree

Safety Net and Guardrails work through the **tooling tree**: the tools a project can adopt, described as **Roles** (what a tool is for: static analysis, code style, testing …) filled by **Tools** (PHPStan, Psalm, PHP CS Fixer …) that have **Stages** — one degree of a tool, such as a PHPStan level, and the unit a ticket is filed for. Tools come in **Packs** with a condition under which they apply: every project, a project with PHP code, a PHP project that uses Twig, one with JavaScript of its own, a Pack of the project's own ([tooling-model.md](../skills/continuous-refactoring-run/references/tooling-model.md) holds the rules). A Stage requires others first (a Stage, a Role, or one of several alternatives) and may wait until others are decided — fulfilled or declined.

- **Fulfilment is judged, not detected.** Each Stage has a Fulfilment check, each Role a Purpose; an agent judges whether the project already serves the Purpose — so a tool set up by hand, or an equivalent under another name, counts. There is no list of dependency names. A Role another tool already fills takes the place of the recommended one: a project on Psalm is not offered PHPStan. A few tools are *on request*: never set up unasked, worked like any other once asked for. Such a tool may name an *Opener*, the situation in which it would have paid off; a plan that meets it notes it, and the next scan files a ticket that asks the human, once.
- **The parser only does graph logic.** `tooling_tree.py` is handed which Packs apply, which Stages are fulfilled, which Roles, Tools or Stages were declined and the runtime the project allows, and answers what that means: the Stages per Track, their order, what holds each one back, which Stages a rejection closes, and which declined one can come back because its runtime version is now reached. It reads the Packs and the project's tracker file, whose path the agent hands in because finding it means reading prose, and keeps no file.
- **Safety Net has a gate, and it is computed.** Safety Net is fulfilled when every one of its Stages is fulfilled or closed by a rejection; that answer decides whether an autonomous run stops at Safety Net, and Guardrails Stages wait for it.
- **A project may add a Pack of its own.** A **Tooling Pack** bullet in its tracker file names a directory with a `pack.json` (and a `roles.json` if it adds Roles). The parser reads it after the suite's Packs and refuses a slug the suite already has; a Pack names a scope so tools for different languages do not take each other's place.
- **The Packs are drawn for humans, not read by the run.** [docs/tooling/](tooling/README.md) holds, generated from the Packs, a table of Roles and one page per Pack with its Tools, Stages and a diagram of what requires what. The generator writes the Packs' JSON in one fixed form too, and the validator fails on a Pack, a Role or a page that is out of date, so the pages cannot drift. They are not shipped with the skills.
- **A tooling merge request is small and factual:** one Stage, and its own Fulfilment check says when it is done.

The parser and the Packs ship together inside `continuous-refactoring-run`, so a copied or symlinked skill is complete.

## Self-containment

The suite works in a project with none of the engineering skills installed: planning, test-first implementation (a test that holds today's behaviour comes before any restructuring) and review each have a procedure of the suite's own, used when the project offers nothing fitting. Likewise, a missing forge or remote is no error: the branch is prepared, named in a comment on its ticket, and handed to you.

## Rules and principles

What binds a run without exception is short and checkable. What helps judgement — when a migration needs the old and new side by side, whether a change makes the code easier to follow — is a principle: the suite weighs it, names it in the plan and may depart from it with a reason.

## Where things live in this repo

- `skills/<skill>/SKILL.md` — the skill itself, kept short; detail lives in `skills/<skill>/references/`.
- Anything a skill needs at runtime lives under its own `references/`. `docs/` (playbooks, this file) is for humans and never ships with the skills.
- `fixtures/` and `scripts/` — sample projects to try the suite against, the tests of the tooling-tree parser, and the skill-validation checks ([fixtures/README.md](../fixtures/README.md), [CONTRIBUTING.md](../CONTRIBUTING.md)).
