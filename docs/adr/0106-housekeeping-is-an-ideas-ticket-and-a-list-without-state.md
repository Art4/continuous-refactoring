# Housekeeping is an ideas ticket and a list without state

> Amended by [ADR-0111](0111-security-fixes-bundled-and-the-scan-line-moves-on.md): the security fixes are one merge
> request per package manager, and the secret scan reaches from the commit its line names, which moves on with each
> next Housekeeping ticket, instead of covering a window.

> Amended by [ADR-0112](0112-ideas-are-noted-without-asking.md): agents note ideas on the Housekeeping ticket without
> asking each time, and the suite's own runs do so too.

> Supersedes in part [ADR-0076](0076-standing-housekeeping-ticket-from-a-template.md): the ticket holds no tasks, the
> template carries no rhythm and no "create the next ticket", several templates give way to one list, and Housekeeping
> is due by what its checks find, not by a date. The template as a file of the target, the ideas as comments on the
> open ticket, the line in the instruction file, the setup when the mechanism is missing, and the Housekeeping lines
> that arrive through a Stage's own merge request stand.

> Amends [ADR-0089](0089-secret-detection-on-request.md): the history scan covers a window of recent commits, the
> whole history once.

Housekeeping did two things in one ticket. It was the place where an idea noticed during other work was left, and
that held up: small ideas went into one merge request, cheaper than a ticket each, and an idea too big for it became
a ticket of its own. It was also a list of recurring tasks worked in one cycle, and that did not:

- **The merge request grew.** A cycle's merge request held every update of every dependency together with a major
  upgrade, and a security fix waited for the whole cycle and its ideas.
- **The state was hand-kept.** Ticks in the ticket's description recorded what was done, so the task list had to be
  written before the branch existed, and a merge request that was closed unmerged left ticks behind that were not
  true.
- **One rhythm for all.** An audit worth running daily and a re-check worth running monthly shared one date; a second
  template brought a second ticket, and a daily one 365 tickets a year.
- **Update bots were not seen.** A target with Renovate or Dependabot got the same updates twice, and a bot's pull
  request that needs code changes to pass, the work an agent can do and a bot cannot, was nobody's.

## Decision

**Two parts.**

- **The Housekeeping ticket** collects ideas, and only ideas. It holds no tasks. A run that works it opens the next
  one at once, so that comments made during review land there; its merge request closes it, and a comment says what
  became of each idea. An idea classed too big becomes a ticket of its own, which Investigation works.
- **The Housekeeping list** is a file of the target, kept by its humans. Each entry says what to do, how a run sees
  that there is something to do (a command or a condition), and how the work is cut into merge requests. An entry
  with no check runs on every call. The list holds no dates and no ticks.

**No state of its own.** What is due is what the checks report — `composer audit`, `composer outdated --major-only`,
`npm outdated --json` and the like —, less what is in review (an open merge request for the same unit) or rejected (a
merge request for the same unit closed unmerged, or a line in the list that leaves a package or version out). The
rhythm is how often Housekeeping is called; a call with nothing to do ends at little cost, so a target may call it
daily or more often.

**The cut.** A security fix gets a merge request per package. A major upgrade gets one per package and major
version, always alone. Patch and minor updates are bundled, one merge request per package manager; a package that
breaks the bundle leaves it and gets a merge request or a ticket of its own. A library that commits no lock file has
no bundle, and its major upgrade widens the constraint (`^6 || ^7`) rather than replacing it. Upgrades of anything
else — the PHP version, a Docker image, a CI action — are entries of the list, one merge request per upgrade.

**One unit per run, in a fixed order:**

1. the suite's own Housekeeping merge requests that are red or blocked;
2. bot pull requests that are red;
3. security fixes;
4. the patch and minor bundles;
5. the Housekeeping ticket's ideas;
6. major upgrades;
7. the list's own entries that open a merge request, in the list's order.

Entries that open none, such as the re-check of the tooling Tracks, run when 1 to 7 have nothing or the limit is
reached. A call that names an entry takes that one. **The limit** — a number in the list, 3 where the setup proposes
it — caps the suite's open Housekeeping merge requests; once reached, only 1 and 2 are worked. Bot pull requests do
not count.

