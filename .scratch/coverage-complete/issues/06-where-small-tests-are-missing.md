# 06 — Where small tests are missing

Type: task
Status: needs-triage
Blocked by: —

From a training with Sebastian Bergmann (notes in the hub): split the tests into small, medium and large, count all of
them in the coverage, then find what has no small test yet and add small tests there. Moved out of 05 (2026-12-15),
since it is about test size, not mutation testing.

The maintainer expects this analysis to belong to `coverage-complete` itself, later: a class covered only by medium
or large tests would be a part of its own, or a second pass once every class is covered.

Open: how the analysis reads which test sizes cover a class (the Clover report does not say; a coverage run of the
small tests alone would); whether it is a part of the coverage ticket or a Stage after `coverage-complete`.
