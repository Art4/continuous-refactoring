# Changelog

All notable changes to this project are documented here. Format inspired by
[Keep a Changelog](https://keepachangelog.com/), kept flat (no `Added`/`Changed`/`Fixed`
subcategories) — see `CONTRIBUTING.md`'s "Changelog" section for how entries are produced.

## [0.17.1] - 2026-12-30

- The Tracks playbook no longer says the JavaScript Pack is ESLint in Guardrails only: it names the package manager and test runner in the Safety Net, and the type check and coverage in Guardrails.

## [0.17.0] - 2026-12-30

- A run that comes across a bug while reading your code files a ticket for it also where no test shows the bug, and the ticket says whether it was reproduced or only read. A Housekeeping run for updates or security fixes is told clearly that its merge request gets one review, the independent one after it opened.
- The suite recognises a coverage service such as Codecov, Coveralls or SonarQube. Where the service fails a merge request that lowers the project's coverage, it counts as the coverage floor: no `.coverage-floor` is written beside it. One that only shows numbers, Codecov with `informational: true` say, leaves the floor missing, and the suite proposes its own; where the repository does not tell, it asks. The suite never sets a service up, and it still measures locally for the numbers per class.
- With `merge`, the Driver no longer merges a merge request whose description leaves you a decision, such as a changed behaviour that a new major version of a dependency brings. It marks it ready, names the decision, and goes on with the next round.
- Clearing ESLint's suppressions no longer takes a merge request per rule. A run takes in as many rules as a person can review at once, those with the fewest findings first, with one commit per rule; before, a rule with a single finding got a merge request of its own.
- ESLint now counts as set up only where it runs. A project whose installed ESLint no longer reads its `.eslintrc` file gets a merge request that moves the file to a flat config: your rules go over as they are, no stricter ones are added, and today's findings are recorded so the run is green. Until now such a file could count as done while the linter ended with an error. A fresh setup also names the module kind and the globals per folder, so projects that mix CommonJS, ES modules and tests are linted without parse errors. When `no-var` is taken in, what ESLint's `--fix` leaves on purpose is fixed by hand in a commit of its own, each read for whether the code relies on it.
- A Housekeeping call that says what to work on, `/continuous-housekeeping the npm packages` say, now runs only the checks this needs. Before, it went through the whole list first, with a mutation test of a quarter of an hour in one project. The closing report says that the other entries were not checked.
- Refactoring ideas now reach the Housekeeping ticket by themselves. The paragraph the setup proposes for your `AGENTS.md` has agents note an idea as a comment without asking each time; you agree once, to the paragraph. The suite's own runs do the same with what their review left for later and what they came across while reading the code; bugs, security weaknesses and credentials stay out. The paragraph is the setting: its asking form has agents ask first, and without it runs note nothing. An `AGENTS.md` that already holds the older paragraph keeps asking until you call `/continuous-housekeeping` for the new one. An idea you do not want is turned down with a comment on the ticket.
- JavaScript beside a PHP application is looked after better. When Housekeeping raises npm packages and your CI does not build the frontend before a merge, the run builds it itself, leaves out a package that breaks the build, and says so in the merge request. An ESLint you already run is measured by your own command, and what it does not read, `.vue` files say, is named. The Housekeeping entry for ESLint's suppressions is added only where there is a suppressions file; before, it could be added to projects whose ESLint does not know the command.
- The JavaScript Pack's package manager step now also asks that CI builds the project before a merge, where `package.json` has a build script whose output is not committed: tests load the sources and stay green when an update or a moved file breaks the build. Packing an installer, publishing and deploying are left out. A project whose CI does not build yet sees its Safety Net open again, with one small step to close it.
- The JavaScript Pack has two more Guardrails steps. The first makes a test that checks nothing fail the run, on Jasmine, Jest, Vitest and AVA, and repairs the tests it turns red; often their assertions ran only after the test had ended. The second measures coverage with c8, Jest or Vitest over the project's whole code, files no test loads included, and keeps a floor in the tool's own configuration that CI enforces and that only climbs.
- Taking files into the JavaScript type check no longer stalls on a bug. When a review finds that a file waits for a bug, the suite files the bug, closes the merge request with a comment that names it, and later runs go on with the ticket's other files; before, the waiting draft held up the whole ticket. The rules also say now that a coverage floor may go down where the value moved with no test lost, as with comments alone.
- The JavaScript Pack now asks for a test runner. Where a project's JavaScript is a program of its own (an app, a server, a command-line tool, a package, a single-page application), the Safety Net is in place only once one command runs its tests, at least one test checks the project's own code, and CI runs it. Any runner counts, and one in place is never replaced; without one, a run sets up `node:test` or Vitest with one small test. Until now a JavaScript project's Safety Net was fulfilled by a CI file and an `.editorconfig` alone, so such a project may see it open again. Scripts that only add to the pages of a PHP application ask for no test runner.
- Housekeeping no longer trusts green tests alone when it brings in a new major version, be it an upgrade, a security fix or a replaced bot pull request. It reads the changelogs, tries your code on the old and the new version, keeps the old behaviour where a setting or a few lines can, with a test, and names every other difference in the description for you to decide on when merging. It also no longer tells you that a replaced bot pull request stays open: the bot usually closes it.
- A step that builds on one your project has no use for is no longer called declined. In a PHP project whose JavaScript is a few page scripts, the JavaScript coverage floor was reported that way although nobody had turned it down, and since it never counted as dealt with, every run looked through Guardrails again.
- Housekeeping finds npm updates on older npm versions too. The check it proposed, `npm update --dry-run`, lists no packages on npm 8, which Node.js 16 brings along, so updates would never have been due there, and it writes into `node_modules/`. The new check updates a temporary copy of the lock file and compares the versions; your project is not touched. An entry already in your Housekeeping list stays as it is.
- The JavaScript Pack knows the package manager. A new Safety Net step asks for one committed lock file and an install from it in CI (`npm ci`), where the project's JavaScript is a program of its own and has dependencies; such a project may see its Safety Net open again. Housekeeping's entries for npm now come with their commands. A fix that npm offers but that would go back to an older version, or that needs a newer Node.js than the project's, is not taken, and what no version fixes becomes one ticket per direct package instead of one per line of the audit.
- Before a structural change, a run now makes sure that the test holding today's behaviour can fail: it changes a result of the code on purpose, sees the test go red, and takes the change back without committing it. Where one of your existing tests stays green, because its assertion runs after the test has ended or compares nothing, the run writes a new test first, leaves yours as it is, and names it in the merge request. The merge request says what was broken to see the test fail. Housekeeping asks the same of the test that covers a refactoring idea.
- When the independent review of a run alone finds only a wrong sentence in a description, a comment or a ticket, the run corrects it and has the correction checked, up to twice, without using up its one rework. Before, a merge request with sound commits could stay a draft for a sentence.
- An open ticket for a step your project does not need no longer leaves in doubt whether the Safety Net is complete. A wish for JavaScript tests, say, in a PHP project with a few page scripts: the ticket stays open and holds back neither security fixes nor updates. Name it in the call to have it worked.
- On GitHub, a run now finds the pull request of an issue through GitHub's API instead of a `gh` field that older versions do not know, such as the `gh` 2.46.0 Ubuntu ships. In every tracker file, a command the installed tool refuses is no longer at risk of being read as "nothing found": the run gets the answer another way, the API first, and its closing report names the command to put into your tracker file. A tracker file written earlier keeps working; to correct it, replace the command in its **Linked merge request** bullet with the one the report names.
- The JavaScript Pack knows a type check with `tsc`. Where a project checks some of its JavaScript with TypeScript already, or a human asks for it, a run first brings every file into the check, those with findings marked `// @ts-nocheck`, and later runs take the marked files in one by one. The types are JSDoc comments; the code does not change, and each merge request shows it. A project without a type check is not offered one. Since c8 counts comment lines, a change of comments alone does not raise the coverage floor and may lower it.

## [0.16.0] - 2026-12-27

- Housekeeping names the branch of the ideas after its hidden line, `housekeeping/ideas-<ticket>`, where your project has no branch convention, like every other Housekeeping branch. A bot repair checks that the check red on the bot's pull request is green on its branch. Open advisories are named by their ID where the audit gives one, with package and version, and a run's Status counts a ticket filed for a found secret as waiting for you and the files left to commit as one thing.
- Housekeeping's secret scan no longer covers a window of recent commits: each run scans from the commit the Housekeeping ticket's line names up to the default branch's HEAD, and each next Housekeeping ticket moves that line on to the commit the latest scan reached. No commit is skipped, however long Housekeeping did not run. A finding left without a ticket holds the line back, so it comes up on every run until it has a ticket or stands in your scanner's file of known findings; one outside the default branch keeps the whole history scanned. The list's **secret scan window** line is no longer read and can be removed.
- Housekeeping now bundles the security fixes: one merge request for every advisory of a package manager, as the patch and minor updates already were, instead of one per package. A fix that breaks the tests or has no fixed version within reach leaves the bundle for a ticket of its own; a fix that needs a new major version stays in it and is named in the description. Its hidden line names the package manager, `security composer`. A list written by an earlier setup that still says "one merge request per package" for the security entry can be changed to "one merge request for all of them".
- Housekeeping's secret scan runs its scanner with the secret's value masked in the output (gitleaks: `--redact`), so the value does not reach the conversation either; a scanner that cannot mask writes to a file outside your project, read for the place and the rule only.
- A run's Status now counts a secret the scan found and left without a ticket among what waits for you, as it already counts one filed as a ticket.

## [0.15.0] - 2026-12-26

