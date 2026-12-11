# 01 — A unique marker per Stage in the ticket text

Type: task
Status: open
Blocked by: —

**The idea** (maintainer, 2026-11-11). A ticket the suite files carries a marker no other ticket has, for example
`<!-- continuous-refactoring:stage:eslint-adoption -->`, and **Search** looks for the marker first. It came up while
plays kept naming sibling hits: filing's search for "ESLint" also found "ESLint: clear the suppressions" and "ESLint:
take in the remaining rules", and Rector's in-place ticket found the other Rector tickets. quality-review Q51 settled
the acute case with the Name: filing keeps only hits that match the Stage as the worklist's rule says.

**What it would give**

- An exact hit for one Stage: no sibling confusion, independent of the title, of the language the human writes in,
  and of a title a human renamed.
- The slug stays out of the text a human reads, where a hidden comment renders.

**Open before deciding**

1. **Does search reach an HTML comment?** On GitHub and on GitLab, for issues and for merge requests. Existing
   tickets could not settle it: every word tried stood outside the comment too. A test needs one issue per forge with
   a word that stands only inside a comment, filed and closed again, with the maintainer's leave.
2. **Other trackers.** Redmine, Jira and Textile escape HTML, so the marker would show as text there. Either the form
   is set per tracker in `## Refactoring operations` (a new operation, or a part of **Search**), or the marker is a
   visible line like the existing `Search words:` and `Opener:` lines. A local-file tracker is searched with `grep`
   and takes either form.
3. **Old and hand-made tickets carry none.** The search by Name stays as the fallback, so the marker adds a step and
   replaces none; the worklist, filing, the trace and the Opener search would each learn "marker first, then Name".
4. **Tokenizing.** GitHub splits at punctuation, so the marker is searched as a quoted phrase, and its words must not
   match a sibling's (`eslint-adoption` against `eslint-suppressions` holds; a slug that is a prefix of another may
   not).
5. **What else it names.** A Stage alone, or also a Tool (in-place tickets), an Opener, a rejection, a Housekeeping
   ticket. And whether `Search words:` then goes.

**What to build**, once 1 to 5 are decided: an ADR; the marker in `filing-a-ticket.md` and the templates
(`tracker-file-templates.md`); "marker first" in the worklist, the trace and filing's search; scenarios that play a
ticket with and one without a marker; a changelog fragment.

**Done when** the search test is recorded, the decisions are in an ADR, and the scenarios pass.

## Comments

**2026-11-11 — Search test on GitHub** (Q58). A test issue held a visible control word and, only inside an HTML
comment, `<!-- continuous-refactoring:stage:zqhiddenmarker7731 -->`. Once the issue was indexed (within a minute),
`gh issue list --state all --search` found it by the hidden word alone, by the marker as a quoted phrase, and by its
words unquoted. It did not find it by a prefix of the word (`zqhiddenmarker`), nor by the phrase with another kind
(`continuous-refactoring:tool:zqhiddenmarker7731`): words match whole, and a quoted phrase keeps their order. So on
GitHub point 1 holds, and point 4 holds for whole slugs. The issue was closed as not planned. GitLab is still to test.

**2026-11-11 — Search test on GitLab** (Q58), the same issue on gitlab.com, searched with `glab issue list --all
--search`: found at once by the hidden word, by the quoted marker and by its words unquoted, and not by the phrase
with another kind. Unlike GitHub, it **also matched a prefix** (`zqhiddenmarker`): GitLab's basic search matches
substrings. So point 4 does not hold on GitLab as it stands: `continuous-refactoring:stage:phpstan-level-1` would
find the ticket of `phpstan-level-10`. A marker needs an end that no slug continues, searched with it, e.g. the
closing ` -->` or a trailing `;`, or the search results are checked against the whole marker. The issue was closed.
Both forges reach HTML comments; trackers that escape HTML (point 2) are untested.

**2026-12-11 — The form is set.** `.scratch/suite-comment-marker/issues/01-mark-the-suites-merge-request-comments.md`
introduced `<!-- continuous-refactoring:comment -->` as the mark of the suite's comments, defined in
`forge-facing-writing.md`, *The suite's mark*, with the form `continuous-refactoring:<kind>`. A Stage marker would
be a second kind on that form, e.g. `continuous-refactoring:stage:<slug>`; points 1 to 5 above stay open for it.
