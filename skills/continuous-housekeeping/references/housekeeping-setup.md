# Reference: setting Housekeeping up

Reached from `housekeeping-track.md`, step 1, and for steps 2 and 3 from the onboarding interview
(`onboarding-setup-interview.md`, step 5). It proposes the three parts of the mechanism — the **Housekeeping
list**, the **Housekeeping** operation, the **Housekeeping ticket** — and with them the line in the target's
instruction file, and writes what a decision point agreed to. A file named without a path lives in
`../../continuous-refactoring-run/references/`.

Decision points here are laid out as `../../continuous-refactoring-run/SKILL.md`, *Decision points*, says.

## 1. Is a setup already on its way?

Run **Search** over the open tickets with the word `Housekeeping`, and look at each hit's merge request
or branch (`worklist.md`, *A ticket's merge request*):

- **It is open and adds a Housekeeping list** → the mechanism waits for that merge: name the ticket and its merge
  request; there is nothing to work (`housekeeping-track.md`).
- **The hit is something else** — a ticket about introducing Housekeeping, say → name it among the findings of
  step 3 with a proposal for it: close it with a note pointing to this setup (the recommendation where the setup
  covers what it asks for), or leave it as it is.

*Done when* the search is read: a setup waits, or it does not.

## 2. Read the target

- **A file that exists** — one of the target's that already lists recurring maintenance tasks. Its tasks are
  proposed as entries of the list, each with a check and a cut.
- **The package managers** — told by their files: `composer.json`, `package.json`, and the lock files beside them.
  For each, its entries come from the **Housekeeping** field of its Tool (`tooling-parser.md` says where the
  `details` file is; PHP: Composer; JavaScript: npm). One no Pack knows gets entries built from its own audit and outdated
  commands, laid out for the human to confirm. Where the target commits no lock file, the package manager gets no
  updates entry, and its major entry widens the constraint instead of replacing it.
- **The Housekeeping lines** of the fulfilled tooling-tree Tools: each Tool's **Housekeeping** field, reworded for the
  list's reader, as an entry — also where it finds nothing to do today: its check decides on each run.
- **The instruction file** — `AGENTS.md`; where the target has only `CLAUDE.md`, that file; where it has neither, a
  new `AGENTS.md` that holds only the line.
- **How a ticket is created and listed**, from the tracker file (`refactoring-operations.md`, *The tracker
  file*).

*Done when* all five are known.

## 3. The decision point

- **Findings:** the list in full, word for word as it will be written, with its path; the **Housekeeping**
  bullet; the Housekeeping ticket; the line for the instruction file, and that the file is new where it is; a ticket step 1 found, with the proposal for
  it. Shortened, the human would agree to a text they have not read.
- **Options:** set it up as laid out (the recommendation); change the path, an entry or the limit,
  then this decision point again; set it up with the line in its asking form, or without it; not now.
- **The line in the instruction file** changes `AGENTS.md`, so a human is asked in every mode. Unanswered or
  declined, it is left out and the closing report says so.
- **Not now** → nothing is written, and there is nothing to work (`housekeeping-track.md`).

*Done when* the answer is taken.

## 4. Write

1. Create the Housekeeping ticket as the agreed bullet says. Report it.
2. Check out a branch per `implement-point.md`, step 2.
3. Commit the list together with the **Housekeeping** bullet in the tracker file's `## Refactoring operations`
   section.
4. Where a human agreed to it, commit the line in the instruction file by itself.
5. Follow `opening-a-merge-request.md`, handing in the branch and that it delivers a **part** of the Housekeeping
   ticket: the merge request names it without a closing reference.

The run ends there. A later run works the list once the setup is merged.

*Done when* the ticket exists and the merge request is open, or the branch is handed to the human.

## The list

Recommended path: `docs/refactoring/housekeeping.md`. Its entries are read by later runs and by the target's
humans, so each is worded as `forge-facing-writing.md` asks.

```markdown
# Housekeeping

Recurring maintenance for this project. Each run of the suite's Housekeeping checks every entry and works the
first one that has something to do, in one merge request. Ideas for a refactoring go on the open Housekeeping
ticket as comments.

Limit: 3 open Housekeeping merge requests

## Entries

- Security: <the audit command>. Check: it reports an advisory. Cut: one merge request for all of them.
- Updates: <the outdated command for patch and minor updates>. Check: it lists a package. Cut: one merge
  request for all of them.
- Major upgrades: <the outdated command for major updates>. Check: it lists a package. Cut: one merge request per
  package and major version.
- Re-check the project's quality tooling: is every tool set up so far still in place and running, and is there a
  further one to set up? File a ticket for each gap. Check: none, on every run with nothing else to do.
- <one entry per tool: what its Housekeeping line asks, its check, and its cut>

## Left out

- <a package or a version not to propose, and why>
```

An entry names what to do, its check — a command or a condition that shows there is something to do, or none —
and its cut. One with no check runs on every run.

## The Housekeeping bullet

```markdown
- **Housekeeping**: the list is `<path>`. The Housekeeping ticket is made with `<the tracker's command to create a ticket>`: a title that names Housekeeping and the date it was opened, a text that says the ticket collects refactoring ideas as comments, and the line `<!-- continuous-refactoring:housekeeping-ticket -->`. It carries no Candidate mark: runs find it through this bullet. The open one is listed with `<Search for the title's Housekeeping term, narrowed to the open tickets>`.
```

## The line in the instruction file

With the target's tracker file in place of `<the tracker file>`:

```markdown
**Refactoring ideas.** When you come across a possible refactoring while doing other work, post it as a comment on the open Housekeeping ticket (`<the tracker file>`, **Housekeeping**), without asking first: where it is, what would change, and why. One comment per idea, and only for a change to the structure of the code that keeps its behaviour. Leave out what a ticket names already or a human turned down, closed tickets included. Bugs, security weaknesses and credentials do not go there: tell the human. When two Housekeeping tickets are open, take the younger.
```

That is the default. A human who wants to see each idea first gets the **asking form**: "without asking first" becomes
"once the human you work with has agreed to it". The paragraph is the setting; the suite's own runs follow it too
(`noting-ideas.md`). An existing one is never rewritten unasked.

A call that asks for the line after the setup, or for its other form, gets it in that call's unit, committed by itself.

## A list without a ticket

One decision point: create the Housekeeping ticket as the bullet says (the recommendation), or leave the list
without one, which leaves ideas nowhere to go. Created → report it.

## Moving over

The target has the older form: a template with a `Rhythm:` line and a checklist of tasks, perhaps several
templates, and open Housekeeping tickets each with a task list. Step 1 first: a merge request that moves it over
and is open means the mechanism waits for it. Otherwise one decision point, laid out as step 3, whose
findings show the list as it will be written and what happens to each open ticket:

- **The list** — the first template's file becomes the list, read as step 2 reads the target: it gains the
  entries of each package manager, the Housekeeping lines of the fulfilled Tools and the limit. Each old task becomes an entry with a check and a cut, unless step 2 already gives one for it: the
  dependency audit and a dependency update are the package manager's entries; the secret scan and "create the
  next Housekeeping ticket" go, being no entries any more; the re-check and the tools' tasks stay. The tasks of
  further templates join it, and those files are deleted.
- **The bullet** — rewritten as *The Housekeeping bullet* says.
- **The open tickets** — the open ticket of the first template, the youngest where it has several, becomes the
  Housekeeping ticket: its task list goes from its description, which gains the text and the line of the bullet,
  and its comments stay. An unticked task the list lacks becomes an entry. Each other open Housekeeping ticket is
  closed with a note saying that Housekeeping now works from the list, and pointing to the Housekeeping ticket; a
  comment on it that proposes a change to the code is quoted, with its author, in a comment on the Housekeeping
  ticket first.
- **The secret scan** — where an earlier ticket's scan task names a commit it scanned up to, the older form had
  scanned the whole history once: the Housekeeping ticket gains the line of `housekeeping-track.md`, *The whole
  history*.

The ticket edits and closings follow the answer at once; the list and the bullet go into one merge request, as
step 4 writes them. The instruction file's line stays as it is.
