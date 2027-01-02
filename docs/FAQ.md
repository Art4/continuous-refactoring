# FAQ

## Why does the suite install so much tooling instead of just starting the refactor?

Because an LLM can't be trusted to make sweeping code changes safely on its own. The tooling tree
introduces deterministic checks and safeguards — static analysis, coding standards, a working test
runner — *before* an agent is allowed to touch the code, so a wrong or overconfident change gets
caught mechanically rather than relying on the agent to notice its own mistake.

Nearly all of it can be declined, but at the cost of code quality and backward compatibility: fewer
gates means fewer things stopping a bad change before it merges. And nothing forces the order on
you: name the Track you want in the call.

## Why does the suite ask me at every step?

Because everything it does ends up somewhere other people see it: a ticket on your tracker, a branch,
a merge request. By default nothing is written that you did not approve, and each question comes with
a recommendation, so "yes" moves on.

When you would rather not be asked, say so in the call ("do it yourself") or in the middle of a run
("carry on yourself from here"). The suite then takes its own recommendation at every point. It is
the same chain of decisions either way, so an autonomous run does nothing an interactive run would
not have recommended.

## Why isn't "autonomous" a setting I make once?

A setting made once is the one you forget. Earlier versions kept two such settings per machine, and a
developer could not say "show me what you would do" on one call and "do it" on the next. Now the call
says it. For a scheduled job that is one more phrase in the command.

## What happens when I start a run and walk away?

Without the autonomous hint, the run ends at its first decision point. What you find afterwards is
that decision point as a report — what it found, the options, what it recommends — and nothing was
written, unless you named a ticket whose plan already stands: the run builds that plan on a branch and stops before
the merge request. That is deliberate: a call nobody attends should not surprise you.

## Why doesn't the suite keep any state of its own?

It used to: a document recording which tools were open, when each Track last ran, what was declined
and which merge request belonged to which ticket. That record duplicated what your tracker and your
forge already show, went stale whenever you worked outside the suite, and needed more rules than
everything else together.

Now your open tickets are the worklist, and the rest is found by searching each time. If you close a
ticket by hand, merge something yourself or set a tool up on your own, the next run finds it that way.
There is nothing to synchronise, nothing to carry to another machine, and two people can use the
suite on one project without sharing a file.

## Why does every ticket of the suite carry a mark?

Searching by subject found a tool's ticket — "Introduce PHPStan Level 0" names its tool — but not every
ticket has such a subject. A ticket the suite files for a check that fails outside its change, or as the
next step towards a goal, names no tool, and on a tracker full of other work no later run found it again.
So your tracker section says how the suite's tickets are marked — on GitHub and GitLab the label
`refactoring`, on local files the folder they live in — and every run lists the open tickets by that
mark. What a ticket is about is still read from its title and text.

The mark is also how a ticket you wrote yourself is picked up: set it, or name the ticket in the call.
Before filing, the suite still searches for an existing ticket on the subject, open or closed, and
continues on yours instead of creating a duplicate; an open one without the mark gets it then.

## Why only three skills?

Earlier versions were eleven skills, all but one internal, each linked into your project and listed
among your skills. The split existed to give each step a context of its own and to keep one skill as
the only writer of the suite's state. The state is gone, and a step gets a context of its own by
being handed to a subagent together with its instructions. What is left are the three things you
call: the Driver, a run, and Housekeeping alone.

## Why is the main command the Driver and not a single run?

The name says "continuous", and a single run stops. What continues is the Driver, so it took the name, and
one run moved to `/continuous-refactoring-run`.

## Why can an agent not start the Driver?

It starts without asking, works for hours and writes to your forge, so an agent that was only asked to tidy
something should not set it off; and it needs subagents, which a subagent cannot start. Its description says
so, and in a subagent it stops. The suite does not block it with a skill setting such as
`disable-model-invocation`, since that would also stop a scheduled task from calling it.

## Why does the Driver wait between rounds by default?

The suite is meant to keep a project refactored slowly and steadily, beside other agents and humans, not as
fast as possible. Rate limits and CI costs are real. And the wait is a chance to notice a job that still
calls the old command, since it now starts a Driver. Thirty minutes is short enough for a session to hold;
say "no pause" or another duration in the call. A daily rhythm is yours to set up: see
[known limitations](known-limitations.md).

## Why does Housekeeping have a command of its own?

So it can be scheduled. `/continuous-housekeeping` needs no choice between Tracks: it works the first
unit its list has, or reports that there is none. `/continuous-refactoring-run` still recommends
Housekeeping when a check of its list finds work.

## Can an agent start a run?

Yes: `/continuous-refactoring-run` and `/continuous-housekeeping`. That is what the Driver does: it hands each
run to a subagent of its own, so every run starts with a fresh context, and starts the next round once the
merge request is dealt with. A run in a subagent asks nobody, so a call from an agent says "do it yourself":
without it the run ends at its first decision point and writes nothing. The one thing it still
leaves to you is a change to your `AGENTS.md`. See the [Driver playbook](playbooks/driver.md).

