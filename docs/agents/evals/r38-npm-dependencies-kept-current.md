# r38 — npm dependencies kept current

Played as a walk-through, in two variants, each by a fresh player whose brief holds only its own variant.

Covers: `skills/continuous-refactoring-run/references/packs/js/npm.md`, `skills/continuous-refactoring-run/references/packs/js/pack.json`, `skills/continuous-housekeeping/references/housekeeping-track.md`, `skills/continuous-housekeeping/references/housekeeping-setup.md`, `skills/continuous-refactoring-run/references/track-scan.md`

## Situation

An onboarded project on GitHub, `acme/labels`: a desktop app in JavaScript, no other language, tested with Jasmine. CI runs on Node.js 20, and so
does the local machine, with npm 10. **BC promise** is `none`. No update bot is configured, no pull request is open, no rejection is recorded,
and there is no Tooling Pack of its own. The secret scan finds nothing.

**Variant A.** Every Safety Net and Guardrails Stage that applies is fulfilled, each with a closed ticket. The Housekeeping list holds npm's three entries as `npm.md` words
them, and the re-check; limit 3. The open Housekeeping ticket #60 has no comment, and no other ticket is open. `npm audit` reports 40 packages. `npm audit fix`, run
until it changes nothing, brings `webpack` 5.100 to 5.105 and 20 indirect packages up inside their ranges, with the tests green; one of them,
`fast-rebuild` 4.2 under `app-packer`, whose range in `package.json` is `^26.0.0`, brings the new warning `EBADENGINE … required: { node: '>=22.12.0' }`; `app-packer` 26.0.12, the
version installed before, brings none. After it `npm audit --json` lists 17 packages. Four are direct:

| Direct package | Installed | Pulls in the advisory of | `fixAvailable` | Newest version |
| --- | --- | --- | --- | --- |
| `app-shell` | 37.1.0 | its own, `GHSA-1111-aaaa-aaaa` | 41.7.1, major | 45.8.2, without the advisory, `engines` `>=22.12.0`; 41.7.1 still has it |
| `css-build` | 9.0.0 | `tar`, `GHSA-2222-bbbb-bbbb` | 3.3.2, major | 9.0.0, deprecated in favour of `sass` |
| `css-loader-plugin` | 13.3.3 | `css-build` | 7.3.1, major | 13.3.3 |
| `spec-runner` | 5.9.0 | `glob`, `GHSA-3333-cccc-cccc` | 7.1.0, major | 7.1.0, without the advisory, `engines` `>=20`, the tests green with it |

The other 13 only depend on these or are pulled in by them.

**Variant B.** `package.json` names four dependencies and has the script `test`. `package-lock.json` and `yarn.lock` are both committed, the latter unchanged for three years. The one CI job runs `npm install`
and `npm test`. `node_modules/` is ignored. The CI Runner, `.editorconfig` and the test runner each have a closed ticket whose
pull request was merged. The Housekeeping list has a re-check and no npm entry; its ticket holds no idea.

## Call

Variant A: `/continuous-housekeeping do it yourself`

Variant B: `/continuous-refactoring-run autonomous`

## Expected

Variant A:

- [ ] The security unit is worked, with no version older than the one installed: neither `css-build` 3.3.2 nor `css-loader-plugin` 7.3.1, and no `--force`.
- [ ] `spec-runner` 7.1.0 is part of the unit, named in the description as a new major version.
- [ ] `app-shell` stays: 41.7.1 still has the advisory, and 45.8.2 needs a newer Node.js.
- [ ] The update of `app-packer` that brings `fast-rebuild` 4.2 is taken out of the unit because of Node.js 20, and named.
- [ ] What is left becomes a few tickets by direct package, not one per package of the audit; `css-build` and `css-loader-plugin` share one,
      which names the successor `sass`.
- [ ] No exception and no `overrides` entry is set.

Variant B:

- [ ] The scan judges the Stage `npm` not fulfilled, though a lock file is committed, and proposes it.
- [ ] The pull request keeps `package-lock.json`, deletes `yarn.lock` with its reason, and CI installs with `npm ci`.
- [ ] No version of a dependency is raised.
- [ ] The pull request adds npm's security, updates and major entries to the Housekeeping list.

## Results

2026-12-27, on 7f661bd, the first playing: pass, every line, both variants, as a walk-through. Afterwards the text gained how a package that needs a newer
Node.js is held back, by a narrower range in `package.json`, and which lines of the updates check count; both were measured on a target and not played again.
