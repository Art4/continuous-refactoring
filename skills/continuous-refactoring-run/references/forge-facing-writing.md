# Reference: writing for the target's tracker and forge

Applies to every text the suite leaves in the target: a ticket's title and text, a comment, a closing
note, a rejection's reason, a merge request's description. Its reader has never seen the skill suite and
cannot open its files.

Write each sentence from the thing itself:

- **State the rule or the finding in plain words**, where the suite's own texts would cite one of their
  files.
- **Describe the actual thing**, where the suite's own texts would use one of their terms — candidate,
  Stage, Role, Tool, Track, Safety Net, fulfilled, decision point: "PHPStan is not set up yet".
- **Keep every external fact as concrete as it is**: a tool's or feature's real name ("PHPStan Level 0"),
  a file and line of the target, the behaviour observed, the number of a ticket or merge request.
- **Give a figure with what it counts** — "Clover statements of `src`" — and, where the change moves it, the value
  before and after as two values: "from 61.2 % to 64.8 %". A tool's behaviour is stated as it was measured.

**The words a later run searches for stay as written:** the line `Plan` opening a plan, `Open question`
opening a question (`design-point.md`), and `Opener: <tool>` (`tooling-model.md`, *An Opener*). What follows
each of them is written by the rules above.

**The suite's mark.** Every text the suite posts where someone can reply — a comment on a ticket or a merge request,
a reply in a review thread, a review's body — opens with the line `<!-- continuous-refactoring:comment -->`, a merge
request's description and a ticket's own text excepted. A forge hides it; a tracker that shows HTML as text shows
it. Such a text is a **suite comment**, and so is one that opens with `Plan` or `Open question` without the mark,
as older ones do; any other is a person's, whatever account wrote it. "Opens with" in the suite's texts means the
first line after the mark. The form is `continuous-refactoring:<kind>`. Beside `comment`, Housekeeping marks its merge requests'
descriptions with `housekeeping`, its ticket's text with `housekeeping-ticket`, and the line about the scanned
history with `secret-scan-full` (`../../continuous-housekeeping/references/housekeeping-track.md`).

**Before posting,** read the draft as that stranger: a sentence that leans on a path or a term only the
suite knows is rewritten from the rule or finding it stands for.

Example — "Closing this: the fix would start storing data the application drops today, which changes
behaviour instead of structure." The function, the parameter and the target's file paths stay in the text;
they live in the target, where the reader can open them.