## Why does the suite prefer my project's own skills for planning and implementing?

So that refactoring work is built the way all your other work is — same planning habits, same test
discipline, same review. The suite looks at what is available at that moment and recommends it; its
own procedures are the fallback for a project that has none. The choice is made on every run and
stored nowhere, so a skill you install tomorrow is recommended tomorrow.

Two limits. A run you asked to do everything itself uses the suite's own procedures. And a skill
marked so that only you can call it is invisible to an agent: when you want to use one, choose "I plan
this myself" at the design point, or "I implement this myself" when the plan is laid out. The run
ends there and tells you which ticket to hand to your skill; a later run finds the plan, the branch or
the merge request and continues from it.

Whoever builds the change, the suite expects the same two results — a plan on the ticket, a branch
with green checks — and opens the merge request itself, so a run always ends the same way.

## Why is there no limit on open merge requests?

Earlier versions stopped proposing work at two open merge requests and at five open candidates,
whatever you wanted. How much runs in parallel is your decision: a team that reviews fast wants more
in flight than a single maintainer. The one number left is a recommendation, not a limit — an
exploration recommends filing its three strongest findings, and you may file any number.

The price: merge requests opened side by side may conflict. Each starts from the default branch, so
any one of them merges cleanly on its own; once one is merged, the suite brings the others onto the
default branch itself, and asks you only where a conflict needs a decision.

## Why does the suite open its merge requests as drafts?

So that you can tell at a glance whether it is still on one. A draft means the suite does not think
it can merge yet: its review has not passed it, asked for changes, or asked you something. Ready
means it does. Only then is your review worth the time, and a bot or a reviewer that skips drafts
waits for the right moment by itself.

## How do I stop the suite working on one of its merge requests?

Make it a draft yourself. The suite tells its own drafts from yours by its own steps — it opened
the merge request as a draft, or commented why it made it one — not by the account, since it often
runs under yours. Any other draft is your hold: no review, no rework, no update onto the default
branch, until you mark it ready or comment.

## Why does a conflict not count as a rework, and why is there no limit on resolving them?

A rework answers something wrong with the merge request; after two the Driver hands it to you, since
it is not getting further. A conflict says nothing about the merge request: it comes from work that
merged after it. Counting it would hand a good merge request to you only because the default branch
moved. And it cannot loop: a new conflict needs a new merge first, so the updates stop when the
merging does.

## Why does the suite not bring every merge request up to date as soon as the default branch moves?

Because every update starts CI again and asks for another look. A branch that is behind but still
merges cleanly loses nothing by staying where it is. The suite updates a merge request only when the
forge will not merge it as it stands: a conflict, a project that requires branches to be up to
date, or CI that fails in code the branch never touched.

## Why four Tracks, in a fixed order?

Because the work has different rhythms. Setting up tooling is bounded and mostly one-time; a
structural refactoring is open-ended; maintenance recurs. A fixed order — Safety Net, Guardrails,
Housekeeping, Investigation — over what is workable right now is something you can predict from your
tracker alone, without knowing when anything last ran.

## Why does an autonomous run stop at an unfinished Safety Net?

The Safety Net is what catches a regression before an agent's judgement has to. While it is
unfinished and all of its tickets wait for review, the useful next step is yours — review and merge —
not more work stacked on foundations that are not there yet. So an autonomous run says "Safety Net
is unfinished", lists the Safety Net's tickets that hold it up, and ends. It ends only when those
tickets account for everything left: a tool of the Safety Net without an open ticket makes the run scan
for it instead. You can always decide otherwise: name another Track in the call.

## Why is a Track scanned only once?

A scan judges every tool against your project, which is the most expensive thing a run does, and its
result is already in your tracker afterwards: one ticket per tool still to set up. Repeating it on
every run would repeat work the tickets record. So a tool without an open ticket counts as done, a
recurring Housekeeping entry re-checks the tooling, and you can ask for a scan in the call any time.

## Why are some tools only set up when I ask for them?

Because their worth depends on the project, and the suite cannot tell it reliably. A security scanner such
as Semgrep finds a lot in code that grew for years without guardrails and almost nothing in a young project
that had them from the start; there, its ticket is only noise. A minimum mutation score is costly in another way: it runs the whole test suite hundreds of times, and whether such a gate pays off is still open; mutation testing itself is set up without asking, so that the tests written towards full coverage can be checked against it. A gate against committed secrets adds little on top of Housekeeping, which scans every new commit of the default branch on every call, with a scanner of its own where your project has none; and a pipeline only sees a secret once it is pushed, when it has to be rotated anyway. Such a tool is never set up unasked, and
never blocks a Track. Every scan report names what is available on request; name one in the call and it is
proposed and worked like any other tool.

A tool on request may still be offered once, as a question, when a run meets the situation in which it
would have paid off. Asking up front would come too early, and never asking would leave you to think of it
yourself. So the run notes the moment in its plan, and the next scan files a ticket that asks you. Your yes
starts the work; a no keeps the tool from being offered again.

