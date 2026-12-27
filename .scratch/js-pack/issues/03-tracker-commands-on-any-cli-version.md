# Tracker commands work whatever version of the tool is installed

Type: task
Status: done

Source: the first real run of the suite on a JavaScript target, 2026-12-27 (no GitHub issue)

## Issue

The GitHub template's **Linked merge request** reads `gh issue view <n> --json closedByPullRequestsReferences`. `gh` 2.46.0,
the version Ubuntu ships, does not know that field and ends with "Unknown JSON field". The onboarding checks only
**Search** and **Merge requests**, so the command reached the target's tracker file unchecked. No text says what a later run does
when a command of the section fails.

## Decided

- Neutral, not for one version (maintainer): targets are worked on machines with different versions of the tool.
- The template asks GitHub's API through `gh api graphql`, which passes the query through whatever the version of `gh`. Every other `gh` field
  the skills name is known to 2.46.0.
- For any tool and any bullet, those in tracker files already written too: an error about the command itself is never
  an empty result; the run gets the answer another way, the API first, and reports the corrected command.
- The run does not change the tracker file by itself: it is the target's.

## Resolution

PR #372. The template command was run on a real repository with `gh` 2.46.0, for an issue with a pull request and one
without. No scenario played; the rule for a refused command is tested by the next real run on a target with the old bullet.
