# The Stage `infection` brings a CI job, says what it costs and how to decline it

Type: task
Status: done
Blocked by: 05 (done)
Source: the grilling of `02-infection-when-minimum-visibility.md`, 2027-01-02

## What to build

- **A CI job** in the Stage `infection` (`packs/php/infection.md`), with no threshold, never red. On a merge request it
  mutates the classes the changed tests cover (`#[CoversClass]`) and the source files the merge request changes. It writes
  the selection and the counts (generated, killed, escaped) to the job's log and its summary. Where the forge's own output
  exists it uses it, `--logger-github` on GitHub Actions; no external service.
- **An empty selection warns.** A merge request that changes tests while the job finds no class to mutate says so in the
  summary; the job stays green, so nobody reads a green tick as a run that checked something.
- **A small script** that derives the classes from the changed tests. The Stage's merge request writes it into the
  target, fitted to its test framework and CI; the target owns it afterwards. The Pack holds a template, and the
  suite keeps no script that runs in a target.
- **The fulfilment check** gains the job. A target that has the Stage fulfilled and closed without the job gets a new
  ticket that names the earlier one (`filing-a-ticket.md`, step 1); its text explains the job from the Stage's
  **Why it matters**.
- **Cost and way out in the ticket.** The plan measures in the target the test suite with coverage and one class with
  Infection, names both times and estimates the job's run time from them. The ticket says that the Stage can be
  declined, and that the coverage work then goes on without mutation, as `code-coverage.md` already says.
- **Infection's current command line.** The Stage uses a path as an argument (0.34 on); `--filter` only for older versions
  (see PR for `code-coverage.md`).
- **Docs** kept in step (`docs/tooling/` regenerated, `docs/playbooks/tracks.md`, `docs/FAQ.md`), a changelog fragment,
  `WORD_BUDGET` raised where the text needs it. The scenarios whose `Covers:` names `infection.md` or
  `filing-a-ticket.md` are played, and a line on the job is added to one of them.

## Done when

A fixture target gets the Stage with its job, its template script and the cost in the ticket; a target with the Stage
fulfilled and no job gets the new ticket; an empty selection is a warning and not a red job; tests and validator are green.

## Out of scope

`pest --mutate` (a later ticket, named in the ADR); the minimum, its CI job and the Ratchet; other Stages' **Why it matters**.

## Comments

## Resolution

Done in the PR that closes this ticket. Where it differs from the proposal above: the Pack holds the script's **contract**
(input, output, what it resolves), not a code template. A Pack directory takes no file besides the details files, and a
script that resolves `use` lines and autoloaders is the target's to fit to its framework and CI. The cost and the way
out are in two places: the plan measures and names the times (`infection.md`, MR scope), and the Stage's **Why it
matters** says the Stage can be declined, which the ticket copies. A target that had the Stage fulfilled gets the new
ticket through Housekeeping's re-check of the tooling Tracks, or a scan the call asks for, as a Stage gone missing
(`track-scan.md`); an ordinary run does not look at a known Stage again (found in the first playing of `r37`, ADR-0114 corrected).