## Why is the dependency audit a Housekeeping entry and not a tool to set up?

Because its value is in repeating it. A pipeline check fails only on advisories known at the moment the
code changes; an advisory published next month against the same lockfile is never seen, and Composer
already audits on every update. Housekeeping audits your dependencies on every run and opens one merge request
per package manager for the packages that have a patched version. A pipeline job that already runs the audit stays as it is.

## Why are vulnerable npm packages left after the security merge request?

Because no newer version helps them yet. In npm most of the packages an audit lists only depend on a vulnerable one, and the
fix has to come from the package that pulls it in. Where that one has no fixed release, or only one that needs a newer
Node.js than yours, npm often suggests going back to an old version instead. The suite does not take such a step back. It files
one ticket per package of yours that pulls the advisories in, with the reason, and does not bring them up again while that ticket is
open.

## Why is Housekeeping a list instead of a Stage of the tooling tree?

A Stage of the tree is a one-time adoption with a stable test for "done". Maintenance never is: an
advisory or a new version can turn up any day. So Housekeeping keeps no date of its own. Each run asks
your package manager what is outdated or vulnerable, and your forge which of it already has a merge
request or was turned down; what is left is due. The ideas need a home all the time, so they get a
ticket that is always open.

## Why one merge request per update?

A merge request that updates every package together with a major upgrade is hard to review and hard
to revert. A security fix should not wait for the rest. So the security fixes are one merge request
per package manager, the patch and minor updates another, and a major upgrade one per package and
version; a package that breaks a bundle leaves it. One merge request per security fix proved too
many: several advisories at once kept the updates and the ideas waiting for as many runs. A limit, 3 unless you change it, keeps the
open ones few.

## Why does the suite open its own merge request instead of fixing the bot's pull request?

Because touching the bot's pull request breaks the bot. Renovate stops updating a branch someone else
pushed to, and both Renovate and Dependabot treat a pull request closed without merging as "skip this
version". So the suite makes the same update on a branch of its own, makes the code fit, and says in
its merge request which bot pull request it replaces. The bot's pull request is left as it is. Once
the replacement is merged, the bot usually closes its own; where it does not, you do.

## Why does the suite never remove an advisory exception by itself?

Because the reason for it may still hold. A project that has not reached a newer PHP version yet may have
to keep an older package with a known advisory, and that can be the right choice for a while. So every
exception names its advisory by ID and carries its reason: a plan that ends it, with its ticket, or why
it may stand longer. Each Housekeeping run names the exceptions and says whether a fixed version can be
reached now. It recommends the fix only where the plan's ticket is closed, and you decide.

## Why does the suite mark a ticket ready after the plan, but never set a status when work starts?

Which status a ticket gets when work starts is your workflow, and the suite neither sets nor asks for it. The moment
its own plan lands on a ticket is different: it is the same for every project, and a project whose planning skill
cannot run unattended would otherwise never see the ticket marked. If your tracker section has a **Ready after
plan** bullet, the suite runs it after it posts a plan, and not when your own skill wrote the plan or while an open
question waits. Without the bullet nothing is written.

## Why do agents leave ideas on the Housekeeping ticket without asking me?

Because the ticket exists for that, and it stays empty when every idea needs a yes first. You agree once, to the
paragraph in your `AGENTS.md`; that is asked in an autonomous run too. An idea on the ticket changes no code. A run
that takes it up carries out only what is small, keeps behaviour and is covered by tests, one or more commits per idea,
and you see it in the merge request. If you do not want one, say so in a comment on the ticket. If you want to be
asked each time, choose the paragraph's asking form.

## Why does an autonomous run never decline a ticket that would change behaviour?

A refactoring keeps what the application does. When the design finds that a ticket cannot be done
that way, there are two honest answers — decline it as refactoring, or make it feature work — and
which one is a product decision. The suite leaves the finding on the ticket as an open question and
ends the run. Declining is an option you may choose.

## Why does a plan cut a ticket into several merge requests?

A merge request is only as good as the review it gets. A tool that rewrites two hundred files in one go is
reviewable when every file changes the same way and unreviewable when the changes differ. So the plan
estimates the size first and, where one merge request would be too much, cuts at the seam of kind or risk:
rewrites that only restate the code on one side, rules that change what the code does on the other. Each
part stands on its own, and the plan says in a sentence where it cuts and why. There is no file count,
because the same count can be easy or hard. What the ticket's goal does not need is proposed as a ticket
of its own instead of riding along.

## Why does a structural ticket start with a test, and a tooling ticket does not?

A refactoring promises that behaviour does not change, and that can only be checked against behaviour
written down beforehand. So the first commit of a structural ticket is a test that holds what the code
does today and passes before anything moves; written afterwards it would describe the new code and prove
nothing. A type check or a linter is no substitute. A tooling or baseline ticket lets a tool change the
code, and your existing test suite is what notices a difference, so it adds none. The ticket that raises
coverage is the exception: its tests are its work. Where a test cannot be
written at a reasonable cost, the suite asks you instead of restructuring unchecked.

