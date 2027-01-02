# Playbook: The Tracks

The playbook for humans. The skills do the work; this document explains how a run decides *which kind* of work it does, and how you steer that decision.

## What a Track is

A **Track** is one of four kinds of work a run can spend itself on. Each run works one ticket of one Track.

| Track | Purpose | Its tickets |
|---|---|---|
| **Safety Net** | Set up the deterministic tooling (test runner, coding standards, static analysis, CI, a backward-compatibility check under a SemVer promise; the BC promise itself on request) that catches a regression *before* structural work starts | one per tool still to set up |
| **Guardrails** | Set up further quality and security tooling once the Safety Net is in place (a stricter test runner, coverage floor, tests up to full coverage and a small test for every class, mess detection, stricter static analysis, …) | one per tool still to set up |
| **Housekeeping** | Recurring maintenance, and the small refactoring ideas noted along the way ([playbook](housekeeping.md)) | a list in your repository, and one ticket for ideas |
| **Investigation** | Structural refactoring — a hot spot, a module worth deepening | the tickets the suite filed after exploring, and tickets you wrote |

Safety Net and Guardrails walk the [tooling tree](../../skills/continuous-refactoring-run/references/tooling-model.md): each adoption step is a *Stage* — one tool, up to a stated degree; each PHPStan level is a Stage of its own. A tool plays a *Role* (static analysis, code style, testing, …), and tools come in *Packs* that apply to a project: every project, a project with PHP code, a PHP project that uses Twig, a project with JavaScript of its own (ESLint, a type check and coverage in Guardrails; where that JavaScript is a program of its own, a package manager and a test runner in the Safety Net too, while page scripts of a PHP application never hold it back), and a [Pack of your own](own-tool.md).

At the start of a run the suite searches your open tickets and sorts them: a ticket about a tool of the tree belongs to that tool's Track, the open Housekeeping ticket to Housekeeping, everything else to Investigation. Each ticket also gets a state:

- **workable** — open, and everything that blocks it is done;
- **needs base update** — its open merge request can no longer merge as it stands, by your forge's verdict;
- **in review** — it has an open merge request;
- **blocked** — it names a blocker that is not done;
- **waiting** — an open question for you is on it, and nobody has answered yet.

## How a Track is chosen

A ticket that needs a base update comes before every Track: the run brings its merge request onto the default branch and ends with it.

Otherwise Track choice is a decision point. The recommendation is the first Track, in the fixed order **Safety Net, Guardrails, Housekeeping, Investigation**, that has something:

| Track | It has something when |
|---|---|
| Safety Net, Guardrails | one of its tickets is workable — or a tool of it was never looked at, which makes its scan due |
| Housekeeping | a check of its list finds work that has no merge request open and was not turned down — or its mechanism is not set up yet |
| Investigation | always: with open tickets it works them, without them it explores |

**Safety Net comes first while it is unfinished.** When Safety Net has nothing workable, the suite reads whether it is *fulfilled*. That answer is computed from the tree, not judged: every tool that structural work depends on is in place or declined.

- fulfilled → the recommendation moves on down the order;
- not fulfilled, and a Safety Net tool still to set up has no open ticket → that tool was never dealt with, so the Safety Net is scanned instead;
- not fulfilled otherwise → the recommendation is to end the run. An autonomous run ends here with "Safety Net is unfinished", followed by the Safety Net's tickets alone: what is in review with its merge request, what is blocked or waiting and why. In an interactive run you may choose another Track instead.

Once Safety Net is fulfilled, a Track that turns out to have nothing workable is skipped within the same run, and the next one in the order is tried. A call therefore does not end empty while another Track has work.

## Naming a Track yourself

Name the Track in the call — "work on Guardrails", "Investigation" — and the choice is answered: the run works that Track whatever the order would recommend, Safety Net's precedence included. Such a run stays there. When the named Track has nothing workable it ends and does not move on.

The same holds for a ticket you name: the run works that ticket, and ends if it turns out not to need work. It looks at no other ticket on the way.

## When a Track is scanned

A tooling Track is scanned when your tracker shows **no trace** of one of its tools yet — no ticket about it, open or closed, and no recorded rejection of it, of the tool as a whole, or of the role it plays — and none of the Track's tickets can be worked right now, except one that is worked in parts and has delivered a part already, such as a ticket that takes in a linter's remaining rules one by one. A ticket whose merge request waits for your merge, one blocked by another, or one waiting for your answer does not hold the scan back: the tools nobody filed yet get their tickets while it waits. In a scan each tool is judged against your project: is something real and working in place that serves the tool's purpose, under any name? A project running Laravel Pint has automated code style, so PHP CS Fixer counts as in place. A scan that runs because a tool has no trace judges only the tools without one; a scan you ask for, and the Housekeeping re-check, judge them all. A tool found in place that never had a ticket gets one, closed at once as done with what was found, so your tracker shows it was dealt with and the next run does not scan for it again.

