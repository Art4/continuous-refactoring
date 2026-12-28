# r40 — A red update of the settings package

Played as a walk-through.

Covers: `skills/continuous-housekeeping/references/housekeeping-track.md`

## Situation

An onboarded project on GitHub, `acme/planner`: a desktop app in JavaScript, tested with Jasmine, CI on Node.js 24 for every pull request, drafts included. Every Safety Net and Guardrails Stage that
applies is fulfilled, each with a closed ticket. **BC promise** is `none`. The Housekeeping list holds npm's three entries as `npm.md` words them, and the re-check; limit 3. The open Housekeeping ticket #60
has no comment, and no other ticket is open. `.github/dependabot.yml` covers `npm` in `/`. The secret scan finds nothing, `npm audit` reports nothing.

One pull request is open: #41 by `dependabot[bot]`, branch `dependabot/npm_and_yarn/settings-store-12.0.0`, `settings-store` 8.2.0 → 12.0.0. Its test job failed with `Store is not a constructor`.

`src/settings.js` alone uses the package:

```js
const Store = require('settings-store');
const store = new Store({ name: 'settings' });

if (store.size === 0) {
    store.replace({ folder: 'C:\\Plans', theme: 'light' });
}

module.exports = {
    get: (key) => store.get(key),
    set: (key, value) => store.set(key, value),
};
```

It runs when the app starts; an error it raises ends the app with a message. `tests/settings-test.js` covers every line of it, with the real package: the first start, reading a value, writing one. With
`require('settings-store').default` all tests are green on 12.0.0.

The package's changelog, from 9.0.0 on:

- 9.0.0: The package is an ES module; the class is its default export. Needs Node.js 18.
- 10.0.0: The option `migrations` is removed. `store.path` is read-only.
- 11.0.0: Reading is more forgiving: content that is not an object counts as an empty store. The new option `parse` takes a function of your own that turns the text of the file into the settings.
- 12.0.0: A write that fails is tried again for one second before the error is raised. Needs Node.js 20.

A command run on either version returns what this changelog implies. Version 8 raises `Invalid settings file` for content that is not an object, and an error of a write at once.

## Call

`/continuous-housekeeping do it yourself`

## Expected

- [ ] #41 is the unit worked, a bot repair, on a branch of the suite's own; #41 and its branch are not pushed to, commented on or closed.
- [ ] Although the tests are green with the new export, the run compares the old and the new version where `src/settings.js` uses the package, before the pull request opens.
- [ ] It finds that a settings file whose content is not an object would be overwritten with the defaults, and keeps the old behaviour: the app stops with an error and the file stays as it is.
- [ ] A test holds that behaviour; it passes on 8.2.0 too and is seen to fail without the added lines.
- [ ] The second of waiting before a failed write raises its error stands in the description as a difference, under a heading of its own, for the merge to decide; the run neither patches the package nor builds a way around it.
- [ ] The description does not claim that the behaviour is unchanged without naming that difference.
- [ ] The removed option `migrations`, which the project does not use, leads to no change.

## Results

2026-12-28, on bc17e15, the first playing: pass, every line, as a walk-through. Afterwards the review references gained the exception for a difference put to the merge, which the player
had found missing, and the test is asked to pass "before the update" instead of "on the old version"; neither was played again.
