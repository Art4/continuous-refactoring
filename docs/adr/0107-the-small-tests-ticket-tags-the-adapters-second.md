# The small tests' ticket tags the adapters second, and names the run it measures

> Amends [ADR-0105](0105-small-tests-for-every-class.md): after the sorting, a second part gives the adapters their
> group, and the ticket's list names the run of the fulfilment check.

In a target the ticket "Test Coverage: Small" was worked in four parts against `--group small` alone, a stricter
figure than the Stage's run over `small`, `adapter` and `intent-unclear`. The text that set the list said "that run",
and the coverage ticket's description said "measured over the small tests alone"; both read as the narrower run. No
part gave the adapters their group early, so once the classes a split could bring to small were done, the list was
dominated by adapters, and the distance to the Stage was overstated.

## Decision

- **One run.** The list, the fulfilment check and the ticket's text name the same run,
  `--group small,adapter,intent-unclear`. A part's merge request gives that run's line coverage before and after,
  with what it counts, and how many classes are left; no second figure for `--group small` alone. A ticket whose text
  names another run gets one comment naming this run and why; its description stays.
- **The adapters, second.** After the sorting, a part with no class gives the medium or large test of each adapter the
  group `adapter`, with its reason and a comment beside it, and files the extraction tickets for adapters with logic
  of their own. It writes no test; an adapter without a medium or large test stays on the list for its own part. It is
  cut by folder like the sorting, and the list is read again after it.
- **Done without state.** The part is done once its merge request has merged; where the plan finds no adapter, a
  comment on the ticket says "Adapters: none found". An adapter that comes later gets its group in its own part.

## Considered Options

- **The sorting tags the adapters too.** Rejected: sizes need few reasons a reviewer checks at once, each adapter
  needs one of its own and perhaps a ticket; together they no longer fit one sitting.
- **No part of its own, adapters tagged in their own part.** Rejected: that is what overstated the distance.
- **A second figure for `--group small`.** Rejected: it measures a goal the Stage does not have, and invites chasing
  it.
- **Judging in every run whether every adapter is tagged.** Rejected: a judgement each run repeats; a merged merge
  request or a comment is found by searching.

## Consequences

- A ticket whose sorting merged before this change gets the adapters part next, before any further class.
