# Structural extracts: require test-first collaborator units and name coverage-floor in implement checks

Type: task
Status: done
Source: GitHub issue #176, https://github.com/Art4/continuous-refactoring/issues/176 (opened 2026-10-20, closed 2026-10-24)

Pulled in from GitHub after the fact; the issue text and its comments stand below as they were.

## Issue

### Summary

A continuous-refactoring run extracted collaborators from a large type behind an existing pinning suite. The implement path kept the pin green and moved code without a red→green cycle for the new types, then treated the target’s usual “qa” command as done. The line-coverage floor (outside that command) and “one coverage-owner attribute per unit test class” only surfaced after CI or human review.

Two gaps in the suite made that likely:

1. **TDD after Extract Class** — the implement point says test-first at the seam after the pin, but for pure moves it is easy to treat “pin still green” as completion. New public collaborators need their own failing unit tests (own coverage-owner metadata on that type) before or as the extract lands.
2. **Done checks omit the coverage floor** — implement checks say to run what CI runs, but do not name a coverage-floor gate. Targets that keep the floor outside “qa” stay green locally while CI’s coverage job would fail.

### Proposal

#### Implement point

- **Any other ticket / extract or move that introduces a new type:** completion criterion for that slice = dedicated unit test class with a single coverage-owner attribute on the new type; orchestrator tests only mark collaborators as “used,” not owned. Prefer red→green: write the collaborator test first, then extract.
- **Checks:** when the target has a coverage floor (documented command or CI job that fails if line % drops), run that command after the last commit and treat a drop as a red check (fix code or ownership metadata; never lower the floor silently).

#### Optional: TDD skill discovery

- Extend the TDD skill description (or an explicit cross-link from continuous-refactoring) so structural extract / new collaborator type runs load the red→green loop, not only when the human says “TDD.”

### Non-goals

- Mandating a specific floor file name (targets differ); only requiring the suite to discover and run the target’s existing floor gate when present.
- Changing Safety Net / Guardrails tooling tracks.

### Acceptance

- [ ] Extract/move slices document the collaborator-test completion criterion.
- [ ] Implement checks mention running the target’s coverage-floor gate when CI has one.
- [ ] A short note in progress reporting that “qa green ≠ coverage floor green” when those commands differ.

## Resolution

Fixed by PR #196 (merge 64135c8, 2026-10-24). No ADR, no new glossary term.

- Implement point, step 3: a slice that brings in a type reachable from outside its file, also one an extract
  or move creates, gives it a test of its own through its public interface, written first and red, committed
  with it. A type moved or renamed as it is keeps its tests. Coverage-owner attributes stay the target's
  convention.
- Implement point, step 4: every gate the target's CI runs over the whole project (a coverage floor, say) runs
  in full, with the documented command or as CI runs it. A gate that cannot run locally is named as not run;
  the merge request still opens and CI decides. Housekeeping inherits this through step 4.
- Review: a new reachable type without its own test is a Spec finding. The MR description names a gate left
  to CI.
- Docs: FAQ entry on why a structural ticket starts with a test; known limitation on gates that do not run
  locally.
