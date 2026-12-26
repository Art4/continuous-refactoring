# Composer

The Tool for the Role Package Management in the PHP Pack. Most PHP Tools wait for it.

### `composer`

- **Purpose:** dependency management for the Composer stack.
- **Fulfilment check:** `composer.json` is present; `composer.lock`'s git treatment matches `composer.json`'s `type`: committed for `type: project` (or any other non-library type), gitignored for `type: library`. Install runs locally, and in CI once CI can run it.
- **MR scope:** the composer files and the lockfile per the type-dependent rule above; `vendor/` added to `.gitignore`; a missing or generic `description` in `composer.json` is derived from the target repo's README or existing code where possible, left empty if it cannot be derived. No tool adoption inside this merge request. Also add the Housekeeping entries below to the target's Housekeeping list (`../../implement-point.md`, *Slices every kind of ticket can have*).
- **Housekeeping:** three entries. Security: `composer audit --format=json`; check: it reports an advisory; brought up with `composer update <package> -W`, or with `composer require <package>:<constraint> -W` where the constraint allows no fixed version; cut: one merge request for all of them. Advisory exceptions go in `config.audit.ignore` of `composer.json`, an object from advisory ID to reason; `audit.block-insecure` is never set to `false`. Updates, only where `composer.lock` is committed: `composer outdated --format=json`, the packages whose `latest-status` is `semver-safe-update`, brought up with `composer update`; cut: one merge request for all of them. Major upgrades: `composer outdated --direct --format=json`, the packages whose `latest-status` is `update-possible`; cut: one merge request per package and major version, which widens the constraint (`^6 || ^7`) where `composer.lock` is not committed.