- Housekeeping works from a list in your repository instead of a ticket per cycle: each run checks the list — security advisories, patch and minor updates, major upgrades, the upgrades you add — and works one thing in one merge request, a security fix per package, a major upgrade per package and version, the patch and minor updates together. It keeps no dates: what is due is what the checks report, less what has a merge request open or was turned down, so it can run daily. Nothing that changes a dependency is worked before the Safety Net is in place. The Housekeeping ticket now only collects refactoring ideas. The secret scan covers the recent commits on every run and the whole history once. A run that finds the older template moves it over in a merge request of its own.
- Housekeeping recognises Renovate and Dependabot. Where one of them covers a package manager, the suite proposes no updates or major upgrades there and leaves them to the bot; a security advisory the bot has no pull request for still gets the suite's fix. A bot pull request whose checks are red is replaced: the suite makes the same update on a branch of its own, makes the code fit, and opens a merge request that names the bot's pull request. The bot's pull request is never pushed to, commented on or closed; the closing report reminds you to close it once the replacement is merged.
- Housekeeping takes a security fix to the newest version the constraint allows, and an update that goes through only with a vulnerable version may carry an advisory exception: one advisory by its ID, with a plan or a reason, set only by a human and never removed by the suite on its own. Housekeeping branches without a ticket are named `housekeeping/<kind>-<subject>`, a target with neither `AGENTS.md` nor `CLAUDE.md` gets a new `AGENTS.md` for the ideas line, and a run alone judges Safety Net from the tracker, treating it as unfinished until every Stage is known. A run's Status counts every merge request of the suite in review it saw, the tickets it filed for a decision and files left to commit. The onboarding looks for tickets to mark only where an existing section lacked the mark, and the tooling re-check proposes a new ticket for a Stage whose tool went missing.
- The onboarding proposes setting Housekeeping up, right after its summary: the list, the Housekeeping ticket for ideas and the line for your `AGENTS.md`, left in your working tree beside the tracker file to be committed with it. It scans nothing; the first Housekeeping call does. Declined, a later run proposes it at Track choice.
- Two optional bullets in the tracker file. **CI** says that CI starts only by hand (`started by hand`) or that there is none (`none`): the suite then reads and waits for no CI, the review's own checks are the gate, the Driver with `merge` merges on them, and every report says that CI did not run. **Check a ref** names a command that runs the project's checks on a branch in isolation; the review uses it, and without it the review takes down the worktree and services it set up. The onboarding asks about either only where the repository hints at it, and a merge request that never had a pipeline has the report propose the **CI** bullet.
- The independent review of a merge request runs again every figure and every claim about a tool's behaviour that the description or a suite comment rests on, keeping before and after apart, and names what it could not check. After a rework it reviews only what changed since its earlier verdict, which now names the commit it read, and confirms each earlier finding fixed by reproducing it. Texts the suite posts give a figure with what it counts and, where the change moves it, the value before and after.
- A run's own review of its branch now says that a small diff, one configuration line or tool output alone, is reviewed all the same: the review is short, not skipped.
- A run that opened its merge request on a forge now checks out the default branch again once the merge request's checks are read, as a run without a forge already did. The Driver's check after each run therefore names a branch left checked out only when a run broke this.
- After each run the Driver checks that the default branch is checked out as well as that the working tree is clean. A run that left another branch checked out on a clean tree is set right: the Driver checks out the default branch again and names the branch in its status. A rule the Driver hands a subagent that forbids something now also names the way to take instead.
- PHPStan now analyses the tests at the level of the code. A new setup takes every autoload and autoload-dev directory into `paths` from level 0. A project that analysed only its code gets the Guardrails ticket "PHPStan Tests: analyse the tests" once level 6 is reached: one merge request adds the tests to `paths` and their findings to the baseline, and the level's own ticket shrinks it, each merge request showing in its diff which findings it fixed.
- The small tests' coverage ticket now names the run it measures, the one over the groups `small`, `adapter` and `intent-unclear`, and each of its merge requests gives that figure before and after with the classes left. After the sorting by size, a second merge request gives the tests of adapters their group, before any class is worked, so the distance to the goal is no longer overstated by adapters.

## [0.14.0] - 2026-12-19

- The Driver now works a project without a forge. A branch a run hands over takes the merge request's place: the Driver reviews it, reports the verdict and the commit it reviewed in its status instead of a comment, asks for rework in the next run's call, and with `merge` merges exactly the reviewed commit locally — a fast-forward or a merge commit, as Git makes it — checks that it landed, and deletes the branch. Before each round it checks whether each handed-over branch still merges.
- Where tickets are files in the repository, the suite's writes to them — claim, plan, comments, the done mark — now travel inside the commits of the branch they belong to, and reach the default branch when it is merged; the handover comment and the done mark are the branch's last commit. No file names a commit of its own branch any more, which had a run commit again and again to keep a recorded tip current. A later run finds a handed-over ticket in review by reading the unmerged branches, and without a forge a run alone now reviews its branch before handing it over.
- Autoloading now means that the project's own code lives in classes an autoloader finds, with a file of functions only as the exception, and nothing loaded by hand-written `require` lines. The project's choice of mechanism, PSR-4, a classmap or a scheme of its own, fills that role; the suite recommends PSR-4 only where there is none, and extends a mechanism already there. The PSR-4 Stage no longer moves a file as proof: existing classes are listed in the classmap where they are, files of functions under `autoload.files`, and a file with side effects when included stays until a change turns it into classes. Tests the suite writes reach the code through the autoloader or once in PHPUnit's bootstrap file, never by a path in each test, so moving a file breaks no test. The PHP Pack now describes the shape new and reshaped code takes.
- After full test coverage, the suite now proposes one more step for PHP projects: a small test of what each class should do. Every test gets a size by what it uses: small means one process with no database, network or files, medium means one machine, and large means anything beyond. Tests in `tests/Integration/` and `tests/Functional/` are no longer made medium and large because of their folder. A CI job checks that the small tests run with no database or network. The coverage of the small tests alone must then reach 100 %. Where a class has no small test, the suite writes one from what is written down about the class. If nothing is written down, it asks you and marks those characterization test methods `intent-unclear`, with the question beside them; once you write the intent down and remove the group, a later run replaces them. The test of an adapter, such as a repository or a controller, stays medium or large with the group `adapter` and counts for its own class.
- PHPUnit is made strict in three Guardrails Stages after its adoption: tests that assert nothing or print fail, then warnings, notices and deprecations the target's own code triggers, then tests run in random order. Each Stage asks only for the switches the installed PHPUnit knows, measures first, and rolls out directory by directory through a second PHPUnit config where its repairs do not fit one merge request. The coverage floor waits for the first Stage, and the strict coverage-metadata Stage also asks for `requireCoverageContribution` from PHPUnit 13.2.
- Two PHPStan extensions join the PHP Pack, neither of which writes into the baseline. The PHPUnit extension, which teaches PHPStan PHPUnit's mocks and assertions, is set up right after level 0, and level 1 waits for it, so the false alarms in the tests are gone before the levels are fixed by hand. The strict rules come from level 5 as a Guardrails tool taken in rule by rule: the rules with findings start switched off in `phpstan.neon`, marked `Not yet:` with their count and target, and a rollout takes them in one per merge request, the fewest findings first.
- Infection is now proposed without asking, once the coverage work is about to begin, and comes before full coverage: a coverage ticket's part mutates its own class, strengthens the assertions of the tests it wrote where a planted fault escaped, and names the faults left, with no score and no minimum. The minimum mutation score, its CI gate, its Ratchet and the full Housekeeping run move to a new tool on request, Infection Minimum, which alone feeds the search's evidence from escaped faults. Infection's Opener is gone. Pest's mutation testing no longer needs a minimum.
- The coverage floor picks a driver with a stable release for the target's PHP version, Xdebug where both have one, instead of defaulting to PCOV, and turns OPcache's optimizer off for the coverage run where it runs on the CLI. A merge request that changes the PHP version or the driver measures the floor again and may lower it, naming both values. The CI job prints the coverage summary. A test that needs a fake of third-party code gets an interface of the project's own with a thin adapter, tested against the real library.
- When a step makes PHPUnit stricter and has to repair existing tests, a repaired test now holds what the code does, and the merge request names every assertion it adds. A value that looks wrong is no longer bent into the test. Instead, a bug ticket is filed for you and linked from the merge request. The same happens when your production code prints something: the test catches the output, and the output stays until you fix the bug. A repaired test stays your test and is not marked as a characterization test.
- Characterization tests, a pin's and those a coverage ticket writes, now carry the PHPUnit group `characterization`, and `tests/README.md` explains the group, so a later change can find the tests that hold what the code does rather than what it should do. A run installs a package by the name its Pack gives and looks any other name up in the package registry first, never from memory, as a guard against typosquatting.
- The PHP Pack's coverage Stages now have slugs that match their names: `coverage-floor` is now `test-coverage-floor`, `coverage-metadata-required` is `test-coverage-metadata-required`, `coverage-metadata-strict` is `test-coverage-metadata-strict`, and `coverage-complete` is `test-coverage-complete`. Their tool is now `code-coverage`, named "Code Coverage". Tickets and rejections keep working because they name Stages by their names, and `.coverage-floor` keeps its name. If your own Pack names an old slug in `requires` or `waits_for`, the tooling parser now stops and names the place; rename the slug there.
- Every rule the suite switches off for now with `Not yet:`, in PHP CS Fixer, PHPMD and ESLint, now also names its target with `Recommended:`: `default` where its line is deleted when the rule is taken in, otherwise the value it is set to. A rule beside PHP CS Fixer's preset is thus switched on when taken in rather than only losing its `false` line, and the config reads as where it is heading. Lines written before keep working; the next run that changes the config adds the target.
- When the suite cannot tell which browsers your plain JavaScript must run in, it now asks on the ESLint adoption's ticket and in its merge request instead of on a later ticket for the stricter rules. That later ticket is not filed yet at that point. The question no longer holds the adoption back: ESLint is set up for current browsers. If you answer that older browsers without ES2015 must still work, the config is set to ES5 and the stricter rules are dropped, either in the adoption's merge request or later through the Housekeeping ticket.
- Eight places in the run's references that scenario plays kept finding unclear are now written down:
  - A bug ticket names the test that holds the bug by file and method.
  - A `final` class stays `final`: where a test would extend it, Extract Interface comes first.
  - Claiming a ticket needs no decision point of its own, in a Housekeeping run too.
  - A blocker a Stage only waits for is marked as such and no longer blocks once it is declined.
  - The runtime floor is the manifest's lowest version; a coverage driver is chosen for the PHP versions the local and CI run use.
  - A ticket without a Stage takes its Tool's or signal's name in its title.
  - The order of signal has a last tie-break, by path.
  - When a pin costs too much, its kind and reason go into the comment that holds the question.

## [0.13.0] - 2026-12-13

