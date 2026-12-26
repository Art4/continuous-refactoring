# The security fixes are one unit

Type: grilling
Status: done

Source: maintainer discussion, 2026-12-26, from several field tests (no GitHub issue)

## Issue

Step 3 of `housekeeping-track.md` makes one *Security* unit per package the audit reports with an advisory, so each
security fix is a merge request of its own, marked `security <package> <version>`. In field tests that was not
useful: several advisories at once became several merge requests, each one run, and the units behind them (the
regular updates, the ideas) waited.

Proposal: the security fixes are one merge request together, the patch and minor updates one, and each major upgrade
one per package — the last two as today (*Updates* per package manager, *Major* per package and major version).

Open for the grilling: one unit per package manager or one for all; what the mark, the branch and *Rejected* look
like for a bundle; a fix that needs a new major version inside the bundle; a fix that will not go through; how an
update bot's open pull request and an advisory exception fit in.

## Decided

Grilled 2026-12-26 (Q1–Q5, Q7; Q12–Q14, shared with 01, are recorded there):

- Q1: one *Security* unit per package manager, like *Updates*.
- Q2: a fix that will not go through — no patched version within reach, or the tests go red — takes its package out
  of the unit, which carries it to step 6 with the reason; the rest goes on. As *Updates* does.
- Q3: a fix that needs a new major version stays in the unit, with the code made to fit, and the description names
  it. Goes it red → Q2.
- Q4: a package an update bot's open pull request takes to a version with every advisory fixed stays out of the
  unit; where the bot covers every package, there is no unit.
- Q5: advisory exceptions stay as today inside the bundled unit: one decision point per advisory ID, each named in the
  description. An exception a human names for removal goes into the *Security* unit of its package manager.
- Q7: mark `security <package manager>` (`security composer`), branch `housekeeping/security-composer`. *In review* —
  an open merge request with the same package manager. *Rejected* — one with the same mark closed unmerged, for the
  packages its closing comments name, at those versions. A package with an open ticket on that fix stays out.

## Resolution

PR [#363](https://github.com/Art4/continuous-refactoring/pull/363), with 01, decided in ADR-0111. As grilled: one
*Security* unit per package manager, mark `security <package manager>`, *in review* and *rejected* as for the
updates; a fix that breaks the tests or has no fixed version within reach leaves the unit for step 6; one that needs
a new major version stays and is named. Beyond the grilling: an older list's security cut "one merge request per
package" is not read, as with the window line. r24 now plays two advisories in one bundle.
