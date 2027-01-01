# Reference: filing tickets

Turns proposals into tickets on the target's tracker, through one decision point. A ticket is found again
by the target's **Candidate** mark, and told apart by its subject, so the subject is written in plain words. Commands
come from the target's tracker file; the wording follows `forge-facing-writing.md`.

Decision points here are laid out as `../SKILL.md`, *Decision points*, says.

## 1. Search first

For every proposal, run **Search** over open and closed tickets with the Stage's `search` words — for a
proposal without a Stage, with the words that name its subject. Keep every hit that is about the subject
— for a Stage, one that matches it as `worklist.md`, *1. Find the open tickets*, says, so a sibling's ticket
("ESLint: clear the suppressions" for "ESLint") is no hit — and settle on one:

| The hits | The proposal |
| --- | --- |
| an open ticket on the subject | continues on that ticket; nothing is filed. Without the **Candidate** mark it gets it, named in the closing report |
| a recorded rejection of the subject | is dropped: the Stage is rejected (`rejection.md`) |
| only tickets closed as done, while the Stage is not fulfilled | is filed new, and its text names the earlier ticket |
| several of these | all are shown; recommended is the open one, else the newest |
| none | is filed new |

## 2. The decision point

- **Findings:** the proposals in the order they were handed in, each with its Name, its Purpose in one
  line, what blocks it, and its hits from step 1. Then what the scan laid out for this step: Stages below
  the runtime floor, with the rejection proposed for each; open tickets whose Stage is already fulfilled, to
  be closed with a note; the question on a Stage whose judgement stayed open. From a coverage ticket's plan, the
  comment that names a part as blocked and the **Blocked by** line its tickets would join, written with them.
- **Options:** **as recommended**, **file some** — the human names which —, **file none**. Per proposal
  the human may instead **decline the Stage**, which records a rejection (`rejection.md`), or on request
  **decline its Tool** or **its Role**, which closes the other Stages of the Tool or of every Tool of the Role
  too. The recommendation never offers the last two.
- **Recommendation:** file every proposal that carries no open question; record the proposed rejections;
  close the tickets whose Stage is fulfilled. A proposal with an open question is filed with it: a
  question the human answered here goes into the ticket's text; one left open — always in an autonomous
  run — is posted on the new ticket in step 3. An in-place ticket (`track-scan.md`, step 4) is filed, in an
  autonomous run too. The question of a proposal through an Opener is never answered
  by the recommendation: its ticket waits for a human's yes (`tooling-model.md`, *An Opener*).
- A proposal neither filed nor declined is not stored anywhere. Say so before the answer is taken: its
  Stage counts as done from now on, until a scan the call asks for or Housekeeping's re-check offers it
  again.

## 3. Write

In the order handed in, so that a ticket's blockers exist before it does:

- **Title** — what gets done, with the Stage's Name in it, or else its Tool's or signal's: "Introduce PHPStan Level 0", "PHP CS Fixer: take in
  the remaining rules".
- **Text** — for a reader new to the suite: what the tool is and what the project gains
  (the Role's Purpose), where the Stage's `details` file has a **Why it matters**, that text as a paragraph "What this is for", copied, what the merge request will contain (its MR scope), and its `search`
  words written out. A proposal without a Stage gives Where, Problem and Signal instead (`investigation-track.md`,
  step 3). A coverage ticket's text gives the coverage measured, not the classes under 100 %, which each run
  reads afresh. A proposal through an Opener adds the Opener's line and the link to the comment that wrote it.
- **Blockers** — the tickets of the Stages that block it, the way **Blocked by** says; without that
  operation as one sentence in the text, `Blocked by: <ticket>, <ticket>`. A blocking Stage that has no ticket is named in that sentence by its
  Name, in both cases. A blocker out of a group of alternatives adds that
  one of them is enough. One the Stage only waits for is marked `(waits for its decision)`: declined, it no longer blocks.
- **Marks** — the **Candidate** mark, whatever the ticket's kind: a Stage's, a blocker's, a goal's next step. A bug
  alone goes without it (below).

Create each ticket the way the tracker file says, report it by itself, and add it to the worklist. An in-place
ticket is closed as done right after it is created, with no note: its text says it all. A
ticket filed with a question still open gets it as its first comment, an open question
(`design-point.md`, *Open questions*); the ticket is waiting until someone answers.

## A bug found on the way

A test that holds what the code does, where that looks wrong, finds a bug: one a coverage ticket writes, or one a tooling Stage repairs (`implement-point.md`, step 3). It is
the human's. Search first as in step 1, by the words that name it; with no open hit, file
it with no decision point, in an autonomous run too: a title that names the behaviour, a text with what the code does,
what it seems meant to do, where (file and line) and the test that holds it, by file and method. A bug found while reading, with no test,
is filed the same way: in place of the test the text says how it was reproduced, or that it was only read. No **Candidate**
mark, so that no run picks it up. The merge request that brings the test, if any, and the closing report link it.

Filing is done when every proposal has a ticket, continues on an existing one, or was declined or left
unfiled by decision.
