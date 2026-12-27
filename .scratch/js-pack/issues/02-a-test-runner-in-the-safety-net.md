# A test runner in the JavaScript Pack's Safety Net

Type: task
Status: done

Source: a walk-through of release 0.16.0 on a JavaScript target, 2026-12-27; maintainer discussion the same day (no
GitHub issue)

## Issue

For a project of JavaScript alone the Safety Net was fulfilled by a CI file and an `.editorconfig`. No Stage asked
for tests, and structural work and dependency upgrades were free from there on. The Pack was built for PHP projects
with some frontend, where PHP brings the tests.

## Decided

- One Tool, `js-test-runner`, for the Role Testing in the scope `js`, with one Safety Net Stage. It stands for every
  runner, as `ci-runner` does for every CI; a runner in place is never replaced.
- Approach B, tried first: one JavaScript Pack whose Stages carry conditions of their own. Rejected for now: one Pack
  without conditions (a PHP project's Safety Net would wait for tests of a few page scripts), and two Packs, `js` and
  `node` (package management is needed on both sides of that cut). How the Packs are cut stays open and is tested in
  the field; the Stages can move to a Pack of their own later. An ADR follows once it is settled.
- The condition asks what the JavaScript is, a program of its own or scripts added to another program's pages, not
  whether the project has PHP. JavaScript that has tests already is in.
- Fulfilled: one command, at least one test that compares what the project's own code gives, green, in CI. A type
  check, a linter or a build is no test.
- A fresh adoption takes `node:test` for code that runs in Node.js, Vitest where the code is built with Vite or needs a
  DOM, and writes one small test seen to fail.
- Left for a later Stage: a runner setting that turns a test without an expectation red.

## Resolution

PR #371. Played: r33 A and B (new) and r10; r33 A failed one line that the scenario had wrong. The core rule on new tests
in a tooling ticket gained an exception for a test the Pack file asks for.
