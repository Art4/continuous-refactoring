# Housekeeping

Recurring maintenance for this project. Each run of the suite's Housekeeping checks every entry and works the
first one that has something to do, in one merge request. Ideas for a refactoring go on the open Housekeeping
ticket as comments.

Limit: 3 open Housekeeping merge requests
Secret scan window: the last 500 commits of the default branch

## Entries

- Security: `composer audit --format=json`. Check: it reports an advisory. Cut: one merge request per package.
- Updates: `composer outdated --format=json`, the packages whose `latest-status` is `semver-safe-update`, brought
  up with `composer update`. Check: it lists a package. Cut: one merge request for all of them.
- Major upgrades: `composer outdated --direct --format=json`, the packages whose `latest-status` is
  `update-possible`. Check: it lists a package. Cut: one merge request per package and major version.
- Security, npm: `npm audit --json`. Check: it reports an advisory. Cut: one merge request per package.
- Updates, npm: `npm outdated --json`, the packages whose `wanted` is newer than `current`, brought up with
  `npm update`. Check: it lists a package. Cut: one merge request for all of them.
- Major upgrades, npm: `npm outdated --json`, the packages whose `latest` has a higher major version than
  `current`. Check: it lists a package. Cut: one merge request per package and major version.
- Re-check the project's quality tooling: is every tool set up so far still in place and running, and is there a
  further one to set up? File a ticket for each gap. Check: none, on every run with nothing else to do.

## Left out

Nothing so far.
