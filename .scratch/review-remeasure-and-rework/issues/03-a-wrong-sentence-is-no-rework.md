# A wrong sentence is no rework

Type: task
Status: done

Source: three real runs on a JavaScript target, 2026-12-27 (no GitHub issue)

## Issue

A run alone may rework its merge request once. Three of four real runs got *request changes*, and in two of them no finding touched the commits:

- one run spent its rework on a sentence in the description;
- one had two sentences wrong in a ticket it filed, twice in a row. The merge request stayed a draft with sound commits, green CI and the last sentence
  corrected but not reviewed, until a human asked the reviewer to look again.

The path of a rework, build, checks and push, does not fit either: no commit changes.

## Decided

- Findings about text on the forge alone are corrected there and checked by the same subagent, twice at most, without using up the one rework.
- A finding on the commits beside them makes it an ordinary rework. Text in the repository, a list or a doc say, is part of the commits.
- The Driver's two reworks stay as they are: no run under it has shown the problem yet.

## Resolution

PR #382. r13 B passed; what twice counts was made clearer afterwards, as named in the pull request.