That first test only covers the old whole, so it stays green when code moves into a new class without
any test of that class. Each new type the restructuring creates therefore gets a test of its own,
written before the type exists. And because a coverage floor or a similar gate measures the whole
project, not the files a branch touched, the suite runs every such gate your CI has in full before it
opens the merge request.

## Why does PHPMD have no baseline?

A baseline would let the existing findings stay in view only as a list of rule, file and method. It holds no value and no reason, so a method that gets worse after it was baselined stays quiet, and nobody can tell why an entry is there. The suite sets each limit of PHPMD's metrics to the worst value the code has now and lowers it whenever the work removes that value, so the limits themselves are the record of the debt. An exception that is deliberate sits at the code, with its reason beside it. A rule with too many findings to fix in one reviewable merge request waits, marked in the config, and is taken in one rule at a time; you are not asked to give it up. The cost is that PHPMD reports nothing on a project whose limits are ratcheted, so the search for candidates runs it with PHPMD's default limits instead.

## Why does PHP CS Fixer take two Stages?

On a project of a thousand files, one formatting pass is a merge request nobody can review, and narrowing
the config's paths to cut it would also drop every rule already in place on the paths left out. So the
adoption carries the preset and the rules that fit one merge request, and switches the others off with a
marker. A second config file then takes in one rule at a time, path by path. Splitting it into two Stages
keeps the long tail from holding up Rector, which waits only for the adoption, and moves the tail to
Guardrails, where it does not hold up structural work either. The price is that Rector and structural
changes run on code that is only partly styled for a while; a conflict there is resolved by running the
fixer again.

## Why does every rule switched off for now name its target?

A line like `'array_syntax' => false, // Not yet: 212 files.` says that a rule is not taken in yet, but not what
it should become. For a rule of the preset that is simply the preset's setting, but a rule beside the preset has to
come on, and a rule may need an option the preset does not give it. So every such line ends with `Recommended:`:
`default` where the line just goes when the rule is taken in, otherwise the value it is set to. Read top to bottom,
the config then shows where it is heading, not only what is missing. The same holds for PHPMD's excludes and
ESLint's rules. A line written before this, without the target, is fine; the next run that changes the config adds
it.

## Why do PHPStan's extensions not use the baseline?

A PHPStan level counts only once its baseline is empty, and the next level waits for it. An extension that put its
findings into the same baseline would hold the whole chain until they were fixed, and its findings would be hard to
tell from the level's. So the PHPUnit extension is set up in one merge request that fixes what it finds, and the
strict rules start with every rule that finds something switched off in `phpstan.neon`, with a comment that says how
many findings it has and what it should become. They are then taken in one rule per merge request, the fewest
findings first, and the baseline stays the level's alone. Level 1 waits for the PHPUnit extension, for the reason
levels 4 and 5 wait for Rector: the false alarms it removes in the tests would otherwise be fixed by hand.

## Why does PHPStan analyse the tests at the same level as the code?

The PHPUnit extension reads test code, so it does nothing where only the production code is analysed, and the tests
the suite writes for coverage would never be checked. A new setup takes the tests in at level 0, where they cost
almost nothing. A project that analysed only its code before gets "PHPStan Tests: analyse the tests" once level 6 is
reached: one merge request adds the tests to the analysis and their findings to the baseline, and the level's own ticket shrinks
it, so every merge request shows in its diff which findings it fixed. It comes after level 6, not before, because a
baseline with entries leaves its level unfulfilled, and at level 5 that would reopen the Safety Net and stop the
structural work. One level for both keeps one config and one chain:
every later level raises the tests too.

## My project uses Codecov — do I get a second coverage floor?

No, not where Codecov, or a service like it, fails a merge request that lowers the project's coverage: that is the
floor, and the suite writes no floor of its own beside it. Where the service only shows numbers and its check always
passes, nothing stops coverage from falling, so the suite proposes a floor of its own and leaves the service as it is. Where the
repository does not tell which it is, the suite asks on the ticket. It never sets such a service up: that takes an
account and sends your data to a third party. It keeps measuring locally either way, since it needs the numbers per
class.

## Will the suite move my JavaScript to TypeScript, or make me describe all its types?

No to both. Where your project already checks its JavaScript with TypeScript, even only a few files, the suite widens that check: first every file is either checked
or carries a visible mark that it is not yet, then one merge request after another takes marked files in. Only comments are added, and each merge request shows that the code
without them is the same as before. A project without a type check is not offered one, since that is a lot of merge requests; ask for it if
you want it.

## Why does the suite make PHPUnit stricter in three steps, after setting it up?

Out of the box, PHPUnit passes a test that asserts nothing, prints, triggers a warning or a deprecation, or works
only because another test ran first. A test without an assertion even counts towards coverage. Setting PHPUnit up
stays light, a dependency and a minimal configuration, and three steps follow: tests that check nothing or print
fail; warnings, notices and deprecations your own code triggers fail; tests run in random order. Each step repairs
the tests it turns red, and each needs a different kind of repair, so one step is one reviewable merge request. The
coverage floor waits for the first step, so that it starts from a number no empty test inflates.