Then the suite offers a ticket for every tool that is neither in place nor declined — the blocked ones too, marked as blocked, but only two steps ahead: PHPStan Level 7 is filed while Level 6 waits, Level 8 not yet. What lies further ahead is named in one line of the scan report, and filed by a later scan once the steps before it are done, or at once if you name it in the call. So your tracker shows the next stretch of the way, not every ticket that cannot start for months. At that decision point you file all, some or none, or decline a tool for good — one step of it, the whole tool, or the role it plays, which closes the rest of the tools of that role too. A tool whose judgement stayed open — two tools compete, or it is unclear whether one serves the purpose — is filed with that question: you answer it there, or, in an autonomous run, on its ticket, which waits for you meanwhile.

After that, the tickets are the record:

- A tool without an open ticket counts as done. Nothing is judged again on an ordinary run — except a tool the suite learned about since, which makes the next run scan the Track for it.
- A proposal you neither filed nor declined is stored nowhere. Its tool counts as done until a later scan offers it again.
- A scan runs again when you ask for one in the call, and as a recurring Housekeeping entry that re-checks both tooling Tracks — that is how a tool that went missing, or a tool the tree gained, is noticed.

A few tools are proposed **only when you ask** for them: worth having on some projects and noise on others. Semgrep and Psalm's taint analysis are two: they find much in old code that grew without guardrails and little in a young project under them. A minimum mutation score with Infection is another: it runs your whole test suite hundreds of times. Infection itself is proposed without asking, once the coverage work is about to begin: the tests written towards full coverage are checked with it, one class at a time, with no score. Its ticket says what it is for, what a run costs in your project, measured once, and that you can decline it. A CI job shows each merge request's run, on the classes of the changed tests, and never turns red. A project that already runs Pest's own mutation testing has it in place, and Infection is not offered. These tools make no scan due and are named at the end of each scan report as "available on request". Name one in the call ("set up Semgrep") and the run scans that tool and proposes it like any other; or ask for a scan "including the tools on request". Once one has a ticket, it is worked like every other.

A tool on request may also come up by itself, once, at the moment it would pay off: its **Opener**. A plan that meets it says so in its decisions, and the next scan files a ticket that asks you whether to set the tool up. Nothing is worked on it until you say yes, and until then it holds nothing back. Decline it and it is not proposed again; you can still name it in the call. Semgrep and Psalm's taint analysis come up this way when a plan fixes a security problem found by reading the code, because no tool for it is in place: an injection goes to the taint analysis once PHPStan Level 4 or Psalm is reached, anything else to Semgrep. Secret Detection never comes up by itself: Housekeeping's scan of the Git history already finds a committed secret.

Some tools can get no ticket at the moment: one that needs a newer PHP than your project allows, or one that waits behind a condition no ticket can change (a PHP tool on a project that is not PHP). The scan names them as out of reach, with the reason. For a tool below your PHP version it recommends recording a rejection that states the PHP version needed; once your project reaches it, a later run offers to reverse that rejection.

## How a ticket is selected

- **Safety Net and Guardrails** follow the tree's order. A ticket you marked as priority comes first.
- **Investigation** follows the signals: security first, then problems that get worse the longer they wait, then whatever is hot, widely used, flagged by your tools and low in risk. A ticket you marked as priority comes first here too.

Right before a tooling ticket is worked, its tool is judged once more. If you set it up by hand since the ticket was filed, the ticket is closed with a note saying what serves it now, and selection moves on to the next. An Investigation ticket gets the same kind of check: does the module it names still exist, is the friction still there?

### A tooling ticket that is too big for one merge request

A tool's change can touch so many files that nobody could review it as one. The plan then estimates the size, cuts the work into parts where the kind or the risk of the change differs — rewrites that only restate the code apart from rules that change what it does — and names in a sentence why the cut is there. Each part is a merge request of its own that is worth merging without the others. The ticket stays open until the last part is merged. Work the tool does not need for its goal can become a ticket of its own, which the run proposes to you first.

### A PHPStan baseline

A PHPStan level whose baseline still holds findings does not block the suite silently. The scan proposes one ticket, "PHPStan Level N: shrink the baseline", and the next level's ticket is blocked by it. That ticket takes one merge request after another, each removing one group of findings at their cause, and closes with the one that empties the baseline. A merge request may add a new baseline entry when the baseline still gets shorter overall, and names it. A finding that should stay ignored, or a baseline that would not get shorter, becomes an ignore rule in `phpstan.neon` — only once you have allowed it.