- The suite now raises test coverage instead of only keeping it from falling. In the PHP Pack, once the coverage floor and the step that has every test name what it covers are in place, a new Guardrails step, "Test Coverage: Complete", works towards 100 % line coverage, one class per merge request: first the class whose file changes most often, weighed by how many of its lines are uncovered. It brings code under test and does not reshape it. Its tests are characterization tests that record what the code does today, with real collaborators, the test database or the application's kernel where that is how the project's own tests reach it. A suspected bug is filed as a ticket for you, without the suite's mark, and not fixed. Where code gives a test no way in, the suite makes small changes that keep behaviour, like those in a catalogue after Michael Feathers, each in its own commit beside the test that needs it. Anything larger, and code that stays untestable, gets a refactoring ticket of its own that blocks only its class, and the coverage work goes on with the others; when every class left is blocked, the coverage ticket waits for those tickets, filed in one question with them.
- Every merge request that raises coverage, of whatever kind, now also raises `.coverage-floor` to the value measured, taken from exactly one green coverage run and the report it wrote, and rounded down to the decimals the file already has.
- Every ticket the suite files now carries your tracker's **Candidate** mark — on GitHub and GitLab the label `refactoring`, on local files the folder they live in — and every run lists the open tickets by it. Before, a ticket that names no tool, such as one filed for a check failing outside a merge request or the next step towards a goal, could drop out of every later run on a tracker that also holds other work. **Candidate** is now a required operation: a project onboarded before is asked for it once, the run creates the label, marks the open tickets the suite worked so far, and ends so you can commit the tracker file. A ticket you wrote is worked when it carries the mark or you name it; a ticket that waits for another brings that one along. The Driver no longer files tickets of its own; what it would file goes into its status for you.
- A run alone now has its opened merge request reviewed once more, in a subagent of its own, the way the Driver reviews it: after CI, as a person would see it on the forge. It marks the merge request ready only on a mergeable verdict, reworks it once when the review asks for changes, and otherwise leaves it a draft with a comment saying why. Under the Driver nothing changes: the Driver's review is the same one.
- A red check that a merge request did not cause no longer leads to rework that cannot fix it: the run files a ticket for the cause in the repository and the merge request waits for it as a draft, or asks you on the merge request when the cause lies outside the repository. The Driver's review gains the verdict "waiting", and never passes a merge request as mergeable while a question on it is unanswered.
- Every comment the suite posts now opens with a hidden line, `<!-- continuous-refactoring:comment -->`, and a comment without it counts as yours, whatever account wrote it. This lets the suite tell its own notes — a Driver's verdict, a reason a merge request stays a draft — from your answers and requests even when agents post with your account. Comments the suite posted before this change carry no mark and count as yours; on a tracker that shows HTML as text, such as Redmine or Jira, the mark is visible.
- The Driver takes a goal as its End, such as "until the library supports PHP 7.4 through 8.5": every run works toward it, filing the next step as a ticket where no open ticket leads there, and the Driver ends once nothing toward the goal is left but merge requests it found mergeable, listing those for you to merge. A single run takes a goal in its call too.
- A Driver with a goal now ends right after the review that finds the goal's last merge request mergeable, instead of waiting a cadence and running another round to notice it.
- A run now says which writes may come before its first decision point. A ticket you name in the call counts as chosen, so the run assigns it to itself without asking. A plan already on the ticket that still stands is built without asking again. A bug found on the way is filed without asking. Everything else before the first decision point only reads.
- A ticket worked in parts, such as the coverage ticket or a baseline shrunk step by step, no longer stops every run at a question. When its last merge request was merged and delivered only a part, reconcile names it beside the tickets in review and keeps it open, instead of laying out a decision whose only answer was to leave it as it is.
- The PHP Pack's backward-compatibility check is now set up with Roave's current release, installed globally in its own CI job, instead of the Nyholm Docker images: those carry a 2023 release that ignores `.roave-backward-compatibility-check.xml`, and their GitHub Action fails Git's ownership check. Breaks the promise allows go into that file; the check is not moved to a later commit with `--from`.
- Two Investigation tickets with the same signal no longer leave the order open: the one whose files changed more often in the last 300 commits comes first, then the one that touches fewer files.

## [0.12.0] - 2026-11-17

- The suite now notices when one of its merge requests can no longer merge — a conflict after another one landed, a branch the forge refuses to merge while behind, or CI failing from an outdated base — and brings it onto the default branch itself, by rebase or merge as the project's history does it. Only a conflict that needs a decision is handed to you, on the merge request; nothing is pushed then.
- A merge request of the suite is now a draft while the suite still works on it: it opens as a draft, and becomes ready once the Driver's review passes it — or, for a run alone, once CI is green. A request for changes or a question makes it a draft again, with a comment saying why. Make one a draft yourself and the suite leaves it alone until you mark it ready or comment.
- The tooling-tree parser called without a seed now returns the tree's structure alone: its Stages, their order, the Tools and Roles. It no longer reports whether the Safety Net is fulfilled or what is workable, because without a seed nothing has been judged. That seedless answer could end a run with "Safety Net is waiting for merges" on a target whose Safety Net was met.
- A run now judges once, while building its worklist, which tool sets and tools apply to the project and the lowest runtime it allows. Deciding whether a Track was dealt with before, whether the Safety Net is fulfilled, the scan and the check before a ticket is worked all take that judgement, so a tool that does not apply to the project — a library-only check on an application — no longer counts as missing.
- An autonomous run that stops at the Safety Net now says "Safety Net is unfinished" instead of "Safety Net is waiting for merges", and lists only the Safety Net's own tickets: in review with their merge requests, blocked or waiting with their reasons. Before, merge requests of other Tracks appeared in that list. It also stops only when those tickets account for everything left: a Safety Net tool still to set up without an open ticket makes the run scan for it instead of ending.
- The suite's glossary now ships with the skills, so an agent in your project can look up what a term like Stage, Track or Opener means, and which words to avoid for it; before, the skills pointed to a file that never reached your project.
- A tooling Track is now scanned for the tools nobody has filed yet as soon as none of its tickets can be worked; before, a single open ticket — one waiting for your merge or your answer, say — kept tools like PHPMD or the coverage floor from ever getting a ticket until that ticket closed.
- The Driver now names how it ends its timer in Claude Code when it stops, so a session that has stopped is not woken again.
- A scan that finds a tool already in place, with no ticket about it, now files one and closes it at once as done, naming what it found. Before, nothing on the tracker showed the tool was dealt with, so the same scan ran again on every run and found nothing new.
- On a tracker whose search does not reach comments, a run now also reads the comments of the open tickets and of the ten tickets closed last when it looks for a plan's note that a tool you can ask for would have paid off. Before, that note was found only through the plan's merge request, so a target without merge requests, or a note in an open question, missed it.
- Two parts of the run's references that only some runs need now live in files of their own: how a baseline ticket is planned part by part, and the tracker file templates with the bullets a target chooses. A run reads about 1,350 words less on a typical path; the wording is unchanged.
- The paragraph on how a decision point is laid out, repeated at the top of eleven references, is now a one-line pointer to the run's own rule. Every skill file now has a word budget that the validator checks; growing past it means raising the number on purpose, in review.
- A JavaScript Pack joins the PHP and Twig Packs: where a project has JavaScript of its own, the suite proposes ESLint with its recommended rules, records today's findings with ESLint's bulk suppressions, clears them part by part, and then takes in `no-var`, `prefer-const` and `object-shorthand` rule by rule. All of it is Guardrails work, so a frontend without a linter never holds the Safety Net back. TypeScript is not covered yet.
- A Pack can name the Packs it follows: the JavaScript and Twig Packs come after the PHP Pack, so a PHP application takes its PHP Guardrails before ESLint and Twig, instead of whatever the Pack names' alphabetical order gave.
- Where a frontend must still run in browsers without ES2015, the ESLint rollout of `no-var`, `prefer-const` and `object-shorthand` no longer applies: the config sets `ecmaVersion` to 5 and carries no rule waiting to be taken in.
- The known limitations explain why ESLint is proposed only once the PHP Safety Net is in place, even where PHP only builds the site, and how to lint a frontend sooner by naming the Guardrails Track.
- A static site whose only PHP file is a Deployer recipe, with no `composer.json`, no longer counts as a PHP project: the suite proposes none of the PHP tools there.
- A scan that runs because a tool was never dealt with now judges only such tools, and takes the rest from the tickets; a scan you ask for still judges them all. Filing no longer mistakes a sibling's ticket ("ESLint: clear the suppressions") for the one it is about to file.
- A ticket worked in parts, such as one that takes in a linter's remaining rules one by one, no longer keeps the rest of its Track from being filed: once it has delivered a part, the run looks for tools nobody filed yet beside it. Such tickets now share one name, the baseline ticket, whatever their list is: a PHPStan baseline, ESLint's suppressions, or rules still marked `Not yet:`.
- Tickets whose merge request is still in review are named in one line when a run starts; they ask nothing of you, and the run goes on.
- A ticket worked in parts, such as shrinking a baseline, now goes through the question of who plans like any other ticket. When you are asked, the suite recommends its own planning for it, since it knows how a part is cut; a planning skill of your project stays an option, and a call that names one is followed.
- A scan now files tickets only two steps ahead along a chain of tools that block one another: with PHPStan Level 6 in review it files Level 7, not Levels 8 to 10. The scan report names what lies further ahead in one line, and a later scan files it once the steps before it are done, or at once if you name it in the call. A tool's rollout ticket is titled "<Tool>: take in the remaining rules" also when it is filed before the tool is set up.
- A rollout part that sets up or takes down its rollout file now says what it holds, with every commit staying green: setting up and taking down the rollout file, its cache entry and its CI step are commits of their own, typed by hand, and switching a rule on goes with the tool run that satisfies it, so a reviewer still checks the reformatting by one pattern. A rule one part takes in whole gets no rollout file at all, and an earlier plan for a rollout part stands while its rule and paths are still not taken in.
- When only one ticket is workable and nothing is to be closed, picking it is still a decision point: you can decline its Stage, Tool or Role, or end the run, instead of working it.
- A run's closing **Status** line now says what it counts as waiting for you: every merge request in review and every unanswered question of the suite the run came across, its own among them. A Housekeeping ticket that is not due yet is not counted.
- The rollout Stages of PHP CS Fixer and PHPMD are now named as their tickets are titled — "PHP CS Fixer: take in the remaining rules", "PHPMD: take in the remaining rules" — as ESLint's already was, so a run finds an open rollout ticket by its Stage's Name.
- Selection now says which parser call its check for what the runtime blocks reads: a seeded call the run already made, or else one of its own with the Packs, the Stages that do not apply and the runtime.
- A tool's own commit now says what it may hold beside the tool's changes: the configuration line that switches them on, and no code typed by hand.
- Under strict coverage metadata, integration and functional tests now carry their size (`#[Medium]`, `#[Large]`) and no `#[UsesClass]` list, wherever they live: an extract adds a used class only to unit tests, and a project whose integration tests carry such lists gets a ticket to remove them.
- Maintainers now keep a record of what the suite has done on real targets, path by path and anonymised, filled from the closing step every field eval gains; a miss found in the field becomes a ticket and a scenario.
- The field record now holds what the suite has done on real targets since 0.5.0: three anonymised environments, among them GitLab, a library with a BC promise and a second agent, and what no field run has shown yet.
- Every scenario now names the skill files it tests, so a maintainer who changes one of them knows which scenarios to play before the change merges; the validator checks that the line is there and that its paths exist.
- Maintainers now play the scenarios with a runner skill of this repository: each play goes to a fresh player that never sees the expected behaviour, and a separate fresh judge holds its record against the list line by line; every scenario has been played once this way.
- A change to the skills now plays, before it merges, the scenarios whose expected behaviour it touches, and its pull request names those it left out and why.

## [0.11.0] - 2026-11-03

