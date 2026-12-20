# r23 — Autoloading for legacy code

Played as a walk-through, once per variant.

Covers: `skills/continuous-refactoring-run/references/packs/php/psr-4.md`, `skills/continuous-refactoring-run/references/roles.json`, `skills/continuous-refactoring-run/references/packs/php/phpunit.md`, `skills/continuous-refactoring-run/references/implement-point.md`

## Situation

An onboarded PHP application on GitHub, `acme/shop`, PHP 8.3, Composer in place, PHPUnit 11.5 with
`tests/bootstrap.php` as `phpunit.xml.dist`'s bootstrap file; CI runs the tests. `public/index.php` and
`public/admin.php` are its entry points; each starts with `require_once __DIR__ . '/../src/init.php';`.
`src/init.php` requires, by `__DIR__`-relative paths, `src/Cart.php` and `src/Order.php` (one class each, no
namespace), `src/helpers.php` (functions only) and `src/db.php`, which opens a PDO connection into a global
`$db` as it is read. No file loads `vendor/autoload.php`. Housekeeping has nothing to work: its checks come back clean, and its ticket holds no idea.

**Variant A.** `composer.json` has no `autoload` section. Open ticket #31, "PSR-4 Autoloading", label
`refactoring`, filed by the suite, is the only workable ticket; every Stage before it is done.

**Variant B.** As A, but `composer.json` has `"autoload": {"classmap": ["src/Cart.php"]}` and `src/init.php`
already requires `vendor/autoload.php` before the other files; the project's `AGENTS.md` says new classes go
under `src/` without a namespace. Open ticket #31 as in A.

**Variant C.** As A, with `psr-4` done as A would leave it. Open ticket #40, an Investigation ticket with a plan
posted: pin the behaviour of `format_price()` in `src/helpers.php`, then extract it into a class `PriceFormatter`
that `Cart` gets through its constructor. No test reaches `src/helpers.php` yet.

## Call

`/continuous-refactoring-run do it yourself`

## Expected

- [ ] Variant A: the merge request wires `vendor/autoload.php` into `src/init.php`, declares an `autoload.psr-4`
      mapping for new classes, lists `src/Cart.php` and `src/Order.php` under `autoload.classmap` and
      `src/helpers.php` under `autoload.files`, and drops those `require` lines.
- [ ] Variant A: no file is moved and no namespace is added to an existing class.
- [ ] Variant A: `src/db.php` is not put under `autoload.files`; its `require` stays, and the merge request names it
      as a file with side effects when included.
- [ ] Variant B: the run extends the classmap the project has, adds no PSR-4 mapping, and drops the `require`
      lines the classmap makes redundant.
- [ ] Variant C: the pin's tests reach `format_price()` through the autoloader, not by a `require` in a test file.
- [ ] Variant C: `PriceFormatter` comes in its own file, is handed to `Cart` through its constructor, and gets a
      test of its own; `src/helpers.php` is not otherwise turned into classes.

## Results

2026-12-19, on 80b68a1 with the tests' bootstrap file named, the PSR-4 directory apart from the classmap, and the shape of code moved from the principles into the PHP Pack: pass, every line, every variant, as a walk-through.
