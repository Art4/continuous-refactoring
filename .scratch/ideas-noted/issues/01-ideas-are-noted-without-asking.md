# Ideas are noted without asking

Type: grilling
Status: done

Source: maintainer, 2026-12-27, after the first onboarding of a JavaScript target (no GitHub issue)

## Issue

The Housekeeping ticket exists only for refactoring ideas, but agents had to ask a human before each one, and the
suite's own runs left none. Without an automatism the ticket makes no sense. A setting should allow asking first; the
default is automatic.

## Decided (grilled 2026-12-27)

- Q1: agents at other work and the suite's own runs both note ideas.
- Q2: the paragraph in the instruction file is the setting: post directly (default) or ask first; missing, runs note none.
- Q3: the human is still asked once, for the paragraph itself, in an autonomous run too.
- Q4: only changes of structure that keep behaviour, with place, change and reason, come across in passing, not known
  yet. No bugs, no security weaknesses, no credentials.
- Q5: an autonomous run may carry out an idea only an agent wrote; the merge request is the control.
- Q6: with two Housekeeping tickets open, the younger, without asking.
- Q7: the older paragraph counts as asking first; the Housekeeping report points to the new one, nothing is rewritten unasked.
- Q8: a run notes its own review's notes, which also stay in the merge request, and what it came across while reading for plan and
  build. No structural candidates, no dismissed findings.
- Q9: once at the end of the run, a comment per idea, linked in the closing report; with the asking form one decision
  point in an interactive run, the report alone in an autonomous one.
- Q10: a run that worked the ideas notes none. No cap and no minimum for now.
- Q11: a comment that names the idea turns it down; it is left alone with the reason and not noted again.
- Q12: no open Housekeeping ticket → none is created, the ideas stand in the report.
- Q13: ADR-0112, playbook, FAQ, and a scenario with three variants.

## Resolution

PR #373, ADR-0112. The rule stands in `noting-ideas.md`. Played: r34 A, B and C, pass, every line.