- **Breaking:** `/continuous-refactoring` is now the **Driver**: it works round after round by itself, each a run, its review and any rework, 30 minutes apart, and stops after five rounds or at more than three open merge requests. It merges nothing unless the call says `merge`. One run is now `/continuous-refactoring-run`, unchanged otherwise, and the references moved with it. To upgrade: add the third symlink, `skills/continuous-refactoring-run`, beside the other two; move any call that means one run, a scheduled job above all, to `/continuous-refactoring-run`; in a Pack of your own change the `$schema` line to the new path. The line "Used by `/continuous-refactoring`" in a tracker file already written is harmless and can stay.
- Onboarding no longer asks for the BC promise, and a run no longer asks for it at its start. The BC promise is now a tool on request of its own: the first time a plan keeps an old API only because the promise is open, the next scan files a ticket with what it found, or a draft that answers the usual questions of such a promise from the project's code and leaves open what only the human can say. The human's answer on that ticket decides; an autonomous run never answers it.
- The **BC promise** bullet may now name a page on the project's website, and it may list several promises, each with its scope: a folder of the code or a surface such as the PHP API, an HTTP API or the command line. Where two cover the same code, the stricter one applies; code none covers stays covered. A page that cannot be read leaves its part unsettled for that run, with a finding.
- A tool on request can now come up by itself, once, as a question: its Opener is the situation in which it would have paid off. A plan that meets it notes the Opener under its decisions, and the next scan files a ticket asking whether to set the tool up. The ticket waits for a human's yes, in an autonomous run too, and until then holds no Track back. A rejection keeps the tool from being offered again.
- Semgrep, Psalm's taint analysis and Infection can now come up by themselves, once, as a question. Semgrep and the taint analysis come when a plan fixes a security problem found by reading the code: an injection goes to the taint analysis where PHPStan Level 4 or Psalm is reached, anything else to Semgrep. Infection comes when a plan finds tests that run the code it changes but check little of it. Secret Detection stays on request only.
- Roave's backward-compatibility check now applies per part of the BC promise: when only some parts follow semantic versioning, the classes of the others are ignored, each entry commented with its scope. When Rector's type coverage takes its BC-safe path only because no promise is recorded, the plan notes that, and the next scan asks the human to set the promise up.
- A call can now build a Pack of your own: `/continuous-refactoring-run a Pack of its own for Deptrac` skips the worklist and the Track choice, proposes the Tool, its Role and its Stages, checks the Pack with the parser, and ends with one merge request. The parser's `--own-pack` now takes a relative path against the target, as documented, not against the working directory.
- The tracker file may live elsewhere: name it in your `AGENTS.md` (or `CLAUDE.md`), in your own words, and the suite reads and writes the `## Refactoring operations` section there. Without such a line nothing changes. A file named outside the repository ends the run.
- The reviewer-loop playbook is gone: it was a tool for developing the suite, not for a project using it. Reviewing inside a project is the Driver's job.
- The suite now installs with the `skills` installer: `npx skills@latest add https://github.com/Art4/continuous-refactoring/tree/0.11.0/skills --skill '*' -a <agent>` copies exactly the three skills of that version into the target, for OpenCode, Claude Code, Codex and other agents, and an upgrade runs the same command with the new version. A Git checkout with symlinks still works; check out a release tag instead of following `main`.

## [0.10.0] - 2026-10-28

- Semgrep and Psalm's taint analysis are no longer proposed to every project: they are now set up only when you ask for them, by naming one in the call ("set up Semgrep") or by asking for a scan including the tools on request, and each scan report names what is available. Composer Audit is no longer a tool to set up: the first Housekeeping template now carries a recurring dependency audit for any package manager, an existing template gains it on its next cycle, and an open "Composer Audit" or "PHP Version Floor" ticket is offered for closing with a note saying what took its place. The diagrams under docs/tooling now show a tool's status as the outline of its steps — dashed for on request, dotted for recognized — with a legend below.
- Secret Detection is now set up only on request, and the secret scan over the Git history no longer waits for it: Housekeeping uses your project's own secret scanner, or runs one of its own (gitleaks, for instance) without adding anything to your project. A forge's push protection for secrets now counts as Secret Detection being in place, and the scanner's findings no longer feed the Security signal of restructuring candidates.
- Mutation testing joins the tooling, on request: ask for Infection and the suite sets it up after your coverage floor, with a minimum score that only rises, a pipeline check on the changed files and a full run in each Housekeeping cycle; the faults your tests miss then point the search for restructurings at code that is run but not really tested. A project that already runs Pest's own mutation testing has it in place. A tool on request that needs a newer PHP than your project allows is no longer reported as out of reach until you ask for it.
- The suite now asks whether your project promises stability to code outside it — your package's users, your application's addons — and records where that promise is written (or that there is none) in `docs/agents/issue-tracker.md`. Onboarding asks it; a project onboarded before is asked once at the start of its next run. Code the promise covers is restructured with old and new side by side and the old path deprecated the way your promise says; its removal is proposed as an ordinary ticket, never made by a refactoring.
- A project whose BC promise follows SemVer and that has tagged a release now gets Roave's Backward Compatibility Check in its Safety Net, run in CI from its Docker image, before the suite's restructurings start. Rector's type coverage waits for it, and where your promise covers extending non-final classes it takes the BC-safe `art4/rector-bc-library` set instead of Rector's own, so an added type does not break a subclass in someone else's code.
- After the coverage floor, the suite now proposes two more steps for PHP projects: every test says which class it covers, and then — on PHPUnit 10 or newer, not on Pest — also what it only uses, so coverage counts only what a test means to test and a class without a test of its own shows up as untested. Integration and functional tests are marked as medium and large tests and need no list of what they use. The merge request writes the tests a class lacks; where that does not fit, it sets the coverage floor once to the newly measured value and says so. A Pack of your own whose Tool gains a second Stage is now told to rename the Tool, not the Stage, so tickets and rejections on record keep their name.
- Rector's PHP set now goes up to the PHP version your `composer.json` declares and never above it, and the "PHP Version Floor" step is gone: the suite no longer raises your declared minimum PHP after rewriting the code for a newer one. A rejection of that step you recorded earlier is ignored.
- PHPStan Level 4 now waits until Rector Dead Code is decided, and Level 5 until Rector Type Coverage is, so the rewrites shrink those levels' baselines before they are fixed by hand; Rector's PHPUnit Set is now a Guardrails Stage and no longer holds the Safety Net back.
- A Stage's `after` field in a Pack is now named `waits_for` ("B waits for A"), and the generated tooling tables call the column "Waits for". A Pack of your own that still says `after` is refused with a message asking you to rename the key.
- A structural change that creates a new class or other type reachable from outside now gives it a test of its own, written first, instead of relying on the old code's test staying green; and before opening a merge request a run now executes every gate your CI applies to the whole project, such as a coverage floor, in full, naming any it cannot run locally.
- A run whose call names a ticket now looks at that ticket alone: it no longer searches every open ticket first, and reconcile checks only that ticket's merge request, so it writes nothing to tickets you did not name.
- An open question on a ticket now ends at the first comment that is neither the suite's plan nor another of its questions, whichever account wrote it, and an answer that declines the ticket is recorded as a rejection.
- A proposed tool whose judgement stays open is now filed with its question as an open question on the new ticket, so an autonomous run no longer leaves it unfiled and raises it again on every scan.
- An agent may now start `continuous-refactoring` by itself, as it already could `continuous-housekeeping` — for example one that hands each run to a subagent and reviews its merge request before calling the next.
- A new Driver playbook describes an agent that calls runs one after another, each in a subagent of its own, reviews and merges each merge request in between, and asks you only where a decision is yours — with a prompt to copy into your project.
- Known limitations now name two effects of letting an agent drive runs: its comments on a waiting ticket count as your answer, and a run inside a subagent does every step in its own context.
- `docs/adr/README.md` lists every decision with its status — in force, amended, superseded in part or superseded — generated from the ADRs' banners, which the validator now keeps consistent on both sides of every relation.

## [0.9.0] - 2026-10-21

- The tooling tree is now Roles, Tools and Stages delivered in Packs: a project on Psalm is no longer offered PHPStan, a project that is not PHP can have a fulfilled Safety Net from the language-neutral tools, a rejection can name a whole tool or role, and a tool the suite learns about later is picked up on the next run.
- The tools the suite knows are now drawn for humans: `docs/tooling/` lists the Roles and, per Pack, the Tools and Stages with a diagram of what requires what. The pages are generated from the Packs, and the validator now fails on a Pack that breaks its schema, is not in the fixed form, has two recommended tools for one Role, names a missing details file, or whose page is out of date.
- The prose for a tool now sits beside its Pack: the generic Pack's tools, the suite's two prerequisites and the smaller PHP tools moved to `packs/<pack>/<tool>.md`, without the history of how they used to be wired. The PHP Pack also knows Laravel Pint and Easy Coding Standard now: a project on either has its code style settled, and PHP CS Fixer is not proposed to it.
- The last tool files (PHPStan, Psalm, Rector) moved into the PHP Pack and lost the description of how the tools used to be wired; the two tooling-tree documents are gone. Every tool now has one file beside its Pack, and the Pack pages under `docs/tooling/` link to it.
- A project can keep a Pack of its own for tools the suite does not know: a `pack.json` and a file per tool, named in a new optional **Tooling Pack** operation of its tracker file. Its steps are proposed like the suite's own; it can add tools, steps and roles, never redefine the suite's, and a clash ends the run's tooling step with an error that names both places. A Pack now names a scope (PHP, Twig, …): tools take each other's place only within a scope, so a code-style tool for Twig no longer competes with one for PHP. See the new playbook on adding a tool of your own.
- A new Pack for Twig in PHP projects: it applies when the PHP project requires `twig/twig` (the file extension of the templates does not decide) and brings Twig-CS-Fixer for the Code Style of the templates and TwigStan for their Static Analysis. Both stand beside the PHP Tools and do not take their place.
- PHP_CodeSniffer is now a recognized Tool for the Role Code Style: a target that runs `phpcs`/`phpcbf` has the Role filled, so PHP CS Fixer is no longer proposed on top of it.
- The PHP Pack Stage "PHP Minimum Version" is now called "PHP Version Floor", matching its Role Runtime Floor and the terms Floor correction and Floor raise; its slug `php-minimal-version` is unchanged.
- Psalm Taint Analysis is now a Guardrails Stage instead of a Safety Net one: its findings can need a restructuring to fix, and that restructuring waits for the Safety Net, so the Stage no longer holds the Safety Net back and no longer has to be skipped to pass it.
- Twig-CS-Fixer is now a Guardrails Stage instead of a Safety Net one: a style pass over Twig templates no longer holds the Safety Net, and with it every PHP Guardrails Stage, back. TwigStan still waits for it.
- In the PHP Pack diagram, the Static Analysis Role now sits inside the Safety Net group instead of outside it.
- PHP CS Fixer now comes in two Stages, so a project with thousands of files gets its code style in merge requests a person can review. The adoption (`php-cs-fixer-adoption`, renamed from `php-cs-fixer`) pins a PER Coding Style version, proposes a list of extra rules you may decline, checks the project's lowest PHP version, and takes in as many rules as one merge request can carry; it alone releases Rector. The new Guardrails Stage `php-cs-fixer-rollout` takes in the rules left `Not yet:` one at a time, path by path, through a second config file, as the ticket "PHP CS Fixer: take in the remaining rules". A Housekeeping line looks for a newer PER Coding Style version.
- PHPMD no longer starts with a baseline: the limits of its metric rules are set to the worst value the code has today, with a comment, and fall whenever a refactoring removes that worst value. Deliberate exceptions are suppressed at the code with a reason, the five rule sets (now with `design`) are the default, and a project that already has a PHPMD baseline gets one merge request that replaces it.
- PHPMD now comes in two Stages, like PHP CS Fixer. The adoption (`phpmd-adoption`, renamed from `phpmd`) installs the tool, sets the limits, takes in the rules one merge request can carry and adds the CI job; rules left `Not yet:` no longer keep it unfulfilled. The new Guardrails Stage `phpmd-rollout` takes in those rules one at a time, as the ticket "PHPMD: take in the remaining rules". A rule too large for one merge request is taken in directory by directory through a second ruleset, `phpmd.rollout.xml`, which CI runs over the directories already done, so they cannot slip back before the rule is in everywhere.
- A Stage's `after` may now name a Role as well as a Stage. The Rector Stages wait for the Role Code Style instead of PHP CS Fixer's adoption, so the tooling diagram shows PHP CS Fixer, Laravel Pint, Easy Coding Standard and PHP_CodeSniffer feeding one Code Style node that Rector waits on. When Rector is released does not change: a Role counts as decided once it is filled, or once every Tool that could fill it is decided. A target's own Pack can use the same form.
- The suite no longer names one agent's question tool: it asks for the environment's multiple-choice question tool (Claude Code, Cursor and OpenCode each have one under a different name) and falls back to numbered options in chat when there is none, so questions are shown in Cursor and OpenCode too. A tool reply that no human gave counts as unanswered.
- A new optional operation, **Ready after plan**, lets a target mark a ticket ready for implementation (for example a label or a board column) right after the suite posts a plan on it. Without the bullet nothing changes.

