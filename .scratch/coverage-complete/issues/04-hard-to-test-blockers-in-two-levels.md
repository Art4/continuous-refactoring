# 04 — Hard-to-test blockers in two levels

Type: task
Status: open
Blocked by: 01

From `../spec.md`, Q26 (a), noted for later. Today every blocker for code that cannot be tested carries the Candidate
mark, and where an architecture decision is open the plan asks through *Open questions*.

The idea: two levels. A blocker a local reshape can solve (split a class, pull out a static call site) carries the
mark and Investigation works it; one that needs an architecture decision (a DI container, removing a global registry,
a framework mechanism) carries no mark and goes to the human. The plan judges the level and says why.

Take it up when plays or field runs show runs ending at such questions often.