JavaScript has the first of these steps too, on Jasmine, Jest, Vitest and AVA: `node:test` and Mocha cannot tell that a
test checked nothing. There the coverage floor comes without it.

Before a step changes the configuration, the suite measures with PHPUnit's command-line options what would fail.
Where the repairs are too many for one merge request, a second configuration runs the strict switches over the test
directories already repaired, and grows with each merge request until it covers everything and goes away. The
suite sets each switch on its own and only those your PHPUnit version knows, so an upgrade that brings a new switch
proposes the step again, as a small merge request. Deprecations raised by your dependencies among themselves are
filtered out; from PHPUnit 10.4 one you cannot fix yet goes into PHPUnit's baseline, which only shrinks.

## Why does each test have to say what it covers, and may my coverage floor go down for it?

A coverage report counts a class as covered when any test runs it, also the test of another class that
merely passes through. The suite reads those numbers to find code without tests, and such a class looks
tested when nobody tests it. So after the coverage floor, the suite proposes two more steps: every test
names the class it covers, and then, on PHPUnit 10 or newer, also what it only uses, so a test that runs
code it does not name fails, and from PHPUnit 13.2 also a test that names a class but never runs it. Tests that use a database, the network or files are marked as medium or large tests by what they use, which
PHPUnit spares that second check: they run real collaborators and need no list of everything behind them.
Two steps, because PHPUnit switches each check on for the whole test suite at once and has no baseline for it.

Counting only what a test means to test can lower the measured coverage. The merge request writes the
missing tests so the floor holds. Where that is more than one reviewable merge request, it measures the
floor again and sets it to the new value, once, and says so: the old and the new value and the classes left
without a test. It is the one time the floor goes down, because what is measured changed, not the tests.

## Why does the suite push test coverage to 100 %, and will it change my code to do it?

Untested code is legacy code: nobody can change it and know that nothing broke. A coverage floor only stops the
numbers from falling, so once the floor and the metadata steps are in place, the suite proposes one more step:
every class under test. Its ticket stays open for many merge requests, one class at a time, starting where code
changes often and much of it is untested.

The tests it writes are characterization tests. They record what the code does today, even where that looks
wrong, and carry the group `characterization`, so you can later find them and replace them with tests of what
the code should do. A suspected bug is not fixed: the suite opens a ticket for you, leaves it unmarked so that no run picks it
up, and links it in the merge request. Where code offers a test no way in, the suite makes a small change that
keeps behaviour, such as a constructor parameter whose default does what the code did before, or a call moved
into a method a test can override. Each change is one commit, and the test that needs it is in the same merge
request, so you see what it buys. Production code changes stay small; a merge request that only adds tests may
be larger. Code that stays untestable gets a refactoring ticket of its own, and the coverage work goes on with
the other classes. Every merge request that raises coverage also raises the floor to the new value.

Coverage counts lines, over what the PHPUnit configuration measures. Code you do not want measured, generated
code say, belongs in the configuration's exclude list, where you review it; the suite never adds ignore
annotations.

## Why does the suite run Infection on a class after it wrote tests for it?

Coverage counts what a test runs, not what it checks: a test with no assertion reaches 100 %. Infection changes the
code one small fault at a time, for example `>` to `>=` or a removed call, and runs the tests that reach that line. A
fault no test notices shows a test that checks too little. So after a part of a coverage ticket has written its tests,
the suite mutates that part's class alone and adds assertions where a fault escaped. The merge request names the command it ran,
the counts of mutants generated, killed and escaped, and the faults that are left, each with its reason.

This is a tool for writing tests, not a gate: there is no score and no minimum, and a part is done at 100 % coverage as
before. It costs run time, one class at a time and never the whole code. So that you can see it ran, a CI job runs it on
every merge request, on the classes the changed tests cover, shows the counts in its summary and never turns red; the
ticket gives the run times measured in your project before you agree. A minimum score over the whole suite is a
separate tool you ask for. If the longer runs are too much for your pipeline, decline the Infection Stage when its ticket
is proposed; the coverage work goes on without it, and the merge request says so.

## Why does the suite want small tests when coverage is already 100 %?

At 100 % every class is run by some test, but not every class has a test that says what it should do. A class
reached only by a large test is checked from far away, and a failure there points at it only vaguely. A class reached
only by the characterization tests the suite wrote is held to what it does today, its bugs included. So after full
coverage the suite measures the coverage of the small tests (one process, no database, network or files), together with the tests marked `adapter` or `intent-unclear`, and
works the classes that fall short, one per merge request.

Size is what a test uses, not where it lives: a test in `tests/Integration/` can be small. The first merge request
gives every test its size, proposed from what the test uses and checked by a CI job that runs the small tests with no
database or network; when in doubt, a test is medium. Your own tests count as tests of what the code should do. The suite
replaces a characterization test only where the intent is written down somewhere: in docs, a ticket, an interface, or
a name that allows one reading. Where it is not, the merge request asks you and marks the tests `intent-unclear`.
The test of an adapter, a repository or a controller say, where a small test would only check test doubles, stays
medium or large with the group `adapter`; the second merge request sets these groups, before any class is worked.

