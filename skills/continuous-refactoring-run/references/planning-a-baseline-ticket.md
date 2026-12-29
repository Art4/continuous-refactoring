# Reference: planning a baseline ticket

The design point's plan for a baseline ticket (`design-point.md`, steps 1 and 3), found below by its Stage, whatever
its title. A part has no Housekeeping slice: the adoption carried it.

"PHPStan Level N: shrink the baseline" stays open until the baseline is empty, and takes one merge
request after another. Each run plans the next **part**.

1. Read `phpstan-baseline.neon` and group its entries by root cause: the same message pattern and
   identifier, across files. `$db might not be defined` in nine files is one group.
2. The ticket's newest plan names a group that still has all its entries, or a rollout's rule and paths not yet
   taken in, and nothing blocks that part (`worklist.md`, step 3) → that plan stands, and no new one is written.
3. Otherwise pick this merge request's part, and give it a name of two or three words: the group that touches input from outside the application
   first; else the group one fix removes the most entries of. A group too large to review in one merge
   request is cut by file, and the plan names the files of this part.
4. Read every file of the part and plan the fix that removes the finding at its cause. Entries are
   removed by fixing code; an `ignoreErrors` entry moved elsewhere or an inline ignore is no fix.
5. `Done when`: the baseline, regenerated, no longer holds the part's entries, is shorter than before,
   and the test suite is green. `This merge request` names the part and counts the entries that stay.

The regenerated baseline may hold a new entry — a finding the fix surfaced and cannot remove — as long as
it is shorter overall. The merge request names each new entry and its reason. When the baseline would not
become shorter, or a finding is to be ignored for good, the ignore rule goes into `phpstan.neon` instead,
and only after the human allows it: that is an open question, and the run ends with it named.

PHPMD's rollout is planned the same way, with the rules in place of the groups: a rollout ruleset exists → its rule is this merge request's; otherwise read the `<exclude>` entries marked `Not yet:` in the PHPMD config, count the findings of each rule with the rule included, and take the one with the fewest (`packs/php/phpmd.md`, *Taking in a rule*). The part is that rule whole, or its next path step, or its last. *Done when* PHPMD reports nothing with the main config and with the rollout ruleset where it is left, the rule's `<exclude>` is ended as its `Recommended:` says after its last part, and the test suite is green. `This merge request` names the rule, the paths of the part, and the paths and rules that stay.

A strict PHPUnit Stage's rollout is planned the same way, with the Stage's switches in place of a rule (`packs/php/phpunit.md`, *Rollout*). The part is the next test paths, or the last, which moves the switches into the main config. *Done when* the test suite is green with the main config and with the rollout config where it is left, and the part's paths are in the rollout config, or after the last part the switches in the main config.

PHP CS Fixer's rollout is planned the same way, with the rule in progress in place of the group (`packs/php/php-cs-fixer.md`, *Taking in a rule*). A rollout file exists → its rule is this merge request's; otherwise measure the rules marked `Not yet:` in the main config and take the one in the fewest files. The part is that rule whole, or its next path step, or its last. *Done when* `check` reports zero diffs with the main config and with the rollout file where it is left, the rule's line is ended as its `Recommended:` says after its last part, `php -l` on the floor PHP passes over the changed files, and the test suite is green. `This merge request` names the rule, the paths of the part, and the paths and rules that stay.

PHPStan Strict Rules' rollout is planned the same way, with a strict rule in place of PHP CS Fixer's (`packs/php/phpstan.md`, *`phpstan-strict-rules-rollout`*); *Done when* `vendor/bin/phpstan analyse` is green with the main config and with `phpstan.rollout.neon` where it is left, and the test suite is green.

ESLint's suppressions and rollout are planned the same way, with the suppressions of one or more rules or a rule's path step as the part (`packs/js/eslint.md`). *Done when* `npx eslint .` exits 0, the part's entries are gone from the suppressions file or its rule is on for the part's paths, and the test suite is green.

The type check's unchecked files are planned the same way, with a file marked `// @ts-nocheck` as the part (`packs/js/tsc.md`). *Done when* `tsc` exits 0 without the part's marks, the code without its comments is the same as before, and the test suite is green.

A group that only a behaviour change could remove is skipped and named in the plan under `Decisions`.
When only such groups are left, the first of the *Two findings* applies (`design-point.md`, step 4): the baseline cannot become
empty, so the level above cannot be raised. The open question names what follows from each answer. Where a
human then chooses the rejection, it is that of the next level's Stage, with this as its reason
(`rejection.md` then deals with the levels above it), and the baseline ticket is closed with a note
pointing to it.

## A coverage ticket

A baseline ticket whose list is the classes under 100 %: "Test Coverage: Complete — cover the remaining classes",
or, measured over the run its Stage names (`--group small,adapter,intent-unclear`), "Test Coverage: Small — a small test for every class"
(`packs/php/code-coverage.md`). It writes tests, which no other baseline ticket does.

1. **The list.** Run the coverage the target's way and read the per-class numbers (PHP: the Clover report); code
   outside a class counts per file. A part a comment on the ticket names as blocked, by a ticket not yet done, is
   left out. Until every test is sorted by size, the small tests' ticket's part is the sorting, and then the adapters, as its
   Stage says (`packs/php/code-coverage.md`, *Sorting by size*, *The adapters*).
2. **The newest plan** stands while its class is still under 100 % and not blocked.
3. **The part.** The most to gain where code changes: per class, how often its file comes up in the last 300
   commits of `git log --name-only`, times its uncovered lines; the highest first, so a class with a few lines left
   does not crowd out one with many. Read the class and its callers.
4. **The plan**, per uncovered stretch of the class:
   - the **tests**: characterization tests through the class's public interface, holding what the code does as it
     stands, also where that looks wrong; a snapshot (golden master) where the output is large. They carry no size,
     and use no I/O as a rule; real collaborators only where the class runs only with them, the plan saying why.
     The small tests' ticket writes small tests of what the class should do instead, where that is on record, and asks
     the human where it is not, as its Stage says;
   - the **dependency-breaking change** a test needs to get in, like those in the catalogue of the Tool's `details` files
     (PHP: `packs/php/code-coverage.md`, *Dependency-breaking*), one per commit, before that test;
   - a stretch no test reaches, as the code stands or with such a change, stays uncovered: a ticket is filed for it as `filing-a-ticket.md`
     says for a proposal without a Stage, with the signal *Untested or hard to test*, and a comment on this ticket
     names what stays of the part as blocked by it. Where no part is left that is not blocked, the ticket gets as its blockers
     (**Blocked by**) every ticket that blocks one of its parts: the one filed now and those its comments name; once one of them is done, its part is workable again (`worklist.md`, step 3). No plan is written then,
     the Claim stays, and the run goes back to the Track choice (`track-choice.md`, *Coming back here*).
     The ticket, the comment and the **Blocked by** line are laid out in the filing's one decision point.
5. **The cut.** A reviewer reads the merge request in one sitting. Changes to production code stay few and small;
   tests alone may run longer, since they show that production code does not change. Where the class does not fit,
   the part takes the stretches that do, and the plan names the lines left.

*Done when*: the coverage-enabled run is green, the part's class is at 100 % or what is left is named as left or
blocked, and `.coverage-floor`, where there is one (`coverage-service.md`), holds the value step 4 of `implement-point.md` measured locally, rounded down to the decimals the file holds; that commit is no slice of its own, step 4 makes it. `This merge request`
names the class, the lines left, the tickets filed, and the bugs filed (`implement-point.md`, step 3).
