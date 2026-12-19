# PSR-4 Autoloading

The Tool for the Role Autoloading in the PHP Pack. Not a runnable tool: a `composer.json` autoload declaration plus a namespace convention, the same shape as `.editorconfig`.

**Why this order.** It needs `composer`, fulfilled: a PSR-4 mapping is a field inside `composer.json`, and a target that rejected Composer outright can never fulfil this Stage either.

### `psr-4`

- **Purpose:** the Role's, with PSR-4 for the classes still to come. How the target loads its classes — PSR-4,
  a classmap, a scheme of its own, a framework's loader — is its choice; one that serves the Role's Purpose
  fills it, and where the target has none, PSR-4 is recommended, as new classes under it are easier to test.
  A target with a mechanism that leaves some of its own code to `require` keeps that mechanism: the Stage
  extends it, and adds no PSR-4 beside it. The Stage moves no file and renames no namespace: classes already
  there are reached where they are.
- **Fulfilment check:** three criteria, all required.
  1. **Autoloader wired in.** The target's **Composition root** (`../../glossary.md`), or every **Entry point**
     individually when the target has none, contains a `require` / `include` resolving to `vendor/autoload.php`.
     A target with no detectable entry points (a pure library) is vacuously fulfilled on this criterion.
  2. **A place for new classes.** `composer.json` maps a namespace to a real directory under `autoload.psr-4`,
     or the target's own mechanism names where a new class goes.
  3. **No hand-written includes.** No file of the target's own code, outside the Entry points, is reached by a
     `require` / `include` of the target's own files, except a file with side effects when included (below).

  Finding the Composition root and the Entry points: walk every `.php` file outside `vendor/`, `.git/`, any `tests` directory and the PSR-4-mapped namespace directories (already-autoloaded source is never an unwired entry-point candidate). Tooling-config files with a `.php` extension that are never request-time entry points are excluded too (`rector.php`, `.php-cs-fixer.php`, `.php-cs-fixer.dist.php`). For each remaining candidate, collect every file it reaches via `require` / `include` of the `__DIR__ . "/…"` shape (`__DIR__`-relative, with or without `_once`, with or without `../` segments). A candidate that no other candidate reaches is an **Entry point**. Among the Entry points, the one required by more than half of them is the **Composition root**. The Composition root and every Entry point that does not require it must each contain a `require` / `include` resolving to `vendor/autoload.php`.
- **MR scope:** wire `vendor/autoload.php` into the Composition root (or every Entry point that does not converge
  on one); declare the `autoload.psr-4` mapping for new classes — its namespace from `composer.json`'s `name`, its
  directory one that holds no classmap file, kept with a `.gitkeep` until the first class — unless the
  target's mechanism already names that place; list every class file that is still
  `require`d under `autoload.classmap`, or in the target's own mechanism, and every file of functions under
  `autoload.files`; drop the `require` lines those make redundant, in the tests' bootstrap file too; run `composer dump-autoload` and the tests.
- **A file with side effects when included** — code that runs as it is read, a connection opened, a global set —
  breaks PSR-1 (2.3: a file declares symbols or causes side effects, not both). It does not go under
  `autoload.files`, where it would run wherever the autoloader loads. It stays, with its `require`, until a ticket
  that touches it anyway turns it into classes (*The shape of code*, below); the merge request
  names it.

## The shape of code

For a slice that writes a new class, or turns code it touches anyway into classes. Procedural code is a step on
the way to classes; a file of functions may stay as the exception, never turned into classes for its own sake.
A new or reshaped class follows the target's scheme for naming and loading; with none, one class per file under
the PSR-4 mapping, namespace and path matching. It gets what it needs through its constructor rather than
building it, and holds no global state. A file declares symbols or causes side effects, not both (PSR-1, 2.3).

*Source:* PHP-FIG, PSR-1 (https://www.php-fig.org/psr/psr-1/) and PSR-4 (https://www.php-fig.org/psr/psr-4/);
PHP The Right Way, *Namespaces* and *Dependency Injection* (https://phptherightway.com/).

## Judging flagged entry points

The check "does this candidate contain a `require` / `include` resolving to `vendor/autoload.php`" is blunt when done mechanically. It cannot tell a genuinely unwired application entry point from a script that never needed the autoloader, such as a generated CI or build helper under `scripts/`, `bin/` or `tools/` that never references the target's own namespace. This was caught once: the committed `scripts/check-coverage-floor.php`, a generic Clover XML reader with no application dependency, briefly made `psr-4` look unfulfilled on a target where the real class loading had not changed at all.

Sorting that out is a judgement call for whoever judges the Stage, in a scan or at a ticket's pick-up, never a mechanical verdict:

- **An agent is doing the reading** (the ordinary case): before treating flagged files as real, unaddressed work, look at each. One that is clearly not an application entry point (it never references the target's own PSR-4 root namespace, and its purpose is a dev, CI or build utility) is exempt. A file that is ambiguous, or does reference the app's own classes, is real unwired work.
- **No agent reading it** (a purely mechanical walk): no exemption applies. The raw result stands, a possible over-report until an agent reviews it.

## Downstream effects once fulfilled

- **`phpunit.md`'s `tests/Unit/` namespace** is read from this Stage's declared root namespace (`<app-root-namespace>\Tests\Unit\`) instead of being derived again from `composer.json`'s `name` field: one source instead of two that could drift apart. Without this Stage fulfilled, the `name`-derived prefix applies.
- **`phpstan.md`'s `paths` resolution** needs no change: it reads `autoload` / `autoload-dev` directly and falls back to `src` only when nothing is declared, and that fallback stops triggering once this Stage adds a real `autoload` section.
