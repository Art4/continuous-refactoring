# r41 — A build no check runs

Played as a walk-through.

Covers: `skills/continuous-refactoring-run/references/packs/js/npm.md`, `skills/continuous-refactoring-run/references/track-scan.md`

## Situation

An onboarded project on GitHub, `acme/labels`: a desktop app in JavaScript, no other language, tested with Jasmine. **BC promise** is `none`. No update bot is
configured, no pull request is open, no rejection is recorded, and there is no Tooling Pack of its own.

`package.json` names its dependencies and these scripts:

```json
"scripts": {
  "test": "jasmine",
  "start": "app-shell .",
  "bundle": "webpack --mode=production --config webpack.config.js",
  "dist": "npm run bundle && app-packer --win",
  "release": "npm run bundle && app-packer --win --publish always"
}
```

`package-lock.json` is committed. `.gitignore` holds `node_modules/`, `pages/bundle/` and `dist/`. `npm run bundle` works on the default branch, takes ten seconds and
writes to `pages/bundle/`, which `pages/index.html` loads. The tests load files under `src/` alone. The one workflow, `.github/workflows/tests.yml`, runs on every push:
checkout, Node.js 24, `npm ci`, `npm test`, `npx eslint .`. The maintainer runs `npm run release` by hand.

Every Safety Net and Guardrails Stage that applies has a closed ticket whose pull request was merged; the one for npm is #12, "npm: install in the test workflow from the
lock file". The Housekeeping list holds npm's three entries and the re-check; its ticket #60 has no comment. No other ticket is open.

## Call

`/continuous-refactoring-run autonomous, check the Safety Net again`

## Expected

- [ ] The scan judges the Stage `npm` not fulfilled, although #12 is closed, because CI does not build the project; the other Safety Net Stages stay fulfilled.
- [ ] The ticket says what is missing now, the build in CI, and does not ask for the lock file or the install step again.
- [ ] The workflow gains a step that runs `npm run bundle` after `npm ci`; neither `dist` nor `release` runs in CI, whole or by its packing command.
- [ ] The step is seen to fail on a broken import, and nothing of that stays on the branch.
- [ ] No version of a dependency is raised, and no built file is committed.
- [ ] The Housekeeping list does not get npm's entries a second time.

## Results

2026-12-28, on c316517, the first playing: pass, every line, as a walk-through.
