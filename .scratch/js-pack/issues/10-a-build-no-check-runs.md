# A build no check runs

Type: task
Status: done

Source: checking five green update pull requests on a target, 2026-12-28 (no GitHub issue)

## Issue

A desktop app builds its pages with a bundler; Git ignores the output, and CI runs the tests, the coverage and the linter, never the build. Measured: with an import
that does not exist, the tests, the coverage floor and ESLint stay green, the build fails and the app no longer comes up. Four of the five packages in the update bot's green
pull request take effect in the build or the packaging alone. The JavaScript Pack does not mention a build, so its Safety Net counts as fulfilled.

## Decided

- No Stage of its own: there is no tool to choose, no baseline and no rollout, only a step in CI. It becomes one more point of the Fulfilment check of the Stage `npm`,
  whose Purpose it shares.
- Only where a build script exists and its output is not committed. Packing an installer, publishing and deploying stay out: slow, and not needed to see a broken build.
- A project whose Stage `npm` is done already gets the gap as a proposal at the next re-check (`track-scan.md`, *A Stage that went missing*).
- Scripts that only add to the pages another program renders stay out, as for the whole Stage.

Noted and left for later: an update bot's green pull request with a new major version is looked at by nobody, though it may behave differently.

## Resolution

PR #386. r41 passed. A real run on a target, called to check the Safety Net again, found the gap behind the closed npm ticket and closed it with one step in the test workflow.
