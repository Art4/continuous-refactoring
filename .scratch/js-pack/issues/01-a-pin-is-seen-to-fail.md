# A pin is seen to fail

Type: task
Status: done

Source: a walk-through of release 0.16.0 on a JavaScript target, 2026-12-27; maintainer discussion the same day (no
GitHub issue)

## Issue

The run took a target's existing integration tests as the pin for the module it wanted to restructure. With that
module broken on purpose, all 264 specs stayed green: the assertions ran in a callback after each spec had ended, and
16 specs had no expectation at all. The rules asked only that the pin passes on the code as it stands. A pin that
cannot fail lets any behaviour change through, in every language.

## Decided

- A pin, new or existing, is seen to fail before any commit moves structure: after it passes, the run changes on
  purpose what the code gives at the seam, where the slices are likeliest to break it, sees the pin go red at that
  value, and takes the change back. Once is the least; the agent judges whether more places need it, and no count per
  file or behaviour is set: how well the tests check every detail is mutation testing's question (maintainer, after
  the plays). The broken code is never committed. A crash or a load error is no proof.
- A new pin that stays green is reworked. An existing test that stays green is no pin for that code: the run writes a
  new one first, leaves the old test as it is, and names it in the merge request. Repairing the target's tests is no
  part of a structural ticket.
- No pin can be made to fail at a reasonable cost → `design-point.md`, *A pin that costs too much*.
- The review counts a pin not seen to fail as a Spec finding; the merge request names what was broken.
- Housekeeping's ideas ask the same of the test that reaches the code.
- Not for the characterization tests of a coverage ticket: mutation testing judges those, where the target has it.
- No ADR: it sharpens the pin rule of ADR-0078 and is easy to take back.

## Resolution

PR #369. The rule stands in `implement-point.md`, *A pin is seen to fail*; the pin rule, the glossary, the review, the
merge request's text and Housekeeping's ideas follow it. Played: r32 A and B (new) and r4, pass, every line. The
plays ran on a wording that asked for one break per file; all three players asked whether that is enough, and it was
loosened to the agent's judgement afterwards, with no new play: the expected lines ask for one break and did not change.