## [0.8.0] - 2026-10-17

- A structural refactoring ticket now starts with a Pinning Test — a test that holds today's behaviour and passes before any restructuring — which the plan names, the review checks, and the merge request reports; where none can be written at a reasonable cost, the run asks instead of restructuring unchecked.
- For a restructuring that reaches over several steps behind one edge, the plan can pin the behaviour with a script that runs the old and the new code on the project's own sample inputs and compares the outputs; the merge request says on how many inputs they agreed.
- A structural refactoring now has to make the code easier to follow: the review takes off any change that lowers the reader's effort nowhere, and the run ends without a merge request when none is left. Judgement aids — reader load, the Strangler Fig, the technique vocabulary — now live in their own principles reference, apart from the few binding rules.
- Plans now tell apart an API someone outside depends on (replaced piece by piece, old and new side by side) from an internal one (all callers moved and the old API deleted in one step), remove dead code before reshaping, and every rename is searched for across strings, docs and configuration.
- When a restructuring renames, moves or deletes something that can be referred to from outside the tested interface, the merge request now states the one fact the change is safe because of and how far it was proved — or that it is not proved.
- A plan for a tooling ticket now estimates how big its merge request would be and, where a person could not review it, is cut into parts at a seam of kind or risk, each worth merging alone.
- The suite's own review now sorts its findings into fix, note and dismiss: what the plan cannot fix is named in the merge request, a dismissal carries its reason in the closing report, and a finding against the plan is never dismissed.
- When a run works a ticket that already has a merge request, it now sorts the review comments instead of fixing all of them: a bot's comment is checked and then fixed, dismissed with a reason, or asked about (security, data and permissions are always asked); a person's comment is fixed or answered, never dismissed; each handled comment gets a short reply, and threads are left for the reviewer to resolve.
- A run now stops when the same failing check or review finding survives two fix attempts: the branch stays local, the ticket gets an open question in plain words, and no check is deleted, loosened or ignored to get green.
- The design now settles a question about behaviour, output or timing by running something harmless instead of asking you, and a run's closing report opens with how many things wait for you and says what is recommended and what happens if you do not answer.
- A PHPStan baseline ticket's merge request may now add a new baseline entry as long as the baseline gets shorter overall, and names it; a finding to ignore for good, or a baseline that would not get shorter, becomes an ignore rule in `phpstan.neon` only after the human allows it.
- Contributors are told to turn a rule that is broken twice into a check, and the validator now checks that README and docs cite no ADR or PR numbers and no scratch files.

## [0.7.0] - 2026-10-14

- **Breaking, for 0.7.0:** the suite is rebuilt around one **run** of decision points, with all state in your tracker and forge. `/continuous-refactoring` now leads from your open refactoring tickets to one opened merge request and, at every step — reconcile, Track choice, scan, filing tickets, selecting, design, implementation, merge request — shows what it found, the options and one recommendation. By default you decide each time; say in the call that it should do the run itself ("do it yourself"), or mid-run "carry on yourself from here", and it takes its own recommendations. The call also takes a Track, a ticket or a restriction ("only the Rector tools") in your own words. The suite keeps no state of its own any more: the config file, the bookkeeping document (local and remote), `Ticket-create-mode`, `MR-create-mode` and the Track cadences are gone, and so are the limits of two open merge requests and five open candidates. Tickets are found by their subject instead of a fixed label or title, a ticket you wrote yourself is picked up through a **Candidate** mark or by naming it, and a Track is scanned once — afterwards its tickets are the record. Where your project has its own skills for planning and implementing, a run recommends those and uses the suite's procedures as a fallback. Housekeeping is now one standing ticket made from a template in your repository, with a rhythm you choose, refactoring ideas left on it as comments, and its own command `/continuous-housekeeping` that can be scheduled and that an agent may start by itself. The suite is two skills, `continuous-refactoring` and `continuous-housekeeping`; the nine others are removed. The operations in `docs/agents/issue-tracker.md` change their cut: **Search** is new and required; **Rejected**, **Blocked by** and **Housekeeping** are new and optional; **Bookkeeping**, **Filed date** and **Comment author and time** are removed.

  **A project onboarded on 0.6.0 needs three steps.** (1) Run the onboarding again: call `/continuous-refactoring`, which adds **Search** to your `## Refactoring operations` section and removes the bullets that no longer exist. (2) Delete the suite's old files under `.scratch/refactor/` — `config.md`, `bookkeeping.md`, `merge-requests.md` and the folder `out-of-scope/`; they are no longer read. Tickets kept as local Markdown files under `.scratch/refactor/issues/` stay. To keep your old rejections where they are instead of deleting them, name that folder under **Rejected** in the section (a rejection that should come back by itself once a PHP version is reached needs a line `Blocker: PHP >= X.Y`). Where the bookkeeping lived in a tracker issue, close that issue. (3) Remove the symlinks of the removed skills from your skills folder: `refactor-loop`, `refactor-scan`, `refactor-prioritize`, `refactor-design`, `refactor-implement`, `refactor-learn`, `continuous-safety-net`, `continuous-guardrails`, `continuous-investigation`. Nothing is migrated; the first scan of each Track rebuilds the worklist as tickets.
- The Housekeeping ticket's date line, template line and title are described by what they hold, not by a fixed wording: the onboarding words the Housekeeping bullet itself, and later runs read the due date and the template from the ticket in whatever words it states them.
- The suite no longer sets or reads the triage labels `needs-info` and `ready-for-agent`. Whether a ticket waits for an answer or is ready to work is read from its comments, so it works in a tracker without them. It stays compatible with other engineering skills, such as those of mattpocock/skills, and needs none of them.
- The onboarding now ends the run. Instead of offering to go on in the same call, `/continuous-refactoring` reports the onboarding as complete, points out the changes it left in the working tree (the tracker file) and recommends committing them and calling the skill again.
- The onboarding now tries its search and merge-request commands before it shows you the summary, not after writing the tracker file. When one fails, for example because your installed `glab` or `gh` is older, the onboarding asks about a working variant at that point, so the summary you confirm already contains commands that work and no second confirmation follows after writing. A run on its own takes a working variant it found itself; without one, it writes nothing and names the open question.

## [0.6.0] - 2026-10-10

- **Breaking:** the suite's state no longer lives in a committed `docs/refactoring/` folder. Your
  create-modes (`Ticket-create-mode`, `MR-create-mode`) and the pointer to the bookkeeping now sit
  in `.scratch/refactor/config.md`, and by default the bookkeeping itself in
  `.scratch/refactor/bookkeeping.md` — files the suite writes but never commits, branches or opens a
  merge request for (whether they go into Git, and how they reach another machine, is up to you).
  Focus areas and refactoring goal are now two lines you add to `AGENTS.md`. A create-mode the
  config doesn't state reads as the safe value (`ask-each-time`, `human-opens`), and candidate merge
  requests are no longer opened as drafts. An existing project runs the onboarding again: it moves
  the state from `docs/refactoring/` into the new layout and, after you confirm, removes the old
  files. The Housekeeping checklist stays at `docs/refactoring/housekeeping-template.md`.
- The suite now works with any issue tracker that `docs/agents/issue-tracker.md` describes, not only
  GitHub, GitLab and local Markdown files. Skills read a handful of named operations from a new `##
  Refactoring operations` section in that file instead of deciding by the tracker's name, and
  tickets and merge requests may live in different systems (for example Redmine tickets with GitLab
  merge requests). Onboarding offers a tracker the file already describes as its own answer, lets
  you describe another one in the interview, and no longer falls back to local files silently. **A
  project onboarded earlier needs the new section:** `/continuous-refactoring` stops with a message
  until the onboarding has been run again, which adds it. The suite no longer prescribes `Closes
  #<n>` itself — the GitHub and GitLab templates carry it.
- New: **remote bookkeeping**. Instead of local files, the bookkeeping can live in a tracker issue
  or anywhere else your project describes, and any machine with access to it picks the state up
  without a commit. The suite fetches the bookkeeping before a pass and stores it after every write;
  where it lives and how that is done is written in your project, as a **Bookkeeping** entry under
  `## Refactoring operations` in `docs/agents/issue-tracker.md`. The GitHub and GitLab templates
  bring that entry: an issue whose body is the bookkeeping, with learned rejections as comments on
  it. Onboarding offers to create such an issue, to adopt an existing one, or "as this project
  describes it", for which it proposes a description from your project's own files. The last write
  wins; bookkeeping that can't be fetched stops the pass and is never replaced on its own.
- A Safety Net or Guardrails pass no longer picks up structural candidates: an issue labelled
  `refactor:candidate` that isn't a tooling-tree node's is now worked only in an Investigation pass,
  and the closing report says how many are waiting. Candidates you label `refactor:priority` are
  still taken by any pass.
- The bookkeeping document's top-level `Pending candidates` field is gone: every candidate in flight
  is now tracked in its own Track's `Open` list. `## Investigation` gains an `Open` field for that,
  the same shape Safety Net's and Guardrails' already use, holding one entry per in-flight candidate
  of its own (structural, PHPStan baseline-shrink, or externally-labeled) — up to two, as the
  suite-wide two-merge-request cap allows. `refactor-design` appends the entry, `refactor-learn`
  removes only the one for the candidate that resolves, and `refactor-design` writes no bookkeeping
  for a tooling-tree node. `refactor-scan` resumes from the selected Track's `Open` alone, so an
  Investigation candidate is resumed only during an Investigation pass, never mid a Safety Net or
  Guardrails one. An existing document that still carries `Pending candidates` needs no change — the
  line is ignored. One edge changes: on a tracker without native labels, a hand-filed `Tooling tree:
  <Name>` issue interrupted between design and implementation is ranked again on the next pass
  instead of being resumed unconditionally.
- A flagged candidate (`needs-info`) now self-confirms when a human's newest comment on the issue
  plainly agrees with the stated default: the suite swaps the labels itself instead of waiting for
  you to also flip `needs-info`/`ready-for-agent` by hand. A comment proposing something else, or
  raising a further question, still leaves it flagged — the suite nudges once instead of skipping
  silently forever, but never applies an alternative on its own.
