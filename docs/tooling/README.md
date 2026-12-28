<!-- Generated from the Packs by scripts/tooling_docs.py — do not edit. Regenerate with: python3 scripts/tooling_docs.py -->

# Tooling: Roles, Tools and Packs

What a tool is for (Roles), which tools can play them, and the Packs the tools come in. The words are defined in the suite's glossary; the rules are in [tooling-model.md](../../skills/continuous-refactoring-run/references/tooling-model.md).

## Packs

| Pack | Applies when |
| --- | --- |
| [generic](packs/generic.md) | Always. |
| [php](packs/php.md) | The repository contains PHP code: a composer.json (or composer/composer.json), or at least one *.php file outside vendor/ that is more than a tool's configuration. A Deployer recipe (deploy.php) or another file that only configures a tool, with no composer.json beside it, makes no PHP project. |
| [js](packs/js.md) | The repository holds JavaScript of its own: a package.json, or at least one *.js, *.mjs or *.cjs file outside node_modules/ and vendor/. Minified files (*.min.js) and the folders a build writes to are not its own; TypeScript is not covered yet. |
| [twig-php](packs/twig-php.md) | The PHP Pack applies and composer.json (or, for an indirect requirement, composer.lock) requires twig/twig or a package that brings Twig along, such as symfony/twig-bundle. The file extension of the templates does not decide. |

## Roles

| Role | Purpose | Signal | Tools |
| --- | --- | --- | --- |
| Editor Settings (`editor-settings`) | The basic formatting conventions (indentation, charset, line endings) are written down once, for every editor. | – | .editorconfig (recommended, generic) |
| Continuous Integration (`continuous-integration`) | A pipeline that runs the quality jobs on every change. | – | CI Runner (recommended, generic) |
| Compatibility Policy (`compatibility-policy`) | The project's promise to code outside it is written down and recorded, so a run knows what it may change. | – | BC promise (on-request, generic) |
| Package Management (`package-management`) | Dependencies are declared and installed by a package manager. | – | Composer (recommended, php); npm (recommended, js) |
| Autoloading (`autoloading`) | The project's own code lives in classes an autoloader finds, a file of functions only as the exception, and none of it is loaded by hand-written includes. | – | PSR-4 Autoloading (recommended, php) |
| Code Style (`code-style`) | An automatic fixer keeps the code in one style, so later automated rewrites land styled. | – | PHP CS Fixer (recommended, php); Laravel Pint (recognized, php); Easy Coding Standard (recognized, php); PHP_CodeSniffer (recognized, php); Twig-CS-Fixer (recommended, twig-php) |
| Testing (`testing`) | A test suite that runs locally and catches regressions. | – | PHPUnit (recommended, php); JavaScript Test Runner (recommended, js) |
| Test Coverage (`test-coverage`) | The share of the code the tests reach is measured and may not fall. | Untested / hard-to-test | Code Coverage (recommended, php); JavaScript Code Coverage (recommended, js) |
| Mutation Testing (`mutation-testing`) | Small faults are planted in the code one at a time, and the tests must notice each: they are judged by what they catch, not by what they reach. | – | Infection (recommended, php); Pest Mutation Testing (recognized, php) |
| Mutation Score (`mutation-score`) | A minimum share of planted faults the tests must catch is enforced on every change and only rises. | Untested / hard-to-test | Infection Minimum (on-request, php) |
| Static Analysis (`static-analysis`) | A tool reads the code without running it and reports defects, at a level of strictness the project raises step by step. | – | PHPStan (recommended, php); Psalm (recognized, php); ESLint (recommended, js); TwigStan (recommended, twig-php) |
| Type Checking (`type-checking`) | The types of code written in a language without them are declared and checked without running it, one file after another. | – | TypeScript Type Check (recommended, js) |
| Taint Analysis (`taint-analysis`) | A tool follows data from untrusted input to dangerous operations. | Security | Psalm Taint Analysis (on-request, php) |
| API Compatibility (`api-compatibility`) | A check compares the code with the last release and fails on a break of what the project's BC promise covers. | – | Roave Backward Compatibility Check (recommended, php) |
| Automated Refactoring (`automated-refactoring`) | Rule sets rewrite code mechanically, one reviewable set at a time. | – | Rector (recommended, php) |
| Code Smell Detection (`code-smell-detection`) | A tool measures complexity and flags code that is hard to read. | Understandability | PHPMD (recommended, php) |
| Secret Scanning (`secret-scanning`) | Committed secrets and credentials are found before they ship. | – | Secret Detection (on-request, generic) |
| Static Security Analysis (`static-security-analysis`) | A rule-based scanner looks for common vulnerability patterns in the source. | Security | Semgrep (OWASP Top 10) (on-request, php) |