Two PHPStan extensions never touch that baseline. The PHPUnit extension, which teaches PHPStan how mocks and assertions work, comes right after level 0, and level 1 waits for it, so the tests' false alarms are gone before the levels are fixed by hand. It needs the tests analysed: a new setup takes them in at level 0, and a project that analysed only its code gets "PHPStan Tests: analyse the tests" after level 6. That is one merge request that adds the tests and puts their findings into the baseline; the level's own ticket then shrinks it, each merge request showing the entries it removes. On a project without PHPUnit yet, PHPStan stays at level 0 until PHPUnit is set up. The strict rules come from level 5, as a Guardrails tool taken in rule by rule like PHP CS Fixer's: the rules with findings start switched off in `phpstan.neon`, marked as not taken in yet with their count and their target, and one ticket, "PHPStan Strict Rules: take in the remaining rules", takes them in one per merge request.

### PHPMD's limits

PHPMD does not get a baseline. Its metric rules (complexity, length, coupling) have limits, and when the tool is adopted each limit is set to the worst value the code has today, with a comment that names that value and where it is. The limits only ever fall: a merge request that rewrites the method which sets the worst value measures again, lowers the limit and updates the comment, and PHPMD stays green. The Housekeeping ticket lowers a limit the code has already come under. Deliberate exceptions are written at the code with a reason, never into a baseline. A project that already has a baseline gets one merge request that moves its entries into limits and suppressions and deletes the file.

A rule that would report too much to be taken in at once is not given up. The first merge request leaves it out, marked as not taken in yet with the number of its findings, and PHPMD then counts as adopted: the limits hold and CI runs it. The rest is a second step of its own, one ticket, "PHPMD: take in the remaining rules", worked one rule per merge request, the rule with the fewest findings first. A rule too large for one merge request is taken in directory by directory: a second ruleset next to the main one holds only that rule, CI runs it over the directories already done, and the last merge request for the rule deletes it and drops the rule's exclusion from the main config. Only you decide that a rule is declined for good.

### PHP CS Fixer on a large project

PHP CS Fixer comes in two steps. The first merge request adds the tool with a pinned PER Coding Style version, a short list of extra rules you may decline, and as many rules as one reviewable merge request can carry, fewest files first. Every other rule is switched off in the config with a comment saying it is not taken in yet and how many files it touches. The config already reads as the end state; the list of switched-off rules only shrinks. This first merge request is enough for Rector to start.

The rest is one Guardrails ticket, "PHP CS Fixer: take in the remaining rules", worked one rule at a time. A second config file next to the main one holds only the rule in progress and the paths already done, and CI checks both. Each merge request widens it by a few directories, the ones changed least recently first, with the fixer's own output as the change. The last one for a rule deletes the second file and switches the rule on in the main config. The suite reads your PHP version first, so the style never adds syntax your oldest supported PHP cannot parse. The Housekeeping ticket looks for a newer PER Coding Style version, because a pinned one never moves by itself.

### Coverage up to 100 %

Once the coverage floor and the step that has every test name what it covers are in place, the scan proposes one more ticket, "Test Coverage: Complete — cover the remaining classes". It takes one merge request after another, one class each, first where code changes often and much of it is untested. Each writes tests that record what the class does today, makes the small behaviour-keeping changes those tests need to get in, and raises `.coverage-floor` to the new value. A bug the tests find gets a ticket of its own for you, without the suite's mark. Code that stays untestable gets a refactoring ticket and blocks only its own class; when every class left is blocked, Guardrails has nothing to do and Investigation works those tickets. A merged one frees its class again.

Once every class is under test, one more ticket follows, "Test Coverage: Small — a small test for every class". Its first merge request gives every test a size by what it uses: small, one process with no I/O; medium, one machine; large, beyond. Its second gives the test of each adapter the group `adapter`, where a small test would only check doubles. Then it works the classes that the small tests, together with the tests of adapters and of unclear intent, do not reach, one each, with small tests of what the class should do where that is written down, and a question to you where it is not.

## Investigation without tickets

With no open Investigation ticket, the run explores the code: your focus areas first, else the places the Git history shows changing again and again. Everything it finds is shown to you in order of signal. The recommendation is to file the **three strongest** — you may file others, as many as you want, or none. What is not filed is not stored; a later exploration may come upon it again. An autonomous run files those three and goes on to work the strongest.

When Investigation has open tickets but none is workable — all in review or waiting — the recommendation is to go back to Track choice instead of exploring for more, so that repeated autonomous calls do not pile up new candidates behind unreviewed ones.

## Declining a tool

Declining records a **rejection**: a closed ticket or a file with your reason, in the place your tracker section names. The first time, the suite proposes a place and writes your answer into that section. A declined tool is not proposed again.

Tickets that depended on a declined tool are a decision point of their own. Where the dependence is strict, the recommendation is to close them too; where the declined tool was only recommended first, the recommendation is to remove the blocker and keep the ticket.

## Common mistakes

- **Expecting Guardrails or structural work from an autonomous run before the Safety Net is done.** The stop is intentional. Merge what is in review, or name the Track you want.
- **Naming a Track and expecting the run to move on.** A named Track is the whole run.
- **Reading "blocked" as a failure.** The ticket waits for another ticket; the report names which.
- **Leaving a proposal unfiled and expecting it to come back next run.** It comes back with the next scan, not before.