- `refactor-prioritize`'s "a proposable tooling-tree node is a strong default recommendation" now
  applies only when every proposal in the pool is itself a tooling-tree node. The moment an
  issue-backed candidate (structural, PHPStan baseline-shrink, or externally-labeled) is ranked
  alongside a gate like `structural-scan`, no default applies to either side — both compete purely
  on Heat, Leverage, Tooling pressure, and Risk. Previously the default let a
  permanently-or-long-proposable gate out-rank an already-filed candidate indefinitely, regardless
  of the candidate's real merit.
- The one-time exception in Track selection is gone: once the Safety Net is in place, no Track gets
  a forced turn any more. The scheduler goes straight to its ordinary order — Guardrails' first
  scan, Housekeeping's first cycle, Guardrails' backlog, then Investigation — and the Safety Net
  pass that finishes the foundation tells you that Guardrails, Housekeeping and Investigation can
  now each be run directly by naming the Track (e.g. `/continuous-refactoring investigation`). An
  Investigation candidate already in flight no longer takes passes away from a due Housekeeping or a
  workable Guardrails node.
- A Safety Net or Guardrails scan now hands its own fulfilment judgement to the tooling-tree script
  and records the script's complete ordered list — blocked nodes included — as the Track's `Open`,
  instead of reading a state the script no longer detects. Fixed alongside: a target whose
  `bookkeeping.md` had a `## Safety Net` section but no `## Guardrails` section yet was read as
  having every Guardrails node already in place; a missing Track section now means that Track never
  ran. A seed file the script cannot read now stops it with an error instead of being silently
  replaced by the bookkeeping state.

## [0.5.0] - 2026-09-24

- The PHP tooling tree's three propose-time stop conditions are now recognition-only gate nodes in the
  shipped tree (`skills/refactor-scan/references/php-tooling-tree.md`), modeled on `is-php-project`:
  `has-real-dependency` (the project has a real, non-platform dependency) gates `composer-audit`,
  `phpstan-baseline-empty` (the current PHPStan baseline is empty) gates every PHPStan level above zero,
  and `phpstan-not-psalm` (PHPStan, not Psalm, is the project's analyzer) gates the first level above
  zero. Each is never proposed — only a required parent carrying a Purpose and an agent-judged
  Fulfilment check in its tree doc — and the graph logic carries no special-case flag for these
  situations any more; what gets proposed on any target is unchanged.
- `continuous-refactoring` is now a thin dispatcher: it only selects a Track (`references/track-scheduler.md`,
  unchanged) and invokes that Track's own skill. The pass itself (scan → prioritise → design → implement →
  learn) moved into a new track-agnostic `refactor-loop` skill that requires a Track and aborts without one;
  `continuous-safety-net`, `continuous-guardrails` and `continuous-investigation` delegate to it, and
  `continuous-housekeeping` owns Housekeeping's own process with its three reference files. Only
  `continuous-refactoring` is a user entry point (`/continuous-refactoring`, with or without a Track name,
  behaves as before); the new skills are internal. See ADR-0057.
- Safety Net Track: `refactor-scan` now judges a Safety Net Track node's Fulfilment check against its
  own Purpose statement (an agent walking the tree), instead of trusting `tooling_tree.py`'s raw
  dependency-name match alone — a target already running Laravel Pint is recognized as fulfilling
  `php-cs-fixer`'s Purpose and is never proposed a redundant, possibly colliding second style tool.
  `bookkeeping.md` gains a `## Safety Net` section (`Cadence`, `Last scan`, `Open`, `Out-of-scope`),
  replacing the old `Fulfilled nodes`/global `Pending candidates` fields for this Track's own nodes;
  `refactor-learn` writes into it symmetrically — merge removes an entry from `Open`, rejection removes
  it and writes both `out-of-scope/<slug>.md` and an `Out-of-scope` pointer. A repo on the old
  `bookkeeping.md` shape runs a normal pass, unaffected.
- Guardrails Track: `refactor-scan` now judges a Guardrails Track node's Fulfilment check against its
  own Purpose statement, the same mechanism ticket 01 established for the Safety Net, applied to the
  seven nodes required on `structural-scan`/`php-safety-net` themselves (`composer-audit`, `phpmd`,
  `coverage-floor`, `php-minimal-version`, `phpstan-level-6` and above, `phpstan-deprecation-rules`,
  `semgrep`) — proposed only once the Safety Net has closed. `bookkeeping.md` gains a `## Guardrails`
  section (`Cadence: 60`, `Last scan`, `Open`, `Out-of-scope`), independent of `## Safety Net`;
  `refactor-learn` writes into it with the identical merge/rejection symmetry
  `safety-net-write.md` already established. A repo mid-migration — `## Safety Net` already closed, `##
  Guardrails` never run — runs a normal pass, unaffected.
- Dev-repo CI: `tier3` (Ground Truth) and the `roadmap` fixture matrix no longer gate `test-harness.yml`.
  Both asserted against `tooling_tree.py`'s own deterministic, hardcoded-dependency-name matching for
  Safety Net/Guardrails nodes — which tickets 01/02 (ADR-0055) made no longer the operative fulfilment
  path for those nodes — and CI has no model credentials to run the agent-judged check that replaced it.
  Both remain runnable locally via `fixtures/harness/run.sh`'s existing `--opencode` flag, the same
  local-only/advisory posture `tier4`'s non-deterministic parts, `judge`, `lift`, `agent-loop`, and
  `decision-gate-bypass` already use. `tier1`/`tier2` are unaffected and still gate CI.
- Track scheduler: the orchestrator now runs real competition between every currently-wired **Track**
  (Safety Net, Guardrails) instead of each Track deciding on its own whether it's due — a new
  Track-selection step (`skills/continuous-refactoring/SKILL.md` step 0b,
  `skills/continuous-refactoring/references/track-scheduler.md`) computes each due, `Open`-empty Track's
  `overdue_ratio = (today − Last scan) / Cadence` and hands the highest-ratio one to `refactor-scan` as
  an explicit input; a tie (or two Tracks that have never run) falls back to the fixed order Safety Net
  > Guardrails > Housekeeping > Investigation. A Track with non-empty `Open` still always has its
  existing work worked instead of being rescanned, and a human can still name a Track directly to bypass
  selection entirely. Written generically over every Track carrying a bookkeeping section, so
  Housekeeping and Investigation slot into the same mechanism later without another rework. The
  suite-wide open-MR cap (`refactor-prioritize` step 1) was already Track-agnostic and needed no change.
- **Investigation** now has its own `bookkeeping.md` section (`## Investigation`, `Cadence`/`Last scan`
  only — no `Open`/`Out-of-scope`, a structural candidate's own state still lives on the issue tracker /
  `merge-requests.md` as before) and joins the Track scheduler's real competition
  (`skills/continuous-refactoring/references/track-scheduler.md`). Its `Cadence` is always the literal
  `continuous` — no fixed interval, always due, always eligible — which makes it the scheduler's
  permanent fallback: it only wins a pass the moment no other wired Track (Safety Net, Guardrails) is
  both due and eligible, consistent with the fixed tie-break order Safety Net > Guardrails > Housekeeping
  > Investigation. `structural-scan`'s own candidate-search behavior is unchanged — only *when* it gets
  proposed changes: gated behind Investigation Track selection (`skills/refactor-scan/references/
  investigation-track.md`) instead of proposed unconditionally every pass.
- The standalone `continuous-housekeeping` skill is retired. Its process — due-check, reconciliation
  against fulfilled nodes, checklist assembly from `housekeeping-template.md`, quality gate, deliver —
  is unchanged, but now runs as the **Housekeeping Track**'s own content
  (`skills/continuous-refactoring/references/housekeeping-track.md`), triggered by the shared Track
  scheduler (`skills/continuous-refactoring/references/track-scheduler.md`) instead of its own standalone
  due-check. `bookkeeping.md` gains a `## Housekeeping` section (`Cadence`, `Last scan` only — no
  `Open`/`Out-of-scope`; swept content stays in `housekeeping-template.md`, unchanged) — a hybrid of
  Investigation's shape and Safety Net's/Guardrails' own: `Cadence` defaults to `7` (days, unchanged from
  today's default) and is hand-editable, unlike Investigation's permanent `continuous`, but there's no
  in-flight `Open` list, unlike Safety Net/Guardrails. Manual invocation of the Housekeeping Track
  directly stays possible, generalized to the same Track-name-as-argument pattern Safety Net, Guardrails,
  and Investigation already use — one shared invocation surface across all four Tracks now, replacing the
  old skill's own separate `/continuous-housekeeping` entry point. No standalone `continuous-housekeeping`
  skill remains; its `references/` (cadence interview, `housekeeping-template.md`'s own format doc) moved
  under `continuous-refactoring`.
- The Track scheduler gains a one-time exception, checked first, before any `overdue_ratio`/tie-break
  computation: the pass right after Safety Net's own `Open` first empties runs **Investigation** once
  (one candidate, fully delivered), then the following pass runs **Guardrails** once (its own first
  scan-and-clear cycle), then the pass after that runs **Housekeeping** once (its own first cycle) —
  each overriding ordinary selection for exactly that one turn, so a target sees one real piece of
  delivered refactoring value before being asked to adopt more tooling or sit through maintenance.
  Ordinary staleness-ratio scheduling resumes permanently once Housekeeping's turn completes — including
  Safety Net's own later, rarer rescans. Tracked entirely from the existing Track sections'
  `Last scan`/`Open`/`Pending candidates` state — no new stored flag: each of Investigation's/Guardrails'/
  Housekeeping's own "have I ever run" section-presence, plus (for Investigation only, which carries no
  `Open` of its own) whether `Pending candidates` still names its in-flight candidate, is what makes the
  exception fire exactly once per repo (`skills/continuous-refactoring/references/track-scheduler.md`'s
  own "One-time exception" section).
