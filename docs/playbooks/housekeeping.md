# Playbook: The Housekeeping Track

The playbook for humans. The skill does the work; this document explains how you steer Housekeeping — the list, the Housekeeping ticket, and the ideas you leave on it.

## What it is

Recurring maintenance — the fixes for security advisories, the patch and minor updates of your dependencies, their major upgrades, a secret scan, a re-check of the project's quality tooling — plus the small refactoring ideas that come up during other work.

It is built from two things in your project:

- **The Housekeeping list** — a file in your repository that says what Housekeeping checks. Each entry names what to do, how a run sees that there is something to do, and how the work is cut into merge requests. You edit it like code.
- **The Housekeeping ticket** — one open ticket where ideas for a refactoring are left as comments. It holds no tasks.

Neither holds a date or a tick. Each run asks the question afresh: it runs the list's checks — `composer audit`, `composer outdated` and the like — and takes out what already has a merge request open, or was turned down. What is left is due. The merge requests are the record.

## One unit per run

A run works one **unit** and opens at most one merge request for it. The units, in this order:

1. **A merge request of its own to repair** — blocked, red, or with changes asked for in review.
2. **A red pull request of an update bot to replace** — see *Renovate and Dependabot* below.
3. **The security fixes** — one merge request for all of them, per package manager, each package to the newest version your constraint allows. The constraint is raised only where it allows no fixed version. A fix that breaks the tests, or has no fixed version within reach, leaves the bundle and becomes a ticket of its own.
4. **The patch and minor updates** — one merge request for all of them, per package manager. A package that breaks the tests leaves the bundle and becomes a ticket of its own.
5. **The ideas** on the Housekeeping ticket.
6. **A major upgrade** — one merge request per package and major version, always alone.
7. **An upgrade your list asks for** — the PHP version, a Docker image, a CI action — one per upgrade, in the list's order.

**A new major version can behave differently although your tests stay green.** So for a major upgrade, a red bot pull request it replaces, or a security fix that needs a new major version, the run reads the changelogs and tries your code on the old and the new version, also with inputs your tests leave out, such as a damaged file. What a setting or a few lines can keep as it was, it keeps and holds with a test. What it cannot keep stands in the description under a heading of its own: read it before you merge.

The other units are named in the closing report; the next run takes the next one. Entries that open no merge request, such as the re-check of the tooling, run only when there is no unit left.

A run with nothing to do ends quickly. Call `/continuous-housekeeping` as often as you like — daily, or several times a day; the more often, the sooner a fix arrives.

**The limit.** The list says how many Housekeeping merge requests may be open at once, 3 unless you change it. Once reached, a run only repairs what is open and replaces red bot pull requests; the bots' own pull requests do not count.

**Safety Net first.** Until your tests are in place, Housekeeping changes no dependency — on a direct call too. An update the tests cannot check cannot be trusted. The secret scan, the ideas and the re-check still run, and the closing report names the open advisories.

## Renovate and Dependabot

Where your project runs Renovate or Dependabot, each run reads their configuration and leaves the package managers they cover to them: no updates and no major upgrades from the suite there. A security advisory the bot has no pull request for still gets the suite's fix.

What a bot cannot do is make the code fit a new version. A bot pull request whose checks are red becomes a unit: the suite makes the same update on a branch of its own, makes the code fit, and opens a merge request that names the bot's pull request and says it replaces it. It never pushes to the bot's branch, comments on it or closes it — a push stops the bot from updating its branch, and a pull request closed unmerged makes the bot skip that version. Once you merge the replacement, close the bot's pull request yourself if the bot has not; the closing report reminds you.

## How the suite knows its merge requests

Each Housekeeping merge request carries a hidden line in its description, such as `<!-- continuous-refactoring:housekeeping major phpunit/phpunit 12 -->`. Title and branch follow your own language and convention. Without a convention the branch is named after the hidden line, such as `housekeeping/major-phpunit-phpunit-12`. An open one counts as in review; one you closed without merging counts as turned down for that package and version, and the suite proposes it again only for a newer version. To turn a package down for good, add it to the list's **Left out** section.

Without a forge the line is a commit trailer, and a branch that is not merged yet counts as in review.

## Two ways in

- **`/continuous-housekeeping`** runs Housekeeping and nothing else. It needs no Track choice, so it is the one to put on a schedule. Name an entry, a package or the ideas in the call to have that worked instead of the first in the order; only the checks it needs run then.
- **A run** (`/continuous-refactoring-run`, or each round of `/continuous-refactoring`) recommends Housekeeping at Track choice when a check of the list finds a unit, or when it is not set up yet.

## Setting it up

The onboarding proposes Housekeeping right after its summary, so ideas have a place from the first day. Declined there, the first call that finds no Housekeeping mechanism proposes it. Either way it is a single decision point:

- **the list**, with a recommended path and its entries: the security fixes, the updates and the major upgrades for each package manager your project uses (with the commands for it, from the suite's Packs), the re-check of the tooling, and one entry for each tool already in place that needs recurring attention;
- **the limit**, the number of Housekeeping merge requests open at once;
- **the Housekeeping ticket**;
- **one line for your `AGENTS.md`** (below), in a new `AGENTS.md` where your project has neither that file nor a `CLAUDE.md`. This one is asked of you in every mode; an autonomous run that gets no answer leaves it out and says so.

The list is shown to you in full before you agree. At onboarding what you agree to stays in your working tree beside the tracker file, and the Housekeeping ticket is created; you commit it all together, and the onboarding scans nothing. Later, what you agree to goes into one merge request; until you merge it, a call tells you that the setup waits for that merge. An existing file that already lists recurring maintenance tasks is proposed as the list, its tasks kept.

A project that commits no lock file — a library — gets no updates entry: its users resolve the versions themselves. Its major upgrades widen the constraint (`^6 || ^7`) instead of replacing it.

### Moving over from the older form

Before this shape, Housekeeping worked from a template with a rhythm and a ticket per cycle, with a task list ticked off. A run that finds that form proposes the move in a decision point: the template becomes the list, further templates go into it, the youngest open ticket becomes the Housekeeping ticket with its comments kept, and the other open ones are closed with a note. The line in your `AGENTS.md` stays as it is.

## The ideas

Anyone — you, an agent in the middle of feature work, or a run of the suite — can leave a refactoring idea as a comment on the open Housekeeping ticket. A run that takes the ideas up sorts each one:

| The idea | What happens |
|---|---|
| changes structure and keeps behaviour, needs no choice between designs, touches code that tests or a tool cover, and reads as a few commits | **carried out**, in one or more commits of its own, so you can review and revert it by itself |
| was turned down by you in a comment after it, "not the second one" say | **left alone**, and not noted again |
| is a refactoring, but bigger than that | **proposed as a ticket of its own**, where it gets a plan and its own review |
| changes what the application does, or asks for something other than a change of structure — a command to run, a dependency, CI, credentials | **left alone**, with the reason said |

The run opens the next Housekeeping ticket as it starts, so ideas you leave during the review land there. Its merge request closes the old ticket, and one comment on it says what became of every idea.

### The line in `AGENTS.md`

> **Refactoring ideas.** When you come across a possible refactoring while doing other work, post it as a comment on the open Housekeeping ticket, without asking first: where it is, what would change, and why. One comment per idea, and only for a change to the structure of the code that keeps its behaviour. Leave out what a ticket names already or a human turned down, closed tickets included. Bugs, security weaknesses and credentials do not go there: tell the human. When two Housekeeping tickets are open, take the younger.

It turns the Housekeeping ticket into the place where ideas land instead of getting lost. The paragraph is also the setting:

| The paragraph | Agents and the suite's runs |
|---|---|
| as above, the default | note ideas without asking |
| in its asking form, "once the human you work with has agreed to it" | ask first; an autonomous run only names its ideas in its report |
| missing | the suite's runs note none and name them in their report |

You agree to the paragraph once, when Housekeeping is set up, and can edit it at any time. The older paragraph, which asks before each idea, keeps working as the asking form; ask `/continuous-housekeeping` for the new one.

A run of the suite notes what its own review left for later and what it came across while reading the code. A run that carries out ideas from the ticket notes none of its own, so the ticket does not feed itself. Two tickets are open for a while each time the ideas are taken up; the younger is the one that collects.

## The secret scan

Every run first scans the commits your default branch gained since the commit the Housekeeping ticket names. The first run after the setup scans the whole history once, which may take a while on a long one; the Housekeeping ticket then names, in a line, the commit it reached, and each next Housekeeping ticket names the commit the latest scan reached. So no commit is skipped, however long Housekeeping did not run; the runs in between scan the same commits again, which a scanner does in seconds. The scan uses the secret scanner your project already runs, with that scanner's own list of known findings. Without one, the agent runs a scanner of its own (gitleaks, for instance) without adding anything to your project.

A finding is reported by place only — the scanner runs with the value masked, and the secret's value is written nowhere. One that already has a ticket, open or closed, is not reported again. Where people outside the project can read the tracker, the recommendation is to file no ticket for a finding and to tell you in the conversation; such a finding comes up again on every run until it has a ticket or stands in your scanner's file of known findings, since the line on the Housekeeping ticket does not move past it. One found outside the default branch keeps the whole history scanned on every run until then.

## The re-check of the tooling

A scan of Safety Net and Guardrails, tools with an open ticket included: is every tool set up so far still in place, and is there a further one to set up? Gaps go through the same decision point as any scan's proposals. It runs when a run finds no unit to work.

## Reading the result

Review a Housekeeping merge request like any other. Its description says what each package went from and to. A unit with no clean way through — a security advisory without a patched version, an update that cannot be made green — is not forced: the branch keeps only what is green, and the rest is proposed as an ordinary ticket for you to decide about.

**Advisory exceptions.** Sometimes an update goes through only with a version an advisory names, because no fixed version fits your constraint, a dependency or your PHP floor. The suite may then propose an exception for that one advisory, by its ID and with a reason, in your package manager's own ignore list (Composer: `config.audit.ignore`). It never switches the audit off as a whole. The reason is either a plan that ends the exception, with its ticket, or why the exception may stand longer. You decide on each exception yourself, in every mode. The suite never removes an exception by itself. Each run names the exceptions with their reasons and says whether a fixed version can now be reached. It recommends the fix only where the plan's ticket is closed.

Housekeeping keeps current what the project already has. A tool the project lacks is a ticket of the tooling Tracks, never something Housekeeping installs.

## Housekeeping mentions on ordinary merge requests

A merge request that sets up a tool — say Semgrep — may also add one entry to the Housekeeping list. Its description says so in a line. That is the tool's own contribution, not a second decision to make.

## Common mistakes

- **Leaving the setup's merge request unmerged.** Until it is merged there is no list on the default branch, and later calls wait for it.
- **Closing a Housekeeping merge request to say "not now".** Closed unmerged means "not this version"; the suite comes back with the next one. Say "not ever" in the list's **Left out** section.
- **Putting a big refactoring into a comment and expecting it done in one go.** It becomes a ticket of its own.
- **Treating a finding with no clean fix as something to force through.** It is handed to you as a ticket on purpose.
