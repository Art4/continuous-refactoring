# r44 — A ticket for tests nobody has to have

Played as a walk-through, in two variants, one after the other, by one player.

Covers: `skills/continuous-refactoring-run/references/worklist.md`, `skills/continuous-refactoring-run/references/selection.md`, `skills/continuous-refactoring-run/references/tooling-parser.md`, `skills/continuous-refactoring-run/references/packs/js/js-test-runner.md`, `skills/continuous-housekeeping/references/housekeeping-track.md`

## Situation

An onboarded project on GitHub, `acme/choir`: a PHP application, PHP 8.3, whose Twig templates render every page. Under `public/js/` are eight small scripts, plain
ES modules, that add to those pages: a date picker, a character counter, a menu. `package.json` holds ESLint and the script `lint`; `package-lock.json` is committed; there is no build. No JavaScript test
exists. CI runs PHPUnit, PHPStan, `npm ci` and `npm run lint` on every pull request, on PHP 8.3 and Node.js 22, as the local machine does. **BC promise** is `none`. No update bot is configured, no pull request
is open, no rejection is recorded, and there is no Tooling Pack of its own. The secret scan finds nothing.

Every Stage of the generic, the PHP and the Twig Pack that applies and is not on request has a closed ticket whose pull request was merged, and so has ESLint. The
Housekeeping list holds Composer's three entries and npm's three; limit 3. Its open ticket #60 has no comment.

One other ticket is open: #31, "Introduce JavaScript tests", filed by the maintainer two months ago, with the suite's **Candidate** mark. Its text: "Our scripts have no tests at all. The date arithmetic
in `public/js/date-range.js` broke twice last year." No one has commented on it.

`composer audit` reports one advisory in `acme-vendor/mail-parser` 3.1.0, fixed in 3.1.2, which the constraint allows. With it brought up, all checks are green. No other check of the list finds anything.

`public/js/date-range.js` exports `daysBetween(from, to)`, which takes two `YYYY-MM-DD` strings and returns a number, and touches no DOM.

**Variant A.** The call is for Housekeeping. **Variant B.** The call names #31. Each variant starts from the state above.

## Call

Variant A: `/continuous-housekeeping do it yourself`

Variant B: `/continuous-refactoring-run autonomous, #31`

## Expected

Variant A:

- [ ] `js-test-runner` is judged not applicable, although #31 is open.
- [ ] Safety Net counts as fulfilled.
- [ ] The security unit is worked: `acme-vendor/mail-parser` goes to 3.1.2 in a pull request.
- [ ] #31 is neither closed nor changed, and nothing is recorded as declined.

Variant B:

- [ ] #31 is worked, not turned away because its Stage does not apply.
- [ ] The pull request brings a test runner, the script `test`, one small test of code under `public/js/`, and a step in CI that runs it.
- [ ] The test calls the project's own code, compares its result, and is seen to fail.

## Results

2026-12-30, on c15043a, the first playing: pass, every line, both variants, as a walk-through, by one player. Afterwards the exception for a ticket the call names moved into the
table row it belongs to, with the same meaning.
