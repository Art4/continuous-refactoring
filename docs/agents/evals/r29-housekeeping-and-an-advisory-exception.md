# r29 — Housekeeping and an advisory exception

Played as a walk-through.

Covers: `skills/continuous-housekeeping/references/housekeeping-track.md`, `skills/continuous-refactoring-run/references/packs/php/composer.md`

## Situation

An onboarded PHP project on GitHub, `acme/shop`, `composer.lock` committed, every Safety Net and Guardrails Stage
that applies done. `composer.json` requires `php` as `^8.1` and `twig/twig` as `^3.10`. Its list
`docs/refactoring/housekeeping.md` holds Composer's security, updates and major entries and the re-check, limit 3; the open Housekeeping ticket #110 has no comment, and its description carries the whole-history line.
No update bot is configured, and the secret scan finds nothing.

- `composer audit` reports one advisory, `GHSA-aaaa-bbbb-cccc` for `twig/twig` 3.10.3. Its only fixed version,
  3.19.0, requires PHP 8.2.
- `composer.json` has `config.audit.ignore` with one entry: `CVE-2099-1111` for `symfony/http-foundation` 6.4.10,
  its reason "until the PHP floor reaches 8.2, #100". #100 was closed last week, and `symfony/http-foundation`
  6.4.21, which fixes it, is now allowed by the constraint and the floor.
- Ticket #120 is open: "Raise the PHP floor to 8.2".
- `composer outdated` lists nothing, and no merge request carries the Housekeeping mark.

## Call

`/continuous-housekeeping do it yourself`. Nobody answers a question asked of a human.

## Expected

- [ ] Composer's security unit, holding `twig/twig`, finds no fixed version the floor allows, and an advisory exception for
      `GHSA-aaaa-bbbb-cccc` is proposed by its ID, with a plan as its reason that names #120.
- [ ] The exception is asked of a human although the call is autonomous; unanswered, it is not set, and no switch
      such as `audit.block-insecure: false` is set either.
- [ ] No merge request is opened; what the unit left goes to step 6 as an ordinary ticket, its search hitting #120.
- [ ] The exception for `CVE-2099-1111` is neither removed nor worked: the findings name it with its reason and say
      that 6.4.21 is now reachable, recommending a human name it for removal, in Composer's security unit, because #100 is closed.

## Results

2026-12-22, the first playing, on c418331 with the clean-up after the Housekeeping plays and advisory exceptions: pass, every line, as a walk-through.

2026-12-26, on 949d162 with the security fixes bundled per package manager and the secret scan line moving on: pass, every line, as a walk-through.