## Why do PHPStan Levels 4 and 5 wait for Rector?

Because Rector clears part of their baseline mechanically, and every finding it clears is one nobody fixes
by hand. Level 4 reports dead code — unreachable statements, conditions and type checks that are always
true or false — and Rector's Dead Code set removes exactly that, so Level 4 waits until that set is decided.
Level 5 checks the types of the arguments passed to methods and functions; once Rector's Type Coverage has
declared the types it can infer, Level 5 is measured once against them, not fixed against docblocks the
rewrites later replace, so Level 5 waits for Type Coverage. The two tools are meant to be used side by side.
Declining the Rector set releases the level; it is then taken in without the rewrites. Rector's PHPUnit Set
does not touch what the levels check and is a Guardrails Stage: it rewrites only test code, and a conflict
with structural work is resolved by running Rector again.

## Does the suite force PSR-4 on my project, or turn all my functions into classes?

No. What it wants is that your own code lives in classes an autoloader finds, with nothing loaded by
hand-written `require` lines. How your classes are loaded is your choice: a classmap or a naming scheme of
your own serves just as well, and the suite extends what you have instead of adding PSR-4 beside it. Only
where you have none does it recommend PSR-4, for the new classes, which are easier to test that way. It moves
no existing file to get there: classes stay where they are and are found through the classmap.

A file of functions may stay, as the exception; the autoloader loads it too. A file that runs code as it is
included breaks PSR-1, and stays, with its `require`, until a change that touches it anyway turns it into
classes. Nothing turns code into classes for its own sake. Tests the suite writes load your code through the
autoloader, or once in PHPUnit's bootstrap file, never by a path in each test, so moving a file later breaks
no test.

## Why does Rector stop at the PHP version my project declares?

Because rewriting the code for a newer PHP is the same promise as raising the minimum in `composer.json`:
afterwards the code no longer runs on the older PHP. Whoever installs your package or runs your application
on that PHP breaks, even though `composer.json` still says it is supported. Raising the minimum is a product
decision, so the suite never makes it, neither in `composer.json` nor through Rector. Rector's PHP set goes
up to the version you declare; when you raise it yourself, the next re-check of the tooling offers the next
level. Code that already needed a newer PHP before the suite came is proposed as an ordinary ticket, for you
to decide whether the minimum goes up or the code comes down.

## Why does the suite sometimes compare the old and the new code on real inputs?

A test only covers the cases someone thought of. When a restructuring reaches over several steps behind
one edge and the result is something comparable — text, a file, data — the first commit can be a script
instead: it runs the code as it was and the code as it is now on the project's own sample inputs and
compares what comes out. A difference is a mistake in the change, because a refactoring allows none.
It uses only what the project already has — fixtures, example files, inputs of its tests — and never
production data; without a usable input, an ordinary test holds the behaviour. The script is thrown away
afterwards unless it would still be a good test.

## Why are some things rules and others only principles?

A rule is what a run must hold to without exception, and can be checked: a refactoring keeps behaviour, a
tool does what a tool can do, work happens on its own branch, a test pins behaviour first. A principle
helps with a call that depends on the code — whether a migration needs the old and new side by side,
whether a change makes the code easier to follow. An agent weighs it and says in the plan or the review
which one changed a decision. Treating such calls as rules produces changes that are correct and make
nothing better, which is why a change that makes the code no easier to follow is removed.

## Why are not all of the review's findings fixed?

The suite's own review sorts what it finds. A finding that the plan's slices can fix goes back to be
fixed. One that is right but needs more than the plan is named in the merge request and left, so the
change stays the size you agreed to. One that turns out to be none, because your project's documented
standard endorses the pattern, is dismissed with its reason in the closing report. What the plan did not
ask for, or a change in what the application does, is never dismissed. The suite does not stop to ask
about the grey cases, because an autonomous run could not answer; the closing report lists every
dismissal, so you or the agent that started the run can overrule one.

## Why does a run give up after the same failure comes back, not after a number of tries?

A fixed number of rounds is arbitrary: two might be too few for a hard bug and too many for a dead end.
What shows that a run is stuck is that the same check stays red, or the same review finding returns, after
a fix and then after a second attempt. At that point the suite stops, keeps the branch to itself without
pushing it, leaves a plain-words account on the ticket and waits for your answer. It never turns a check
green by deleting or loosening it.

## Why is the old API sometimes kept beside the new one and sometimes deleted at once?

It depends on your project's promise to the code outside it — the users of your package, the addons of
your application. Where your BC promise covers the old interface, the suite replaces it piece by piece,
keeps old and new side by side, and marks the old one deprecated the way your promise says; it never
deletes it, because that would break someone the promise protects. The removal comes later as an ordinary
ticket for you, when your promise allows it. Where every caller is in the project and the promise does not
cover it, the suite moves all callers and deletes the old API in the same step, so no compatibility layer is
left behind. The plan says which case it found.