**Safety Net first.** Until Safety Net is fulfilled, nothing that changes a dependency is worked, on a direct call
too: no repair of a bot pull request, no security fix, no bundle, no upgrade. Without a safety net an update cannot be
trusted not to break something. The secret scan, the ideas and the re-check run; the closing report names what was
left out, open advisories by name.

**Update bots.** Where Renovate or Dependabot covers a package manager, read from its configuration on every run, the
updates of that package manager are the bot's: the suite proposes none. An advisory the bot has no pull request for
gets the suite's merge request. A bot pull request that is red gets a merge request of the suite's own, on a branch of
its own, that names the bot's pull request and says it replaces it. The bot's pull request is never changed or
closed: a push to its branch stops the bot from updating it, and one closed unmerged makes Renovate skip that version.

**Telling the suite's merge requests apart.** Each Housekeeping merge request carries a hidden line in its
description, `<!-- continuous-refactoring:housekeeping <kind> <package> <version> -->`, the kind one of `security`,
`updates`, `major`, `upgrade`, `ideas` and `bot-repair`. Title and branch follow the target's language and convention.
Open merge requests are read in full; a closed one is searched for by package and version, which stand visibly in its
text, and confirmed by the line. Without a forge the line is a commit trailer, and an unmerged branch carrying it is
in review.

**The secret scan** runs first on every call, over the last N commits of the default branch, N in the list, at least
500, proposed by the setup from how busy the target is. The first call after the setup scans the whole history; its
result is a line in the Housekeeping ticket's description, confirmed by `<!-- continuous-refactoring:secret-scan-full
-->`, which each next ticket carries over. A finding that already has a ticket, open or closed, is skipped.

**Setup at onboarding.** The setup interview proposes Housekeeping: the list, its commands taken from the Packs for
the package managers the target uses, the Housekeeping ticket, and the line in the instruction file. Ideas then have
a place from the first day, and a Stage's Housekeeping line lands in the list through the Stage's own merge request.
Onboarding scans nothing. Declined, Track choice proposes the setup later, as it does today.

**Moving over.** A run that finds the old form — a template with a rhythm, a ticket with a task list — proposes the
change in a merge request of its own: the template becomes the list, further templates go into it, the open ticket
becomes the Housekeeping ticket, unworked tasks move to the list, and further open tickets of old templates are closed
with a note.

## Considered Options

- **A standing status ticket**, one row per task with its rhythm, its last result and its merge request. Rejected: a
  second record of what the forge already shows, which drifts from it the first time a merge request is closed by
  hand.
- **One run opens a merge request per due task.** Rejected: one run ends at one merge request everywhere else in the
  suite; the Driver and the closing report rely on it.
- **A rhythm per task.** Rejected: "last done" would need a place to live. The checks say whether there is work; how
  often to look is the schedule's.
- **The suite updates beside a bot.** Rejected: the same update twice, and two merge requests for one package.
- **Push the repair onto the bot's branch.** Rejected: the bot stops updating that branch, and the pull request mixes
  the bot's commits with the suite's.
- **Security fixes before Safety Net.** Rejected: an update the tests cannot check is not a fix one can trust.
- **The full history scan at onboarding.** Rejected: on a long history it takes long, and onboarding should stay quick.
- **A title prefix to find the suite's merge requests.** Rejected: it would fix the language of the target's titles.
- **Investigation reads the ideas too.** Rejected: two ways to the same idea, and the bundle of small ideas is what the
  ticket is good at.

## Consequences

- The glossary's **Housekeeping ticket** changes meaning, **Housekeeping template** becomes the **Housekeeping
  list**, and **cycle** goes. The line in a target's instruction file stays as it is.
- Track choice runs the list's checks and searches the forge to see whether Housekeeping has something; the order of
  the Tracks stays.
- Whether a bot closes its own pull request once the suite's replacement is merged is documented for neither bot. The
  closing report names a bot pull request left open after its replacement was merged, for the human to close.
- A scanner's window can miss commits where more than N land between two calls; the setup's proposal for N is meant
  to prevent that, and the human may raise it.
- The suite reads Renovate's and Dependabot's configuration files, and knows no other bot.
