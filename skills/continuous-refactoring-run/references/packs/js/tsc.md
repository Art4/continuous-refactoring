# TypeScript Type Check

The Tool for the Role Type Checking in the JavaScript Pack: `tsc` reads the types from JSDoc comments and checks them, and the code stays JavaScript.
Moving files to TypeScript is no part of it.

**When it applies.** Where the project checks types already, if only in a few files, or a human asks for it. A JavaScript project without a type check gets no
proposal: describing the types of a whole code base is many merge requests, and whether they pay off is the human's to say. A type check stands for neither ESLint nor
a test, and neither for it.

`tsc` has no baseline file. The comment `// @ts-nocheck` at the top of a file takes its place: the file is not reported, every other one is, a new one too. The files that
carry it are the list, and the list only shrinks.

### `tsc-all-files`

- **Purpose:** every file is checked or marked as not yet checked, so a new file cannot slip past.
- **Fulfilment check:** all of:
  - the config takes in the project's own JavaScript by pattern (`include`), entry points and page scripts too, with `checkJs`; tests, build output and configs of tools may
    stay out;
  - `tsc` exits 0 with that config, and once `ci-runner` is fulfilled, a CI job runs it, by itself or inside the `test` script.
- **MR scope**, one commit each:
  1. The files with findings get `// @ts-nocheck` as their first line, below a shebang: after the first statement, `'use strict'` say, it has no effect and says nothing.
  2. `include` in place of a list in `files`. A list cannot grow file by file: each file brings those it imports along. The options stay the target's own, `strict` above
     all; where the config is new, `strict` is on.
- The merge request names how many files are checked and how many are marked, and the findings per file, counted without the marks. No finding is fixed here.
- What `tsc` writes, declarations say, now comes for every file: it goes where it went before, into a folder Git ignores, or `noEmit` is set where nobody reads it.

### `tsc-unchecked-files`

- **Purpose:** clear the marks, so the types hold for all the code.
- **Fulfilment check:** `tsc-all-files` is fulfilled and no file of the project's own carries `// @ts-nocheck`.
- **Its ticket** is "Type Check: take in the unchecked files", a baseline ticket (`../../planning-a-baseline-ticket.md`).
- **A part** is one file, or a few small ones that belong together. First the files that import no marked file, among them the one with the fewest findings: the types of a file
  are what the files that import it build on.
- **MR scope** of a part: the mark goes, and JSDoc comments say what the types are: `@param`, `@returns`, `@typedef`, `@type`, a cast (`/** @type {HTMLInputElement} */ (element)`). A
  finding a new type brings up in a file checked before is fixed in the same part.
- **The code does not change, and the merge request shows it:** the file without its comments is the same before and after, printed by a tool both times (`terser` with
  neither `compress` nor `mangle` and `comments: false`, say). A coverage floor the comments move: `js-coverage.md`, *The Ratchet*.
- **A type says what is true.** A cast that drops `null` needs its reason in the plan: the element stands in the page that loads the script, say. No `any` where the type can be
  read from the code, and no `@ts-ignore` or `@ts-expect-error`.
- **A finding that is a defect** — a name that does not exist, a `null` the code really can meet — is not typed away: a bug is filed (`../../filing-a-ticket.md`), the file keeps its mark and
  a comment on the ticket names it as blocked by that bug; it is no part until the bug is done. When only such files are left, the ticket's **Blocked by** names their bugs.
- **Such a defect found once the merge request is open**, by its review say → the same, and the rework puts the file's mark back. With no file left, the merge request is closed instead,
  its comment naming the bug: a waiting draft would hold up the ticket's other files.
