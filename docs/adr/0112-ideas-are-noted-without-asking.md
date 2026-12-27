# Ideas are noted without asking

> Amends [ADR-0106](0106-housekeeping-is-an-ideas-ticket-and-a-list-without-state.md): the line in the instruction file
> has agents note a refactoring idea on the Housekeeping ticket without asking each time, and the suite's own runs note
> theirs there too.

Since ADR-0106 the Housekeeping ticket holds nothing but refactoring ideas. The line in the target's instruction file
told an agent to ask the human before each one, since a comment on a tracker is a write nobody asked for. The suite's
own runs left nothing there: what a review saw beyond the plan stood in a merge request's description and was
forgotten once that was merged. A ticket that exists for ideas stayed empty.

## Decision

- **The line says to post without asking.** Agreeing to the line is the consent to the comments that follow from it. A
  human is still asked for the line itself, in an autonomous run too.
- **The line is the setting.** It has an asking form, and without it the suite's runs note nothing. Agents outside the
  suite read the instruction file and nothing else, so a setting in the tracker file would not reach them.
- **An existing line keeps its meaning.** The older wording counts as the asking form and is never rewritten unasked.
- **A run notes** what its own review left for later and what it came across while reading the code, once at its end.
  Structural candidates stay out, as they get tickets; so do bugs, security weaknesses and credentials.
- **A run that worked the ideas notes none.** Its review would find more, and a daily Housekeeping would feed itself.
- **A human turns an idea down** in a comment on the ticket. It is left alone, and not noted again.

An idea only an agent has written may be carried out by an autonomous run. The limits of ADR-0106 hold: small,
behaviour kept, covered by tests, commits of its own. The merge request is where the human decides.

## Considered Options

- **A bullet in the tracker file as the setting.** Rejected: agents at other work would have to read a second file.
- **Asking stays the default.** Rejected: the ticket has no other use, and an autonomous run has nobody to ask.
- **A cap or a minimum of ideas per run.** Left out until a target shows too many small merge requests.
- **Structural candidates not chosen go there too.** Rejected: they already have a way to tickets of their own.