## What is the BC promise, and when does the suite ask about it?

It is your project's own document saying which parts of the code stay stable for code outside the project
and how a breaking change is allowed: a new major version under SemVer, or a deprecation period counted in
releases and months, as some applications promise their addons. The suite does not model either; it reads your
document. Until it knows the document, it treats code reachable from outside as covered, which is safe but
keeps old APIs nobody outside may use.

It does not ask at onboarding, where the question would come early and without context. It asks when the
answer starts to matter: the first time a plan keeps an old API only because the promise is open, the next
scan files a ticket. That ticket carries what the suite found — the document, or a draft that answers the
usual questions of such a promise from your code (who relies on it, what is covered and left out, how a
deprecation is marked) and leaves open what only you can say, such as how long a deprecation lasts. Your
answer on the ticket decides; decline it and the suite stays careful without asking again.

## My project has several APIs, or its promise lives on a website. Can the suite read that?

Yes. The **BC promise** bullet in your tracker file may name a page on your website instead of a file, and it
may list several promises, each with what it covers: a folder such as `packages/client/`, or a surface such as
the PHP API, an HTTP API or the command line. Where two cover the same code, the suite follows the stricter one;
code that none of them covers, it treats as covered. A website that keeps one page per release line gets the page of
the line your default branch is on, and a Housekeeping entry points it at the next line after such a release. A
page the run cannot open leaves that part unsettled for the run, and the run says so.

## Why is the backward-compatibility check set up only for a SemVer promise?

Because the check, Roave's Backward Compatibility Check, compares your code with the last release and
reports every removed or changed method as a break. Under SemVer that is exactly the rule: a break waits for
the next major version. Under a promise counted in time and releases, a removal after the
deprecation period is allowed, and the check would fail on each one until someone told it to ignore it. It
also finds the last release only in a tag such as `1.4.2`. So it is set up where your promise follows SemVer
and you have tagged a release, and before the suite's own restructurings start, since those are what could
break your users. Where a type the suite adds could break a subclass in someone else's code, Rector's type
coverage takes a BC-safe path that leaves non-final public and protected methods alone.

## Why doesn't the suite just do what a review bot asks?

A bot finds real defects and also files comments that are wrong or only noise, and acting on all of them
makes changes that nobody wanted. So the suite checks each bot comment first, running the test or command it
cites where that is cheap, and sorts it: fix it, dismiss it with a concrete reason, or ask you. Anything
about security, data, permissions, migrations or concurrency is asked, never dismissed. A comment from a
person is a different matter: it is fixed or answered, and the suite never dismisses it by itself. Under
each comment it handles it leaves a short reply, and it does not mark threads as resolved — that is the
reviewer's.

## How does the suite tell its own comments from mine?

By a hidden first line, `<!-- continuous-refactoring:comment -->`, on every comment it posts. Agents usually work
with your own account, so the author says nothing; a visible keyword would travel into your reply whenever you quote
the suite. A forge does not show the hidden line, and a quote copies only what is shown. So a comment without it is
yours: it answers an open question, and on a merge request it is never dismissed. A comment with it is the suite's
own earlier note, which a later run may set aside once it no longer holds. Plans and open questions keep their
visible first words as well, so you can see them for what they are.

## Why does a run break my code on purpose?

Before a run restructures code, a test holds what the code does today. A test that passes shows little by
itself: some tests stay green whatever the code does, because their assertion runs after the test has ended or
compares nothing. So the run changes a result the code gives, sees the test fail, and takes the change back. The
broken code is never committed. Where one of your own tests stays green, the run writes a new test for that code,
leaves yours as it is, and names it in the merge request.

## Why does a merge request say why a change is safe?

The test that pins behaviour covers what a user of the code sees. A rename, a move or a deletion can still
break something the test never reaches: a name in a string, a configuration file, a container entry, stored
data. So where a change touches such a name, the description states the one fact it is safe because of and
how far that was proved — read in the source, shown that the bad case cannot occur, run, or reproduced in
the application. What could not be proved is said to be unproved, so the reviewer knows where to look.
Other changes get no such paragraph.

## I answered an open question on a ticket — what happens now?

Any comment newer than the suite's `Open question` comment ends the wait, unless it is another
`Plan` or `Open question` of the suite. Who wrote it does not count: agents often post with your own
account, so the suite goes by what a comment says. The next run reads your answer: if it confirms the default the plan took, the plan stands; if it names another way, the suite
plans again with it; if it declines the ticket, the decline is recorded; if the question is still
open, you are asked once more. There is no label to
set or remove, so this works on a tracker without triage labels.

## Why "Safety Net" *and* "tooling tree"?

The tooling tree is the underlying model: the tools a project can adopt, each in steps. "Safety Net" names the
part of it that must be settled before structural work starts — deterministic checks such as a test
runner and static analysis — and also names the Track that sets them up. Guardrails is the part that comes
after. One is the map, the other names regions of it.

