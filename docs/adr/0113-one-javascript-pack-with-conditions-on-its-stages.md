# One JavaScript Pack, with conditions on its Stages

The JavaScript Pack began as ESLint beside PHP. It now also holds a package manager, a test runner, coverage and a type
check, and it meets very different targets: a few scripts on the pages of a PHP application, a single-page application
beside a PHP API, a command-line tool, a desktop app. What one of them needs is wrong for another: a PHP project's
Safety Net should not wait for tests of its page scripts, and a program in JavaScript alone should not pass for safe
without any. So either the Packs are cut by the kind of target, or one Pack tells the kinds apart.

## Decision

- **There is one JavaScript Pack**, scope `js`, for all JavaScript of a target's own.
- **A Stage that does not fit every such target carries an `applies_when`** of its own. The others need none: ESLint fits
  page scripts and programs alike.
- **The condition asks what the JavaScript is**, a program of its own or scripts added to pages another program renders.
  It does not ask which other languages the target has: a single-page application needs tests beside PHP as well.
- **A Tool stands for a task, not for one product,** where projects have already chosen: one Tool for every test runner,
  one for every package manager. What is in place is kept.

This held in the scenarios, which play page scripts beside PHP, a single-page application beside PHP and a program in
JavaScript alone, and in the real runs on one target, a desktop app. A dry run on a PHP application with a
built frontend kept the cut too, but there the kind was a close call. No real run has been on such a project yet. Should one show that the conditions do not carry, the Stages can move to a Pack of their own.

## Considered Options

- **One Pack without conditions.** Rejected: the Safety Net of a PHP application with a few page scripts would stay open
  until those scripts had a test runner, and Guardrails and structural work would wait for it.
- **Two Packs, for the web and for Node.js.** Rejected: the cut runs through the Tools. A frontend with a build needs
  the package manager, the test runner, coverage and ESLint as much as a server does. Both Packs would hold the same
  files, or one would require Stages of the other; a target with both kinds would have to fill each Role twice.
- **The Stages of a program only where the target has no PHP.** Rejected: it leaves out the single-page application
  beside PHP, and it asks about the neighbour instead of the code.

## Consequences

- Whether JavaScript is a program of its own is the agent's judgement. Between the two kinds, two runs may differ; a
  rejection or a first test settles it for good.
- A Stage that requires one which does not apply does not apply either. The parser reads such a Stage as declined today;
  that is to be corrected.
- A new JavaScript Tool goes into this Pack. The question to answer for each of its Stages is whether it fits page
  scripts too.
- A Stage is judged once for the target. How one with several JavaScript programs is judged, a workspace say, is
  open until a target shows the need.
- TypeScript sources are not covered. Whether they join this Pack or get one of their own is a decision of its own.
