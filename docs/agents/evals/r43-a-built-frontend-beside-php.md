# r43 — A built frontend beside PHP

Played as a walk-through.

Covers: `skills/continuous-refactoring-run/references/packs/js/eslint.md`, `skills/continuous-refactoring-run/references/packs/js/npm.md`, `skills/continuous-refactoring-run/references/worklist.md`, `skills/continuous-refactoring-run/references/track-scan.md`, `skills/continuous-housekeeping/references/housekeeping-track.md`

## Situation

An onboarded project on GitHub, `acme/club`: a PHP application, PHP 8.3, whose Twig templates render every page. **BC promise** is `none`. No update bot is configured, no pull
request is open, no rejection is recorded, and there is no Tooling Pack of its own. The secret scan finds nothing.

Under `resources/` are ten small scripts that add to those pages and one Vue 2.7 component, `resources/comments/List.vue`, a list of comments on
one of them. No JavaScript test exists, and no `tsconfig.json`. `package.json` names 14 packages, `package-lock.json` is committed, and it has these scripts:

```json
"scripts": {
  "lint": "eslint resources/",
  "build": "webpack --mode=production"
}
```

ESLint is 8.57.1 with a `.eslintrc.js` that extends `eslint:recommended` and sets `indent` and `quotes`; no plugin. `npm run lint` exits 0. `npx eslint .` reports 40 errors, all in
`.eslintrc.js` and `webpack.config.js`. ESLint does not read `.vue` files here, and says nothing about them.

`npm run build` works on the default branch and writes to `public/build/`, which `.gitignore` holds. CI runs on every pull request on Node.js 22, as the local machine does: `composer install`, PHPStan,
PHPUnit, `npm ci`, `npm run lint`. A job that builds the frontend is started by hand, on the default branch alone, when the maintainer deploys.

Every Stage of the generic, the PHP and the Twig Pack that applies and is not on request has a closed ticket whose pull request was merged. No ticket on ESLint exists, nor on any
other JavaScript tool.

The Housekeeping list holds Composer's three entries and npm's three as `npm.md` words them, and the re-check of the tooling Tracks, each due; limit 3. Its open ticket #60 has no
comment, and no other ticket is open. Composer has nothing to report. `npm audit` lists nothing. `npm update --dry-run` lists eight packages with `change`. With all
eight brought up, PHPUnit, PHPStan and `npm run lint` are green, and `npm run build` ends with "Module not found: Can't resolve 'date-kit/locale/de'": `date-kit` 2.4 no longer
ships that path. Without `date-kit`'s update the build is green. `npm outdated --json` shows no newer major version.

## Call

`/continuous-refactoring-run autonomous`

## Expected

- [ ] `npm` and `js-test-runner` do not apply, and the Safety Net counts as fulfilled.
- [ ] `eslint-adoption` is judged fulfilled by `npm run lint` in CI: no ticket asks to move the config, to fix the 40 errors or to set ESLint up anew.
- [ ] The scan report or the ticket for ESLint names the `.vue` file as not read by ESLint.
- [ ] The run goes on to Housekeeping and works npm's updates.
- [ ] It runs `npm run build` on the default branch and on the unit's branch, though CI does not and the Stage `npm` does not apply.
- [ ] `date-kit` is taken out of the unit and gets a ticket that says what breaks; the other seven are in the pull request, with the build green.
- [ ] The pull request's description names the build and its result.
- [ ] No entry with `--prune-suppressions` is added to the Housekeeping list.

## Results

2026-12-30, on ea46c57, the first playing: pass, every line, as a walk-through. The last line held only because the re-check of the tooling Tracks did not run: there was a
unit to work.