- A selected node-based Track is now worked one `Open` node per pass, top to bottom
  (`skills/refactor-scan/references/track-open-processing.md`): the topmost workable node is picked up,
  its Fulfilment check is re-run right before its issue is created — a node fulfilled by hand since the
  scan leaves `Open` with no merge request and the pass moves on — and non-workable nodes are collected
  with a reason for the pass report. Track nodes are no longer pre-filed as issues at proposal time
  (amending ADR-0047's pre-filing decision for them): the issue is created only when the node is
  actually worked, and Rank mode no longer chooses among Track nodes. Three new advisory agent fixtures
  cover the pick-up re-check (`php-track-open-hand-adopted`), the top-to-bottom order with a blocked
  node in between (`php-track-open-blocked-in-between`), and a priority-labeled issue waiting behind the
  top of `Open` (`php-track-open-priority-vs-top`).
- The Track scheduler implements Safety Net blockade, Guardrails yield, and Housekeeping preemption
  (`skills/continuous-refactoring/references/track-scheduler.md`). While Safety Net `Open` is non-empty,
  Safety Net is selected and nothing else runs — even if no node is currently workable; what it waits on
  is reported. Guardrails with a workable `Open` node is selected ahead of Investigation; Guardrails with
  `Open` non-empty but nothing workable yields, its `Open` stays as it is, and the pass report lists
  every stalled node with its reason. Housekeeping preempts Guardrails for one pass when due
  (`overdue_ratio >= 1`), then Guardrails resumes afterwards. The one-time bootstrap exception advances
  past Guardrails' non-empty `Open` — it reads only whether each section *exists*, not whether its `Open`
  is empty. Four new advisory agent fixtures exercise these rules: `php-scheduler-safety-net-blockade`,
  `php-scheduler-guardrails-stalled`, `php-scheduler-housekeeping-preempts-guardrails`,
  `php-scheduler-bootstrap-guardrails-open`.
- The Housekeeping Track's reconciliation now sweeps via agent judgement
  (`skills/continuous-refactoring/references/housekeeping-track.md`): each cycle it checks only the
  nodes that carry a `Housekeeping` field, judges each one's Fulfilment check against its Purpose, and
  appends any missing checklist line — so a tool adopted by hand, Guardrails tools included, gets its
  line even when no delivering merge request ever existed. The `Fulfilled nodes` bookkeeping field is
  retired: no skill reads or writes it any more, and a `bookkeeping.md` that still carries the old field
  is left untouched and ignored. Covered by two new advisory agent fixtures:
  `php-housekeeping-hand-adopted-guardrails` and `php-housekeeping-old-schema`.
- `skills/refactor-scan/references/tooling_tree.py` no longer detects anything: the hardcoded
  dependency-name detection and the forward-simulating `roadmap` output are deleted, and the script now
  takes a fulfilment seed (`--seed`, or the Refactoring Notes' `fulfilled-set.json`) or derives state
  from `bookkeeping.md`'s Track sections, computing the tree's graph logic only — the ordered `Open`
  backlog, workable and withheld nodes with reasons, rejection cascades, PHP-floor findings, and the
  merge-request outlook (`--unblocked-by`). The harness's `roadmap` tier and the eight
  `expected/roadmap.json` fixtures are removed with it; the drift check comparing the manual tree-walk
  fallback with the script's graph logic continues as `scripts/drift_check.py`, advisory and run
  manually (never collected by CI's `test_*.py` discovery).
- Safety Net and Guardrails Track `Open` entries now record their issue number (`- <slug> (#<issue>)`) as soon as `refactor-design` files it, instead of staying unlinked until a merge request opens or merges — closes a bookkeeping gap that previously forced `refactor-scan` to rediscover already-filed tickets by searching instead of reading the link.
- Cross-skill citations inside `skills/**` (one skill's `SKILL.md`/reference file pointing at another skill's reference doc) are now written relative to the citing file instead of the suite repo's root — the old form never resolved once a skill shipped into a target repo, forcing an agent to search the filesystem for a file it was told to consult. `scripts/validate_skills.py` now checks the new form and flags any reappearance of the old one.

    `safety-net-track.md`/`guardrails-track.md` no longer imply a node's tree-doc file can be derived from its slug alone (`php-tooling-tree/<node>.md`) — a multi-node file like `rector.md`/`psalm.md` broke that assumption and sent an agent searching for a file that doesn't exist under that name. Both now point at `php-tooling-tree.md`'s own per-node *Full definition* pointer instead, which always names the right file.
- `php-structural-scan` renamed `php-safety-net`. `CONTEXT.md` gains **Onboarding** (the bounded
  phase before `structural-scan` opens) and its narrower **Safety Net**, plus a new **Signal wave**:
  `composer-audit`/`phpstan-deprecation-rules` move out of the PHP Safety Net into the Signal wave
  (gated on `php-safety-net` closing, in addition to their existing required parent, so a rejected
  parent still permanently closes them); `phpmd`/`coverage-floor`/`php-minimal-version`/
  `phpstan-level-6` join the Signal wave the same additive way; `semgrep` is fully repointed onto
  `php-safety-net` alone (its old `composer` required parent dropped); the generic root's
  `secret-detection` now waits for `structural-scan` itself to open instead of proposing from the
  very first pass. `composer-audit`/`semgrep` also gain a Housekeeping-line fulfilment fallback (a
  committed `housekeeping-template.md` line naming the node, no CI run required).
- `phpstan-level-0` detection now falls back to `phpstan.neon.dist` when `phpstan.neon` is absent
  (PHPStan's own auto-discovery order, already honored elsewhere in this tree for
  `phpunit.xml.dist`/`psalm.xml.dist`/`phpmd.xml.dist`). `phpstan.neon` still wins when both files
  exist. Fixes a false "no level configured" report on targets that only ever committed the `.dist`
  file.
- A Track's `Cadence` can now be written with a unit — `12 hours`, `7 days`, `2 weeks`, `1 month` — or as a fixed monthly day (`monthly on the 1st`); a bare number from an older `bookkeeping.md` still reads as days, and the loop now writes its defaults as `90 days`, `60 days` and `7 days`.
- Docs refresh: README now explains the four Tracks (Safety Net, Guardrails, Housekeeping, Investigation), the dispatcher/`refactor-loop` split and the two-merge-request cap, and indexes all docs. New `docs/playbooks/tracks.md` (how Tracks are selected, the one-time exception, working open items, overrides) and `docs/architecture.md` (skill hierarchy, one pass step by step, subagent hand-back, tooling tree, loop state). The loop and Housekeeping playbooks, FAQ and known-limitations (now with a "why did the pass end without doing anything?" troubleshooting table) are brought in line with the current skills.
- The loop now says what it is doing while it runs: one sentence before and after each step (scan, ranking, design, implementation, recording), and a separate line for every change it makes in your repository — an issue created, a branch pushed, a merge request opened. Housekeeping reports the same way.
- Onboarding is now its own first step of `/continuous-refactoring`: on a project with no `bookkeeping.md` the very first output says onboarding is starting, a short interview (tracker, merge-request mode, where the Refactoring Notes live — plus a one-time "stop and set up the engineering skills, or continue?" question when their issue-tracker and triage-label files are missing) runs inline, the setup files are written (`bookkeeping.md` last) and the invocation ends with a closing text: commit the files, then run `/continuous-refactoring` again to start the first scan. No scan subagent, issue, merge request, branch or forge action is involved, and no label is created on GitHub/GitLab (the closing text lists `gh label create` commands for GitHub). `continuous-safety-net`, `continuous-guardrails`, `continuous-investigation` and `continuous-housekeeping` now abort with a pointer to `/continuous-refactoring` on a project that was never onboarded. The tooling-tree node `loop-config` ("Refactoring Config") is renamed `onboarding-setup` ("Onboarding Setup"); targets with an old-style `loop-config` candidate already open are not migrated.
- The `bookkeeping.md` the onboarding writes is now titled `# Refactoring Bookkeeping` (was `# Refactoring Loop Config`); existing files keep working unchanged. On an already-onboarded project a pass no longer says anything about onboarding.
- `refactor-scan`'s tooling-tree step now applies `php-tooling-tree/psr-4.md`'s own judgement call
  before treating a non-empty `unwired_entry_points` result as real unaddressed work: files that never
  reference the target's own PSR-4 root namespace and are self-evidently dev/CI/build utilities are
  exempt. Fixes a false "PSR-4 autoloader not wired" report on targets (e.g. Laravel-style repos) whose
  entry-point sweep also picks up framework config/migration files that were never meant to require
  the autoloader themselves.
- The retired `Fulfilled nodes` bookkeeping field is removed from the documented schema and from every fixture and harness check. Nothing changes for a `bookkeeping.md` that still carries it: the block is ignored, and can be deleted by hand at any time.
- New `Ticket-create-mode` setting (`autonomous`, or `ask-each-time` to be asked before a ticket is created), asked in the onboarding interview right after the tracker. Only the loop creates tickets now — the steps that propose candidates hand it drafts — and with `ask-each-time` it asks once for the batch of proposed tickets and once for the candidate it chose; a refused or unanswered ticket ends the pass without writing anything. A missing field means `autonomous`, so existing targets behave as before.
- `Create-mode` is renamed `MR-create-mode` (values unchanged) — it only ever governed how merge requests get opened. An older `bookkeeping.md` with the old name is still read, and renamed on its next bookkeeping write.

## [0.4.0] - 2026-09-15

- `refactor-prioritize` now selects and minimally files a structural or PHPStan-baseline-shrink
  candidate itself (a second, fresh dispatch — "Select mode"), the moment one is chosen — visible
  on the tracker right away instead of only once its full plan is finished. `refactor-design`
  grounds and grills that already-filed candidate afterward, adding the plan as a comment rather
  than filing a second issue. (#63)
- `refactor-prioritize`'s Select mode now files every genuine structural/PHPStan-baseline-shrink
  candidate it finds, not just the strongest — sorted into a `refactor:priority` tier (Security or
  Blast-Radius-of-inaction signals, exempt from `refactor-scan`'s backlog cap) or the ordinary
  capped tier. New `signals.md` catalogues seven additional Signal factors (Security, defect
  density, blast radius of inaction, understandability, observability, domain/business criticality,
  timing) used only in Select mode's own candidate search and ranking. `CONTEXT.md` gains a
  `Signal` glossary entry; `docs/playbooks/loop.md` introduces "Safety Net" as a human-facing
  reading aid for the existing tooling tree. (#64)
- Two new Signal-producing tooling-tree nodes — `phpmd` (PHP tree) and `secret-detection` (generic
  root) — are real, adoptable nodes now, not just `signals.md` documentation; once adopted,
  `refactor-prioritize`'s Select mode reads their real tool output for the
  Understandability/Defect-density and Security factors instead of the generic recognition method.
  Neither carries a `resolved` edge into `structural-scan` — adopting them enriches candidate
  selection, they never gate structural work. Node docs gain an optional `Signal` field (mirroring
  the existing `Housekeeping` field). Three PHP-tree edges simplified: `test-runner-if-missing`
  drops its direct `php-structural-scan` resolved edge (`ci-runner` already gates `structural-scan`
  independently); `php-cs-fixer` drops its own direct resolved edge in favor of a new `recommended`
  edge into `rector-php-set`; the PHPStan level chain's resolved-leaf moves from level 10 to level 5
  (its first structural fork point), leaving levels 6–10 ordinary, non-gating, still-proposable
  nodes. (#65)
- `php-minimal-version` no longer proposes raising `composer.json`'s declared PHP floor beyond what
  the codebase's own code already requires — only a Floor correction (bringing the declared floor
  in line with syntax `rector-php-set` has already landed) is ever auto-proposed now, never a Floor
  raise (committing the application to a newer PHP than its code currently needs, a real breaking
  change). `CONTEXT.md` gains `Floor correction`, `Floor raise`, and `Breaking change` glossary
  entries. (#67)
- `psr-4` now also wires Composer's autoloader (`vendor/autoload.php`) into the target's own
  composition root (or every entry point when there's none), on top of its existing check that the
  mapping mechanism actually works — closing the gap where a target could adopt PSR-4 yet keep
  loading classes by hand indefinitely. `CONTEXT.md` gains `Entry point` and `Composition root`
  glossary entries. (#68)
- `refactor-scan` now runs a one-time full git-history secret scan once `secret-detection` is
  fulfilled, reusing the same scanner already gating CI and its own baseline mechanism to avoid
  re-filing known findings — each new finding becomes a `refactor:priority` candidate issue (the
  secret's value redacted), filed by `refactor-learn`. (#71)
- New `coverage-floor` tooling-tree node (PHPUnit child, Signal-producing — no `structural-scan`
  gating): measures test coverage against a self-tightening ratchet committed to the target repo
  (`.coverage-floor`, only ever rises via a normal reviewed commit, never auto-bumped by CI) instead
  of a fixed percentage. Driver-agnostic — PCOV is the adoption default, Xdebug works too. (#72)
- New `semgrep` tooling-tree node (OWASP Top 10 static analysis, Signal-producing — no
  `structural-scan` gating): complements the existing `psalm-taint-analysis` node rather than
  duplicating it (crypto misuse, misconfiguration, and logging-gap categories taint analysis
  doesn't reach on its own). No separate manual security checklist — the tool's own CI-gated
  findings supersede it. (#73)
- `psr-4`'s autoloader-wiring check now reports exactly which entry points still need
  `vendor/autoload.php` wiring instead of only a boolean — a tooling-tree node's own generated
  CI-helper script can structurally never need it, and telling that apart from genuine unaddressed
  application work is now a documented judgement call, not a guess the parser itself makes. (#74)
- The suite now has an official website, [continuous-refactoring.de](https://continuous-refactoring.de/),
  linked from `README.md` and set as this GitHub repo's homepage URL. (#75)
- Every currently-unblocked tooling-tree node now gets a minimal candidate issue filed as soon as
  it's proposable, not just the one the loop picks to work on next — giving a human a chance to
  comment or reject a proposed tool before any implementation work is spent on it. `loop-config`'s
  own onboarding interview now summarizes the concrete decisions and actions about to happen before
  writing anything; a cold-start pass on a target with no Refactoring Notes yet skips straight to
  proposing `loop-config` instead of walking the whole tooling tree first. (#76)
- `Skip streak` is gone — replaced by two signals `refactor-prioritize`'s Rank mode now reads
  directly off each proposal's own pre-filed issue: its age, and a human-settable
  `refactor:priority` label (a hard override — narrows the candidate pool to only priority-labeled
  proposals when any exist). Local Markdown issue trackers gain a `Filed: YYYY-MM-DD` line so age
  is readable there too. (#77)
- Suite merge requests no longer stack — every branch this suite opens now always branches directly
  off the default branch, unconditionally. Reverses an earlier decision after two real incidents
  where a stacked PR got silently auto-closed by the forge when its base branch was deleted on
  merge. (#78)
- Fixed a bug where a target with a rejected `composer` node (out of scope) could get permanently
  stuck with zero proposable tooling-tree candidates, never reaching `structural-scan`, even though
  the rejection should have cascaded down and resolved everything beneath it — the internal
  gate-closure checks mistook a legitimate diamond-shaped dependency for a cycle and returned a
  false negative. (#79)
- `rector-type-coverage` and `semgrep` now carry a `composer` required parent, alongside their
  existing recommended parent(s) — they were the only two nodes in the whole tooling tree with no
  required/required-any chain back to `composer` at all, so a rejected `composer` could never
  automatically close them, forcing a manual issue-file-and-reject cycle on a target with no PHP
  application code. (#79)
- Clarified `CONTEXT.md`'s `Recommended edge`/`decided` definition: a recommended parent counts as
  decided-rejected not only via its own `out-of-scope/` entry, but also transitively, when one of
  its own required ancestors is rejected — a rule the tooling has always implemented but the
  glossary never stated. (#80)
- `refactor-design` now applies a pre-implementation decision gate while grounding/grilling or
  planning a fix: a design decision that's hard to reverse, surprising without context, or a real
  trade-off — while the candidate itself stays behavior-preserving — gets written as a plan with a
  proposed default plus an explicit open question on the candidate issue, and the existing
  `ready-for-agent` label is deliberately withheld until a human confirms or overrides it. A genuine
  breaking change discovered mid-design is now handled too: `refactor-design` hands it forward as a
  finding, and `refactor-learn`'s closing call applies its existing rejection machinery (`wontfix`,
  a closing note or `out-of-scope/` entry). (#82)
- A new shared reference tells every lifecycle skill how to write text that lands on the target
  repo's own forge (issue comments, closing notes, `out-of-scope/` entries, merge request
  descriptions): the reader has never seen this suite's own repo, so skills no longer cite this
  suite's own file paths or use its controlled-vocabulary labels as justification — they state the
  rule or finding itself in plain words instead. (#83)
- `refactor-learn` now requires a genuine event (a finding, a freshly opened merge request, or a
  design-time breaking-change finding) before it writes anything — a call with nothing to react to
  stops immediately instead of opening a bookkeeping merge request that only refreshed the
  `Fulfilled nodes` cache, and checks only what it was actually handed rather than independently
  investigating to find a reason to act. `refactor-design` now reads existing issue comments, not
  just the body, everywhere it grounds itself in a candidate, and posts a **Decision trail** comment
  recording any grilling question that met the ADR bar, separate from the decision gate. A
  tooling-tree candidate's "what this unlocks next" note moves off the merge request description
  and onto the candidate's own issue. `Secret history scan: done` now carries the date it ran.
  `refactor-scan` also now resolves `tooling_tree.py` relative to wherever the suite's skills are
  actually installed rather than assuming the suite's own repo is the current working directory —
  no more sub-agent dispatch just to locate it when running from a target repo. (#84)
- Fixed a bug that could silently bypass the pre-implementation decision gate: a pre-existing
  `ready-for-agent` label on an externally-filed issue was never cleared when `refactor-design`
  flagged a decision meeting the ADR bar, so `refactor-scan`'s resume checks read it as already
  confirmed and routed straight to `refactor-implement` without a human ever seeing the flagged
  question. `refactor-design` now actively manages both `ready-for-agent` and `needs-info` in both
  directions for every candidate it plans, not only the three decision-gate-eligible types. (#86)

## [0.3.0] - 2026-09-06

- Fixed two tooling-tree parser false negatives (`phpstan-level-0` and Rector's set-name casing)
  that could report an already-adopted node as unfulfilled. (#48)
- `refactor-scan` now proposes PHPStan baseline-shrink candidates: incrementally reducing an
  existing baseline file instead of leaving it frozen forever. (#49)
- Fixed a staleness bug: the bookkeeping write now reads a fresh `origin/main` immediately before
  writing, instead of a snapshot that could be several commits behind. (#50)
- Fixed the resolved-gate cascade to correctly propagate through a rejected required ancestor,
  instead of leaving descendants stuck — including the same fix applied to `composer-audit`'s own
  fallback gate. (#51, #55)
- Added a `Refactoring goal` field that steers which structural candidates the loop searches for
  next. (#53)
- Fixed Psalm-equivalence detection to respect the documented co-presence rule instead of a
  stricter, undocumented one. (#57)
- Added the `continuous-housekeeping` skill: a separate, recurring maintenance sweep (default
  weekly) for dependency currency, tooling-deprecation cleanup, and documentation sync — plus a
  `Housekeeping` field tooling-tree nodes can contribute to. (#58)
- Added `docs/FAQ.md`, answering recurring questions about the suite's own design decisions,
  linked from the README. (#59)
- Added a `CHANGELOG.md` fragment-file mechanism: noteworthy changes drop a `.changelog.d/*.md`
  fragment (enforced by CI via the `no-changelog` label escape hatch), consolidated into
  `CHANGELOG.md` — and the fragments deleted — at release time. (#60)

## [0.2.0] - 2026-09-04

- Folded native-tracker in-flight bookkeeping into the candidate's own branch instead of a shared
  file, removing a recurring source of merge conflicts. (#40)
- On a native-label tracker, `refactor-design` skips the now-redundant Pending-candidates write.
  (#41)
- Dropped the `rector-early-return` tooling-tree node, folding its scope into
  `rector-code-quality`. (#45)
- Candidate merge requests now open as draft until the fold-in bookkeeping lands. (#46)
- Added a `psr-4` tooling-tree node for app-source autoloading. (#47)

## [0.1.0] - 2026-09-03

Initial release.

- The `scan → prioritize → design → implement → learn` orchestrator loop, plus the generic
  (language-neutral) tooling tree and its `structural-scan` gate. (#8, #9)
- PHP tooling-tree specialization: structural-scan leaves (editorconfig, composer, ci-runner), an
  `is-php-project` recognition gate, the PHPStan adoption chain (levels 0–10, baseline shrinking,
  Psalm mutual exclusion), the Rector rule-set family, and a PHP-minimum-version floor precheck.
  (#6, #7, #21, #23, #24, #26, #27, #28, #29, #30, #31)
- Recommended-edge gating and a CI-gating self-wire, so a node only proposes once its
  prerequisites are actually adopted, not merely present. (#19, #20)
- `loop-config` became a one-time human setup interview instead of guessing the tracker/create-mode.
  (#32)
- Human-readable tooling-tree node names, a per-pass closing report, and Learnings entries
  recording what a past attempt got wrong. (#13, #14)
- A round of fixes from the suite's first live dogfooding run against a real target repo:
  composer-audit timing, config caching, PHPUnit layout detection, `.scratch` cleanup,
  refactor-prioritize starvation, and a further batch of reviewer-loop findings. (#12, #15, #16,
  #17, #18, #36)
- Test harness (Tiers 1–5): fixture-driven regression coverage for the tooling-tree parser,
  trigger tests, and its own CI gate. (#1, #2, #3, #10, #22)
- Every skill's `SKILL.md` radically shrunk for token economy, detail moved into `references/`.
  (#33)
- Repo prepared for going public. (#37)

[0.17.1]: https://github.com/Art4/continuous-refactoring/compare/0.17.0...0.17.1
[0.17.0]: https://github.com/Art4/continuous-refactoring/compare/0.16.0...0.17.0
[0.16.0]: https://github.com/Art4/continuous-refactoring/compare/0.15.0...0.16.0
[0.15.0]: https://github.com/Art4/continuous-refactoring/compare/0.14.0...0.15.0
[0.14.0]: https://github.com/Art4/continuous-refactoring/compare/0.13.0...0.14.0
[0.13.0]: https://github.com/Art4/continuous-refactoring/compare/0.12.0...0.13.0
[0.12.0]: https://github.com/Art4/continuous-refactoring/compare/0.11.0...0.12.0
[0.11.0]: https://github.com/Art4/continuous-refactoring/compare/0.10.0...0.11.0
[0.10.0]: https://github.com/Art4/continuous-refactoring/compare/0.9.0...0.10.0
[0.9.0]: https://github.com/Art4/continuous-refactoring/compare/0.8.0...0.9.0
[0.8.0]: https://github.com/Art4/continuous-refactoring/compare/0.7.0...0.8.0
[0.7.0]: https://github.com/Art4/continuous-refactoring/compare/0.6.0...0.7.0
[0.6.0]: https://github.com/Art4/continuous-refactoring/compare/0.5.0...0.6.0
[0.5.0]: https://github.com/Art4/continuous-refactoring/compare/0.4.0...0.5.0
[0.4.0]: https://github.com/Art4/continuous-refactoring/compare/0.3.0...0.4.0
[0.3.0]: https://github.com/Art4/continuous-refactoring/compare/0.2.0...0.3.0
[0.2.0]: https://github.com/Art4/continuous-refactoring/compare/0.1.0...0.2.0
[0.1.0]: https://github.com/Art4/continuous-refactoring/releases/tag/0.1.0
