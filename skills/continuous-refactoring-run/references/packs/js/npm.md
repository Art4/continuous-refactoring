# npm

The recommended Tool for the Role Package Management in the JavaScript Pack. It stands for pnpm and Yarn too: which one the target uses is
told by its lock file or `packageManager` in `package.json`, and one in place is never replaced. The commands below are npm's; for the others, take
their counterparts from the installed version's help.

### `npm`

- **Purpose:** what is installed is what was tested, and it still builds.
- **Fulfilment check:** all of:
  - `package.json` names the dependencies, and exactly one package manager's lock file is committed beside it. A package whose
    `.npmrc` turns the lock file off (`package-lock=false`) has decided that, and needs none;
  - `node_modules/` is ignored by Git;
  - an install from the lock file succeeds, and once `ci-runner` is fulfilled, CI installs that way: `npm ci`, not `npm install`, which may
    change the lock file on the way;
  - once `ci-runner` is fulfilled, CI builds the project before a merge, where `package.json` has a script for it and Git ignores what it writes. Tests load the
    sources, so an update or a moved file that breaks the build leaves them green. A script that packs an installer, publishes or deploys is not meant; where
    the build is only a part of such a script, CI runs that part.
- **MR scope:** the lock file where it is missing, made with the Node.js version CI uses; `node_modules/` in `.gitignore`; the install step and the build step in CI, the build seen
  to fail locally on an import that does not exist. Two lock files →
  the one CI installs from stays, and the plan says so. No version is raised here. Also add the Housekeeping entries below to the
  target's Housekeeping list, in place of older ones for npm (`../../implement-point.md`, *Slices every kind of ticket can have*).
- **Housekeeping:** three entries, also where the Stage does not apply but a `package.json` names dependencies:
  - *Security:* `npm audit`; check: it reports an advisory that no open ticket names; brought up with `npm audit fix`, repeated until it changes nothing, and what is left as *What the audit leaves*, below;
    cut: one merge request for all of them.
  - *Updates*, only where a lock file is committed: `npm update --package-lock-only --ignore-scripts` in a temporary copy of `package.json`, the lock file
    and `.npmrc`; check: a package's version in the copy's lock file differs from the committed one, other lines do not count; brought up with `npm update`,
    repeated the same way; cut: one merge request for all of them. Neither of these is a check for it: `npm outdated` shows the direct packages alone, and with `--all`
    it never comes back empty; `npm update --dry-run` lists no packages on npm 8 and writes into `node_modules/` all the same.
  - *Major upgrades:* `npm outdated --json`; check: a direct package's `latest` has a higher major number than its `wanted`; cut: one merge request per
    package and major version.

  npm has no list of advisories to ignore, so no exception is proposed for it.

  **A build CI does not run before a merge** (the Stage's last point) is run by the unit itself: on the default branch, then on its own.
  A package that breaks it is treated as one that turns the tests red. The description names the build and its result, or why it could not run.

## Reading npm's answers

- **A fix may be a step back.** Where no newer version helps, `npm audit` offers an older one, and calls it a major like any other
  (`isSemVerMajor`). Compare each `fixAvailable` with the version installed; an older one is no fix. So never `npm audit fix --force`, which takes them all.
- **`npm audit fix` takes no selection.** A package that an update bot's open pull request raises as well may stay in the unit; the description names the overlap.
- **The Node.js version counts.** npm installs a version whose `engines` leaves out the project's Node.js and only warns (`EBADENGINE`). A version
  that brings a warning the default branch does not give is not within reach. The range of the direct package that pulls it in is narrowed in
  `package.json` to releases that fit, `~26.0.12` for `^26.0.12` say: npm's commands and the checks then keep to it by themselves, where a package only put back would be
  raised again by the next run. It gets a ticket that names the Node.js version it waits for and the range to restore. A published package's own `dependencies` are
  not narrowed, since its users get that range: there the package is left as it was, and the ticket says so. Run the commands on
  the Node.js version CI uses, since `npm audit` and `npm outdated` answer by it.
- **Development packages count.** No `--omit=dev`: what is built or shipped with them, Electron or a bundler say, stands there too.

## What the audit leaves

Most of what `npm audit` lists are packages that only depend on a vulnerable one. After the fix, follow `via` down to the packages with an advisory of their
own, and `effects` up to the direct packages (`isDirect`) that pull them in. Then per **direct package**:

- a newer major version of it brings none of its advisories, and `engines` allows it → it belongs to this unit, as any fix that needs a major; `npm audit fix` runs again after it;
- none does → one ticket per direct package, not one per line of the audit: its title names the package, its text the advisories it pulls in, by ID, and
  why no version helps. Two direct packages behind the same cause, one a plugin of the other or both waiting for the same Node.js version say, share a ticket. A package no longer maintained is named as such with its successor, and an
  `overrides` entry that forces a newer indirect version is at most proposed there: the unit sets none, since the package was never tested with it.

A later run reads that ticket as open for every package it explains: they stay out of the unit.