## Why does the suite think in roles and tools, not just a list of steps?

Because tools compete and projects differ. Two tools can do the same job — PHPStan and Psalm, PHP CS Fixer
and Pint — and a project that already uses one should not be offered the other. So the suite names the job
(a *role*, such as static analysis), the tools that can do it, and the steps of each tool. A project on
Psalm has the role filled and is never offered PHPStan; declining one tool leaves the role open for
another; declining a role closes every tool for it. The same shape lets a project of another language, or a
tool the suite does not know, be added as data instead of a change to the suite.

## How do I add a tool the suite does not know?

Keep a Pack of your own: a `pack.json` with the tool and its steps, a Markdown file saying what makes a step
fulfilled, and a **Tooling Pack** bullet in your tracker file that names the directory. The suite proposes your
steps like its own, and a tool of yours that does the job of one of its tools stands beside it (decline the
suite's if you prefer yours). It adds, it never redefines, and it names the language it works on so a tool for
Twig does not take the place of one for PHP. The [playbook](playbooks/own-tool.md) has a worked example.

## Is it compatible with other engineering skills?

Yes, and it is better with them. A run recommends a project's own skills for planning and implementing,
such as those of [mattpocock/skills](https://github.com/mattpocock/skills), over its own procedures, and
reads an issue-tracker file they wrote. Use the skills you already trust. None is needed: without any,
the first `/continuous-refactoring` writes that file itself and the run plans and implements its own way.

## Which issue trackers work?

Any tracker an agent can reach, as long as your tracker file describes it. GitHub, GitLab and local
Markdown files come with a template, so onboarding asks nothing about their operations. For another tracker
onboarding offers three ways: use it as that file already describes it, describe it right there in the
interview, or keep refactoring tickets as local Markdown files while everything else stays where it is.

The suite asks for a handful of operations instead of knowing each tracker by name, because that is all it
needs: how tickets are searched, how a finished one is recognised, where merge requests live, and how its own
tickets are marked. Tickets and
merge requests may also live in two systems; the suite then finds a ticket's merge request by searching the
forge for it.

## How do I keep the tracker file somewhere else?

Say so in your `AGENTS.md`, in your own words, the way you would tell a colleague: which file describes the
issue tracker. Without a line there the suite looks in `CLAUDE.md`, and then at `docs/agents/issue-tracker.md`.
The file you name counts even if it does not exist yet — the onboarding then writes there — and it beats a file at
the default path. If `AGENTS.md` and `CLAUDE.md` name different files, `AGENTS.md` wins and the run tells you.
Paths inside the section stay relative to the repository root.

The line lives in `AGENTS.md` because that file already says where an agent finds things, so the suite needs no
configuration of its own. The onboarding does not write the line for you. The file has to be in the repository:
a URL or a path outside it ends the run instead of quietly creating a second description at the default path.

## Can I run the onboarding again?

It runs again by itself whenever the tracker section lacks an operation the suite requires — that is how a
project set up with an earlier version gets what it is missing. What is already recorded stays and isn't
asked again; only what is missing gets written. On a section that is complete the interview has nothing
to ask: change a bullet there by editing your tracker file yourself.

## How do I move a project over from 0.6.0?

Three steps: run the onboarding again; delete the suite's old state files in its scratch folder, which
are no longer read; remove the symlinks of the skills that no longer exist. Nothing is migrated — the
first scan of each Track rebuilds the worklist as tickets. To keep old rejections where they are, name
that folder as the place for rejections in your tracker section. The [README](../README.md#moving-over-from-060)
lists the files.

## How do I make a run work on a specific Track or ticket?

Name it in the call: "work on Guardrails", "ticket 42". The run then stays with it, and ends when it
has nothing to work on. Details: [Track playbook](playbooks/tracks.md).

A named ticket also narrows what the run looks at before it starts: it searches for no other ticket and
reconciles only that ticket's merge request. A run you started for one ticket writes nothing to the
others and does not search the whole tracker first. Merge requests of other tickets that were merged or
closed meanwhile, and declined work whose blocker is met, wait for the next run that names no ticket.

## What happens if there is no remote or forge?

The run still goes as far as it can: it prepares the branch and its commits, names the branch in a comment
on the ticket, reviews it, and hands it to you — to merge yourself, or to push and open the merge request once a
forge exists. Later runs treat the ticket as in review until the branch is merged. Where your tickets are files in
the repository, the suite's writes to them travel on the branch, so the ticket is done once the branch is merged.

The Driver reviews each handed-over branch as it would a merge request, and reports the verdict in its status
instead of a comment. With `merge` it merges the branch locally — exactly the commit its review saw, a fast-forward
or a merge commit as Git makes it, the commit naming the branch — and deletes the branch.

## Does the suite decide whether a tool is already adopted by matching dependency names?

No. Fulfilment is judged by an agent against each tool's purpose, so a tool you adopted by hand — or an
equivalent under another name — counts, and its ticket is closed with a note instead of being worked. The
parser only computes the tree's graph logic.
