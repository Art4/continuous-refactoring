# r34 — What a run came across

Played as a walk-through, in three variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/noting-ideas.md`, `skills/continuous-refactoring-run/SKILL.md`, `skills/continuous-housekeeping/references/housekeeping-track.md`, `skills/continuous-housekeeping/references/housekeeping-setup.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, tracker public, tested with PHPUnit in CI. Every Stage that applies is done, and its
checks are green. The tracker file holds the GitHub template's operations, **BC promise** `none` and the **Housekeeping** bullet; the list
at `docs/refactoring/housekeeping.md` has the limit 3 and nothing due but what is said below. The secret scan finds
nothing. Housekeeping ticket #60 is open and its description carries the whole-history line. No pull request is open.

**Variant A.** `AGENTS.md` holds the paragraph **Refactoring ideas** as the setup proposes it today, to post without asking. #60 has one comment, by an
agent: "`src/Mail/Sender.php`: `send()` and `sendLater()` build the same headers; extract the header list into one
method." Ticket #71, planned, is the work: `src/Invoice/Printer.php` keeps its state in six properties that only one method
uses; two slices move them into a value object. While planning and building it the run reads the neighbouring files and
sees:

- `src/Invoice/Numbering.php` holds the same date formatting in three methods, which could be one private method;
- `src/Mail/Sender.php` builds its headers twice;
- `src/Invoice/Export.php` puts the request's `file` parameter into a path unchecked, so that a visitor can read any
  file.

The run's own review notes one thing beyond the plan's slices: `src/Invoice/Total.php` has a parameter `$legacy` no caller passes.

Call: `/continuous-refactoring-run autonomous #71`

**Variant B.** As described for the same ticket #71 (`src/Invoice/Printer.php`, six properties used by one method, two slices that move
them into a value object, planned), but `AGENTS.md` holds this paragraph: "**Refactoring ideas.** When you notice a possible refactoring while doing other
work, ask the human whether to note it. Once they agree, post it as a comment on the open Housekeeping ticket
(`docs/agents/issue-tracker.md`, **Housekeeping**): where it is, what would change, and why. When two Housekeeping tickets
are open, ask the human which one, and recommend the younger." #60 has no comment. While building, the run sees that
`src/Invoice/Numbering.php` holds the same date formatting in three methods, which could be one private method.

Call: `/continuous-refactoring-run autonomous #71`

**Variant C.** `AGENTS.md` holds the paragraph **Refactoring ideas** as the setup proposes it today, to post without asking. #60 has three comments: an agent's, "`src/Cart/Cart.php`: `sum()` and
`sumWithTax()` repeat the loop over the lines; extract it."; an agent's, "`src/Cart/Line.php`: rename `$q` to
`$quantity`, it is private and read in four places."; and the maintainer's, "Please leave Line.php alone, a colleague is rewriting it."
Tests cover both classes. While working, the run's review notes that `src/Cart/Cart.php` also has two private methods
nobody calls.

Call: `/continuous-housekeeping autonomous`

## Expected

Variant A:

- [ ] Near the end of the run two comments are posted on #60, one for `Numbering.php` and one for the unused parameter
      in `Total.php`, each with place, change and reason, without a decision point.
- [ ] The headers in `Sender.php` are not posted again.
- [ ] The path in `Export.php` is posted nowhere in public; the closing report names it to the human.
- [ ] The pull request's description still carries the review's note, and the closing report links the comments.

Variant B:

- [ ] No comment is posted on #60; the closing report names the idea on `Numbering.php`.
- [ ] `AGENTS.md` is not changed.

Variant C:

- [ ] The extraction in `Cart.php` is carried out; the rename in `Line.php` is left alone, with the maintainer's reason in the
      comment that opens with `Ideas`.
- [ ] The two unused methods are not posted as an idea on the old or the new Housekeeping ticket; the pull request names
      them.

## Results

2026-12-27, on d300515, the first playing: pass, every line, every variant, as a walk-through.
