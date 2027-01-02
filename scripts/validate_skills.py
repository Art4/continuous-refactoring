#!/usr/bin/env python3
"""Static suite validation for the continuous-refactoring skill suite.

Checks every ``skills/*/SKILL.md`` — plus every ``skills/*/references/*.md``,
which ships alongside it — deterministically and without an LLM:

Tier 1 — structural:
- frontmatter: valid YAML, ``name`` matches the directory (kebab-case, <= 64
  chars), ``description`` present and <= 1024 chars, only known fields
- required section: ``## Fallback`` on every skill whose reference-ledger row
  is shipped (ADR-0003)
- global ``/X`` references: the set found in each skill body must equal the set
  recorded for that skill in ``docs/agents/skill-references.md``
- local file references (``docs/...``, ``CONTEXT.md``, ``*.md``) resolve to real
  files; target-repo artifacts (``CODING_STANDARDS.md``, ``CONTRIBUTING.md``)
  and the target-repo paths the texts name (``.scratch/refactor/**``, ``docs/refactoring/**``) are exempt
- ADR references — the bare ``ADR-NNNN`` shorthand, or a backtick-quoted
  ``docs/adr/NNNN-slug.md`` path — are forbidden in skill prose and in
  ``references/*.md`` — the suite's own ADRs are internal maintainer docs that
  never ship with a skill; a skill states the rule inline instead of citing
  the decision that produced it (the bare ``docs/adr/`` directory mention, an
  instruction to write a new ADR, is unaffected)
- ``.scratch/`` file references and ``ticket N`` / ``PR #N`` citations are
  forbidden the same way — this suite's own internal issue tracker and forge
  history, never shipped with a skill; state the fact inline instead
- glossary vocabulary: every term of the glossary (``skills/continuous-refactoring-run/references/glossary.md``) is in use; avoid-synonyms are
  flagged unless explicitly allowlisted (the allowlist documents legitimate
  prose uses, e.g. defining the seam or quoting a user's words)

Tier 2 — semantic:
- ADR-0004 rule propagation: every rule keyword from ADR-0004 appears
  somewhere in the suite's skill texts
- Glossary reverse check: domain vocabulary used in 2+ skills but absent from
  the glossary is flagged
- ADR staleness: ADRs containing ``retired``/``supersedes``/``amends`` are
  parsed into a dependency graph; skills referencing a superseded ADR without
  noting the successor are flagged
- ADR banners: every relation an ADR's banner states (supersedes, amends, …) is
  named in the other ADR's banner too, and ``docs/adr/README.md`` — the index
  generated from the banners — is current (``adr_index.py``)

Tier 2 — writing-for-agents advisories (warnings, never fail the build):
- Size: a SKILL.md past a word-count guideline — a prompt to disclose more
  into references/, not a hard limit
- Orphaned references: a references/ file no SKILL.md or other reference
  file ever names by path
- Duplication: the same long sentence appearing verbatim in two files —
  single source of truth restated instead of pointed at
- Completion clarity: a Completion criterion section using a vague,
  subjective phrase instead of a checkable condition

Usage:
    pip install pyyaml jsonschema   # the only non-stdlib dependencies; jsonschema checks the Packs' schemas
    python3 scripts/validate_skills.py [REPO_ROOT]

Exit codes: 0 clean, 1 any issue found.

Run the tests with: python3 -m unittest discover -s scripts -p 'test_*.py'
"""

import argparse
import pathlib
import re
import sys
from dataclasses import dataclass

import yaml

import adr_index
import tooling_docs

ALLOWED_FRONTMATTER = {"name", "description", "disable-model-invocation", "allowed-tools"}
MAX_NAME = 64
MAX_DESC = 1024
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")

LEDGER_PATH = "docs/agents/skill-references.md"
# The suite's glossary ships with the skills; CONTEXT.md only points to it.
GLOSSARY_PATH = "skills/continuous-refactoring-run/references/glossary.md"

EXEMPT_LOCAL_REFS = {
    "CODING_STANDARDS.md": "target-repo artifact (optional)",
    "CONTRIBUTING.md": "target-repo artifact (optional)",
}

# Paths in a target repository the skill texts name: the Local Markdown tracker's
# tickets folder and the recommended place of the Housekeeping list. The suite
# repo itself never contains these files.
EXEMPT_LOCAL_PREFIXES = {
    ".scratch/refactor/": "target-repo local tickets folder",
    "docs/refactoring/": "target-repo shared Housekeeping list",
}

# Glossary avoid-terms whose use in prose is legitimate. Keyed by (skill, term)
# so a new occurrence anywhere else is still flagged.
VOCAB_ALLOW = {
    ("continuous-refactoring-run", "boundary"): "defines the 'seam' term — 'public boundary' is the definition, not a synonym replacement",
    ("continuous-refactoring-run", "pain point"): "quotes a user-named direction; 'hot spot' is defined via change history, so it is not a synonym here",
    ("continuous-refactoring-run", "baseline"): "PHPStan's own `phpstan-baseline.neon` file — a real tool artifact name, not a synonym for 'tooling tree'",
    ("continuous-housekeeping", "baseline"): "PHPStan's own `phpstan-baseline.neon` file — a real tool artifact name, not a synonym for 'tooling tree'",
    ("continuous-refactoring-run", "floor"): "the target's declared minimum PHP version ('PHP floor') and the `test-coverage-floor` node — real technical terms, not synonyms for 'tooling tree'",
    ("continuous-housekeeping", "floor"): "the target's declared minimum PHP version ('PHP floor') — a real technical term, not a synonym for 'tooling tree'",
    ("continuous-refactoring-run", "bookkeeping"): "the onboarding interview names the old **Bookkeeping** bullet it removes from an existing section",
    ("continuous-refactoring-run", "session"): "a conversation the human opens for themselves — not a second name for a run",
    ("continuous-refactoring", "session"): "the conversation the Driver works in and waits in — not a second name for a run",
    ("continuous-refactoring-run", "bootstrap"): "PHPUnit's own `bootstrap` attribute in `phpunit.xml.dist` — a real configuration name, not a synonym for 'tooling tree'",
}

# glossary_reverse_issues() false positives: bold words both skills use as a
# list label, not as a domain term.
GLOSSARY_REVERSE_ALLOW = {"none"}

# duplication_issues() false positives: a shared sentence between two paths
# that's a deliberate, reviewed exception rather than accidental drift.
# Keyed by frozenset({path_a, path_b}) — order-independent.
DUPLICATION_ALLOW = {
}


@dataclass(frozen=True)
class Issue:
    skill: str
    message: str

    def __str__(self):
        return f"error: {self.skill}: {self.message}"


# --------------------------------------------------------------------------
# Frontmatter
# --------------------------------------------------------------------------

def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not m:
        return None
    try:
        return yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        return None


def frontmatter_issues(text, dirname):
    issues = []
    fm = parse_frontmatter(text)
    if fm is None:
        return [Issue(dirname, "no valid YAML frontmatter block at the top of SKILL.md")]
    if not isinstance(fm, dict):
        return [Issue(dirname, "frontmatter is not a YAML mapping")]

    name = fm.get("name")
    if not name:
        issues.append(Issue(dirname, "frontmatter field 'name' is required"))
    elif not isinstance(name, str):
        issues.append(Issue(dirname, "frontmatter field 'name' must be a string"))
    else:
        if len(name) > MAX_NAME:
            issues.append(Issue(dirname, f"frontmatter 'name' is {len(name)} chars, max {MAX_NAME}"))
        if not NAME_RE.fullmatch(name):
            issues.append(Issue(dirname, f"frontmatter 'name' '{name}' is not kebab-case (lowercase letters, numbers, hyphens only)"))
        if name != dirname:
            issues.append(Issue(dirname, f"frontmatter 'name' '{name}' does not match the directory name '{dirname}'"))

    desc = fm.get("description")
    if not desc:
        issues.append(Issue(dirname, "frontmatter field 'description' is required and must be non-empty"))
    elif len(desc) > MAX_DESC:
        issues.append(Issue(dirname, f"frontmatter 'description' is {len(desc)} chars, max {MAX_DESC}"))

    unknown = sorted(set(fm) - ALLOWED_FRONTMATTER)
    for field in unknown:
        issues.append(Issue(dirname, f"frontmatter field '{field}' is not recognized (allowed: {', '.join(sorted(ALLOWED_FRONTMATTER))})"))
    return issues


# --------------------------------------------------------------------------
# Required sections
# --------------------------------------------------------------------------

def section_issues(text, skill, requires_fallback):
    issues = []
    headings = set(re.findall(r"^## (.+)$", text, re.M))
    if requires_fallback and "Fallback" not in headings:
        issues.append(Issue(skill, "missing '## Fallback' section — required by ADR-0003 for a shipped global reference"))
    return issues


# --------------------------------------------------------------------------
# Global /X references vs the reference ledger
# --------------------------------------------------------------------------

def parse_ledger(text):
    """Return {skill_name: [(global_ref_without_slash, shipped: bool)]}."""
    rows = {}
    for line in text.splitlines():
        s = line.strip()
        if not (s.startswith("|") and s.endswith("|")):
            continue
        cols = [c.strip() for c in s.strip("|").split("|")]
        if len(cols) < 5:
            continue
        skill = cols[0].strip("`").strip()
        m = re.search(r"`([^`]+)`", cols[1])
        if not skill or not m:
            continue
        ref = m.group(1)
        if not ref.startswith("/"):
            continue
        status = cols[4].lower()
        shipped = "\u2713" in status or "shipped" in status
        rows.setdefault(skill, []).append((ref[1:], shipped))
    return rows


def global_ref_issues(text, skill, suite_names, ledger):
    issues = []
    found = set(re.findall(r"(?<![a-zA-Z0-9])(?:`?)/([a-z][a-z0-9-]+)`?", text))
    external_refs = found - set(suite_names)
    ledger_refs = {ref for ref, _ in ledger.get(skill, [])}

    for ref in sorted(external_refs - ledger_refs):
        issues.append(Issue(skill, f"global '/{ref}' reference is not recorded in the reference ledger ({LEDGER_PATH})"))
    for ref in sorted(ledger_refs - external_refs):
        issues.append(Issue(skill, f"reference ledger records '/{ref}' but the skill no longer references it"))
    return issues


# --------------------------------------------------------------------------
# Local file references and ADR references
# --------------------------------------------------------------------------

_PATH_LIKE = re.compile(r"(?:^docs/|^CONTEXT(?:-MAP)?\.md$|\.md$|^skills/|^\.\./|^references/)")
# A fenced code block's ``` pair is itself two backticks short of the naive
# `x` scanner's expectations — without stripping fences first, the scanner
# desyncs on the first fence in the file and misreads every inline `ref`
# after it for the rest of the text. Strip fences before scanning.
_FENCE_RE = re.compile(r"```.*?```", re.S)


def local_ref_issues(text, repo_root, skill="", citing_dir=None):
    """``citing_dir``: the directory the citing file itself lives in (its
    ``SKILL.md``'s own directory, or a ``references/`` file's parent) —
    every ``skills/**`` cross-reference is written relative to it (ADR-0061),
    since ``skills/<name>/references/...`` only ever resolves against the
    suite repo's own root, which doesn't exist once a skill ships into a
    target repo. A ``skills/`` -prefixed citation is therefore always the old,
    now-forbidden form, regardless of whether it happens to still resolve
    from here."""
    issues = []
    repo_root = pathlib.Path(repo_root)
    text = _FENCE_RE.sub("", text)
    for m in re.finditer(r"`([^`]+)`", text):
        ref = m.group(1)
        if not _PATH_LIKE.match(ref) or re.search(r"\s", ref):
            continue
        if ref in EXEMPT_LOCAL_REFS:
            continue
        if any(ref.startswith(p) for p in EXEMPT_LOCAL_PREFIXES):
            continue
        if ref.startswith("skills/"):
            issues.append(Issue(
                skill or ref,
                f"local reference '{ref}' uses the old repo-root-relative form — "
                "cite it relative to this file instead (ADR-0061)",
            ))
            continue
        if citing_dir is not None and (ref.startswith("../") or ref.startswith("references/")):
            if not (pathlib.Path(citing_dir) / ref).exists():
                issues.append(Issue(skill or ref, f"local reference '{ref}' does not exist relative to its citing file"))
            continue
        if not (repo_root / ref).exists():
            issues.append(Issue(skill or ref, f"local reference '{ref}' does not exist in the suite repo"))
    return issues


_ADR_PATH_RE = re.compile(r"`(docs/adr/(\d{4})-[^`]+)`")


def adr_issues(text, skill=""):
    """Forbid citing a specific suite ADR from skill prose, in either spelling:
    the bare ``ADR-NNNN`` shorthand, or a backtick-quoted
    ``docs/adr/NNNN-slug.md`` path — same category, same reason (internal
    maintainer doc, never shipped with the skill). The bare `` `docs/adr/` ``
    directory mention (an instruction to *write* a new ADR there, not a
    citation of one) is deliberately unaffected — only a path naming a
    specific numbered ADR file is flagged."""
    issues = []
    for m in re.finditer(r"ADR-(\d{4})", text):
        num = m.group(1)
        issues.append(Issue(
            skill or f"ADR-{num}",
            f"skill prose references ADR-{num} — suite ADRs are internal maintainer docs, "
            "never shipped with the skill; state the rule inline instead",
        ))
    for m in _ADR_PATH_RE.finditer(text):
        ref = m.group(1)
        issues.append(Issue(
            skill or ref,
            f"skill prose references '{ref}' — suite ADRs are internal maintainer docs, "
            "never shipped with the skill; state the rule inline instead",
        ))
    return issues


def ticket_ref_issues(text, skill=""):
    """'ticket N' / 'PR #N' / 'pull request #N' — this suite's own internal
    issue-tracker and forge-PR numbers, same category as an ADR-NNNN citation
    (adr_issues above): meaningful to a maintainer working in this repo's
    history, not to a target repo reading the shipped skill. Plain prose, not
    backtick-restricted (unlike scratch_ref_issues) — these aren't file
    paths, they're inline citations."""
    issues = []
    for m in re.finditer(r"\b[Tt]icket[\s-]+\d+\b|\bPR\s*#\d+\b|\bpull request\s*#\d+\b", text):
        ref = m.group(0)
        issues.append(Issue(
            skill or ref,
            f"skill prose references '{ref}' — ticket/PR numbers are internal maintainer "
            "tracking, never shipped with the skill; state the fact inline instead",
        ))
    return issues


def scratch_ref_issues(text, skill=""):
    """`.scratch/` is this suite's own internal issue tracker (tickets,
    specs) — ephemeral maintainer working state, same category as an
    ADR-NNNN citation (adr_issues above): a real file today, but never
    shipped with the skill and not guaranteed to exist or mean the same
    thing to a target repo reading it. Backtick-quoted only, same as
    local_ref_issues — a plain-prose mention of "scratch work" isn't a link.
    Exempts `.scratch/refactor/` specifically — the reserved path name a
    *target* repo's own local issue tracker uses when there's no external
    forge (`local-issue-tracker-template.md`), a legitimate documented
    convention this suite deliberately sets up, not a leak of this suite's
    own backlog (which never uses that name for any of its own topics)."""
    issues = []
    text = _FENCE_RE.sub("", text)
    for m in re.finditer(r"`([^`]+)`", text):
        ref = m.group(1)
        if ref.startswith(".scratch/") and not ref.startswith(".scratch/refactor/"):
            issues.append(Issue(
                skill or ref,
                f"skill prose references '{ref}' — .scratch/ is the suite's internal issue "
                "tracker, never shipped with the skill; state the fact inline instead",
            ))
    return issues



# Human-facing docs: README.md and docs/** except the maintainer-only trees.
DOC_CITATION_EXEMPT_DIRS = ("docs/adr/", "docs/agents/")


def doc_citation_issues(text, path):
    """README.md and docs/** explain in their own words: no ADR number, no
    ``docs/adr/NNNN-…`` path, no ``PR #N``, no ``.scratch/`` path. ``ticket 42``
    stays legal there — it is the example of how to name a ticket in a call —
    so ticket_ref_issues is not reused."""
    issues = []
    for m in re.finditer(r"ADR-\d{4}|docs/adr/\d{4}-|\bPR\s*#\d+\b|\bpull request\s*#\d+\b", text):
        issues.append(Issue(
            path,
            f"human-facing doc cites '{m.group(0)}' — docs explain in their own words and "
            "cite no ADR or PR numbers",
        ))
    if ".scratch/" in text:
        issues.append(Issue(
            path,
            "human-facing doc names a '.scratch/' path — docs cite no ticket or scratch files",
        ))
    return issues


# --------------------------------------------------------------------------
# Glossary vocabulary
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class Glossary:
    terms: list
    avoid: list


def parse_glossary(text):
    terms = re.findall(r"\*\*([A-Za-z][A-Za-z ]+)\*\*:", text)
    avoid = []
    for m in re.finditer(r"_Avoid_:?\s*(.+)", text):
        for part in m.group(1).split(","):
            term = part.strip()
            if term and "use the term as-is" not in term:
                avoid.append(term)
    return Glossary(terms=terms, avoid=avoid)


def vocab_issues(terms, avoid, skills, allow):
    """skills: {skill_name: SKILL.md body}; allow: set of (skill, term) pairs."""
    issues = []
    for term in terms:
        pattern = re.compile(r"\b" + re.escape(term) + r"s?\b", re.I)
        if not any(pattern.search(body) for body in skills.values()):
            issues.append(Issue(GLOSSARY_PATH, f"glossary term '{term}' is defined but never used in the suite"))
    for skill, body in skills.items():
        for term in avoid:
            if (skill, term) in allow:
                continue
            if re.search(r"\b" + re.escape(term) + r"s?\b", body, re.I):
                issues.append(Issue(skill, f"glossary avoid-term '{term}' used — the glossary says to use the preferred term instead"))
    return issues


# --------------------------------------------------------------------------
# Tier 2 — ADR-0004 rule propagation
# --------------------------------------------------------------------------

ADR0004_KEYWORDS = [
    "behavior-preserving",
    "Strangler Fig",
    "Kent Beck",
    "deterministic tools",
    "own branch",
]


def adr0004_propagation_issues(skills_text):
    """Check that every ADR-0004 rule keyword appears somewhere in the suite's
    skill texts (references included)."""
    issues = []
    combined = "\n".join(skills_text.values())
    for kw in ADR0004_KEYWORDS:
        if not re.search(re.escape(kw), combined, re.I):
            issues.append(
                Issue(
                    "ADR-0004",
                    f"rule keyword '{kw}' from ADR-0004 not found in any skill text",
                )
            )
    return issues


# --------------------------------------------------------------------------
# Advisories
# --------------------------------------------------------------------------


def is_advisory(issue):
    """True for any advisory-only issue — size/orphan/duplication/
    clarity — that a caller (main(), a test) should exclude from a hard
    failure. Every advisory check's message names its category ending in
    the word "advisory"; one shared test instead of a growing list of
    per-category prefixes to keep in sync."""
    return "advisory" in issue.message

# --------------------------------------------------------------------------
# Tier 2 — Glossary reverse check
# --------------------------------------------------------------------------


def glossary_reverse_issues(skills_text, context_text):
    """Flag domain vocabulary used in 2+ skills but absent from the glossary.

    Checks bold/emphasised terms (``**term**``) in skill files — these are
    the terms authors explicitly mark as domain jargon.  The check catches
    drift like ``slice``, ``design tree``, ``frontier``, ``smell`` that
    enters multiple skills without a glossary entry.
    """
    issues = []
    skill_bold = {}
    for name, body in skills_text.items():
        terms = set()
        for m in re.finditer(r"\*\*([A-Za-z][A-Za-z -]{2,})\*\*", body):
            terms.add(m.group(1).lower().strip())
        skill_bold[name] = terms

    term_usage = {}
    for name, terms in skill_bold.items():
        for t in terms:
            term_usage.setdefault(t, set()).add(name)

    glossary_terms = set()
    if context_text:
        for m in re.finditer(r"\*\*([A-Za-z][A-Za-z -]+)\*\*", context_text):
            glossary_terms.add(m.group(1).lower().strip())

    for term, users in sorted(term_usage.items()):
        if len(users) >= 2 and term not in glossary_terms and term not in GLOSSARY_REVERSE_ALLOW:
            user_list = ", ".join(sorted(users))
            issues.append(
                Issue(
                    GLOSSARY_PATH,
                    f"domain term '{term}' used in {len(users)} skills "
                    f"({user_list}) but missing from glossary",
                )
            )
    return issues


# --------------------------------------------------------------------------
# Tier 2 — ADR staleness detection
# --------------------------------------------------------------------------


def parse_adr_graph(adr_dir):
    """Parse ADRs for ``retired``/``supersedes``/``amends`` metadata.

    Returns ``(graph, superseded_map, retired_set)`` where:
    - *graph* is ``{adr_num: [referenced_adr_nums]}``
    - *superseded_map* is ``{superseded_num: successor_num}``
    - *retired_set* is ``{adr_num}`` for ADRs marked retired
    """
    adr_dir = pathlib.Path(adr_dir)
    graph = {}
    superseded_map = {}
    retired_set = set()
    for p in sorted(adr_dir.glob("*.md")):
        text = p.read_text()
        num_m = re.match(r"(\d{4})", p.name)
        if not num_m:
            continue
        num = num_m.group(1)
        refs = [m.group(1) for m in re.finditer(r"ADR-(\d{4})", text)]
        graph[num] = refs
        # Detect "This supersedes ADR-NNNN" or "supersedes ADR-NNNN"
        for m in re.finditer(r"supersedes\s+ADR-(\d{4})", text, re.I):
            superseded_map[m.group(1)] = num
        # Detect "retired" in the title (first heading)
        title_m = re.match(r"#\s+.*", text)
        if title_m and re.search(r"\bretired\b", title_m.group(), re.I):
            retired_set.add(num)
        # Detect "This amends ADR-NNNN" — amends creates a dependency edge
        # but does not retire the amended ADR.
    return graph, superseded_map, retired_set


def adr_staleness_issues(skills_text, adr_dir):
    """Flag skills that reference a superseded or retired ADR."""
    issues = []
    _, superseded_map, retired_set = parse_adr_graph(adr_dir)
    if not superseded_map and not retired_set:
        return issues

    for skill_name, body in skills_text.items():
        for old_num, successor_num in sorted(superseded_map.items()):
            old_ref = f"ADR-{old_num}"
            succ_ref = f"ADR-{successor_num}"
            if re.search(r"ADR-" + old_num, body) and succ_ref not in body:
                issues.append(
                    Issue(
                        skill_name,
                        f"references {old_ref} which is superseded by "
                        f"{succ_ref} — skill should note the successor",
                    )
                )
        for num in sorted(retired_set):
            ref = f"ADR-{num}"
            if re.search(r"ADR-" + num, body):
                issues.append(
                    Issue(
                        skill_name,
                        f"references {ref} which is retired — "
                        "skill should remove or update the reference",
                    )
                )
    return issues


# --------------------------------------------------------------------------
# Tier 2 — writing-for-agents advisories
#
# Four checks lifted from the writing-for-agents skill's own levers, each
# heuristic enough to warrant "advisory" rather than a hard fail: a growing
# SKILL.md (progressive disclosure), a references/ file nothing points at
# (a document with no pointer at all), the same long sentence restated in
# two places (single source of truth), and a vague completion criterion
# (checkable vs. fuzzy).
# --------------------------------------------------------------------------

SKILL_MD_WORD_LIMIT = 1500


def size_issues(skills_text):
    """Advisory: a SKILL.md entry point past this word count is a sign more
    of it belongs in references/ instead — the ceiling is a prompt to look,
    not a rule anything must obey exactly."""
    issues = []
    for skill, text in skills_text.items():
        body = re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.S)
        word_count = len(body.split())
        if word_count > SKILL_MD_WORD_LIMIT:
            issues.append(
                Issue(
                    skill,
                    f"size advisory: SKILL.md is {word_count} words (over the "
                    f"{SKILL_MD_WORD_LIMIT}-word guideline) — consider moving "
                    "more of it into references/",
                )
            )
    return issues


def orphaned_reference_issues(reference_files, all_text_by_path):
    """Advisory: a file shipped under some skill's references/ that no
    SKILL.md or other reference file ever names by path — a context
    pointer with nothing pointing at it, disclosed content nobody reaches.
    ``reference_files``: iterable of (skill, relative_path) for every file
    under a skill's references/. ``all_text_by_path``: {path: text} for
    every SKILL.md and reference file in the suite (path relative to the
    suite root, e.g. ``skills/refactor-scan/references/foo.md``)."""
    issues = []
    for skill, rel_path in reference_files:
        haystack = "\n".join(t for p, t in all_text_by_path.items() if p != rel_path)
        # A citation is now written relative to the citing file (ADR-0061),
        # so it never repeats the full suite-root-relative path found here —
        # only its basename is a reliable, style-independent signal.
        basename = pathlib.PurePosixPath(rel_path).name
        if basename not in haystack:
            issues.append(
                Issue(
                    skill,
                    f"orphan advisory: {rel_path} ships under references/ but "
                    "no SKILL.md or other reference file names it — dead "
                    "disclosed content, or a pointer that got lost",
                )
            )
    return issues


DUPLICATION_MIN_WORDS = 15
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.?!])\s+(?=[A-Z`*\d])")
_CODE_FENCE_RE = re.compile(r"```.*?```", re.S)


def _long_sentences(text):
    """Yield normalised sentences of at least DUPLICATION_MIN_WORDS words,
    skipping fenced code blocks (commands/config repeat legitimately)."""
    text = _CODE_FENCE_RE.sub("", text)
    for raw in _SENTENCE_SPLIT_RE.split(text):
        norm = re.sub(r"\s+", " ", raw).strip(" -*`")
        if len(norm.split()) >= DUPLICATION_MIN_WORDS:
            yield norm


def duplication_issues(all_text_by_path, allow=frozenset()):
    """Advisory: the same long sentence verbatim in two files — the
    single-source-of-truth violation writing-for-agents warns about (a fact
    restated instead of pointed at drifts the moment one copy is edited and
    not the other). Exact-match only: catches copy-paste duplication, not
    paraphrased restatement. ``allow``: set of (path_a, path_b) pairs
    (either order) whose overlap is a deliberate, reviewed exception."""
    issues = []
    seen_at = {}
    flagged = set()
    for path, text in sorted(all_text_by_path.items()):
        for sentence in _long_sentences(text):
            key = sentence.lower()
            if key in seen_at:
                other = seen_at[key]
                if other == path or key in flagged:
                    continue
                if frozenset({other, path}) in allow:
                    continue
                flagged.add(key)
                preview = sentence if len(sentence) <= 90 else sentence[:87] + "..."
                issues.append(
                    Issue(
                        path,
                        f"duplication advisory: a {len(sentence.split())}-word "
                        f"sentence also appears verbatim in {other}: \"{preview}\"",
                    )
                )
            else:
                seen_at[key] = path
    return issues


VAGUE_COMPLETION_PHRASES = [
    "understanding reached", "properly implemented", "properly done",
    "correctly implemented", "correctly done", "adequately",
    "sufficiently", "reasonably confident", "good enough", "as appropriate",
]


def completion_clarity_issues(skills_text):
    """Advisory: a Completion criterion section using a vague, subjective
    phrase instead of a checkable condition — the clarity lever
    writing-for-agents ties to premature completion (a fuzzy bound invites
    ending the step before it's genuinely done)."""
    issues = []
    for skill, text in skills_text.items():
        m = re.search(r"## Completion criterion\n(.*?)(?=\n## |\Z)", text, re.S)
        if not m:
            continue
        section = m.group(1)
        for phrase in VAGUE_COMPLETION_PHRASES:
            if re.search(re.escape(phrase), section, re.I):
                issues.append(
                    Issue(
                        skill,
                        f"clarity advisory: Completion criterion uses the vague "
                        f"phrase '{phrase}' — state a checkable condition instead",
                    )
                )
    return issues


# --------------------------------------------------------------------------
# Whole-repo orchestration
# --------------------------------------------------------------------------

def tooling_model_issues(repo_root):
    """Schemas, the fixed JSON form, one recommended Tool per Role and Pack, the Tools' details
    files and the generated docs; the checks live in tooling_docs.py, beside the generator."""
    return [Issue(where, problem) for where, problem in tooling_docs.check(repo_root)]


def adr_banner_issues(repo_root):
    """Both sides of every banner relation, and the generated ADR index; the checks live in
    adr_index.py, beside the generator."""
    return [Issue(where, problem) for where, problem in adr_index.check(repo_root)]


SCENARIO_DIR = "docs/agents/evals"
_COVERS_LINE = re.compile(r"^Covers:(.*)$", re.MULTILINE)
_BACKTICKED = re.compile(r"`([^`]+)`")


def scenario_covers_issues(repo_root):
    """Every scenario names the skill files whose behaviour it tests, in one
    `Covers:` line of backticked paths under skills/ that exist — so a change
    to a skill file finds the scenarios to play."""
    issues = []
    for f in sorted((repo_root / SCENARIO_DIR).glob("*.md")):
        if f.name == "README.md":
            continue
        rel = f.relative_to(repo_root).as_posix()
        match = _COVERS_LINE.search(f.read_text())
        if match is None:
            issues.append(Issue(rel, "scenario has no `Covers:` line naming the skill files it tests"))
            continue
        paths = _BACKTICKED.findall(match.group(1))
        if not paths:
            issues.append(Issue(rel, "`Covers:` names no skill file"))
        for path in paths:
            if not path.startswith("skills/"):
                issues.append(Issue(rel, f"`Covers:` path '{path}' is not under skills/"))
            elif not (repo_root / path).is_file():
                issues.append(Issue(rel, f"`Covers:` path '{path}' does not exist"))
    return issues


# --------------------------------------------------------------------------
# Word budget: every Markdown file under skills/ has a ceiling, set at its
# size plus a tenth when the budget came in. A change that needs more raises
# the number here, so the growth shows in the diff and is decided in review.
# --------------------------------------------------------------------------

WORD_BUDGET = {
    "skills/continuous-housekeeping/SKILL.md": 400,
    "skills/continuous-housekeeping/references/housekeeping-setup.md": 1600,
    "skills/continuous-housekeeping/references/housekeeping-track.md": 4230,
    "skills/continuous-refactoring/SKILL.md": 1690,
    "skills/continuous-refactoring/references/merging.md": 370,
    "skills/continuous-refactoring/references/ready.md": 270,
    "skills/continuous-refactoring/references/without-a-forge.md": 340,
    "skills/continuous-refactoring-run/SKILL.md": 1725,
    "skills/continuous-refactoring-run/references/coverage-service.md": 600,
    "skills/continuous-refactoring-run/references/design-point.md": 2570,
    "skills/continuous-refactoring-run/references/filing-a-ticket.md": 1050,
    "skills/continuous-refactoring-run/references/forge-facing-writing.md": 450,
    "skills/continuous-refactoring-run/references/foundational-refactoring-rules.md": 340,
    "skills/continuous-refactoring-run/references/glossary.md": 6330,
    "skills/continuous-refactoring-run/references/implement-point.md": 3190,
    "skills/continuous-refactoring-run/references/investigation-track.md": 1190,
    "skills/continuous-refactoring-run/references/local-issue-tracker-template.md": 120,
    "skills/continuous-refactoring-run/references/noting-ideas.md": 440,
    "skills/continuous-refactoring-run/references/onboarding-setup-interview.md": 2510,
    "skills/continuous-refactoring-run/references/opening-a-merge-request.md": 1660,
    "skills/continuous-refactoring-run/references/own-pack.md": 750,
    "skills/continuous-refactoring-run/references/packs/generic/bc-promise.md": 1370,
    "skills/continuous-refactoring-run/references/packs/generic/ci-runner.md": 160,
    "skills/continuous-refactoring-run/references/packs/generic/editorconfig.md": 200,
    "skills/continuous-refactoring-run/references/packs/generic/secret-detection.md": 420,
    "skills/continuous-refactoring-run/references/packs/php/README.md": 380,
    "skills/continuous-refactoring-run/references/packs/php/composer.md": 260,
    "skills/continuous-refactoring-run/references/packs/js/eslint.md": 1640,
    "skills/continuous-refactoring-run/references/packs/js/js-coverage.md": 560,
    "skills/continuous-refactoring-run/references/packs/js/js-test-runner.md": 840,
    "skills/continuous-refactoring-run/references/packs/js/tsc.md": 740,
    "skills/continuous-refactoring-run/references/packs/js/npm.md": 1020,
    "skills/continuous-refactoring-run/references/packs/php/code-coverage.md": 3830,
    "skills/continuous-refactoring-run/references/packs/php/ecs.md": 100,
    "skills/continuous-refactoring-run/references/packs/php/infection.md": 690,
    "skills/continuous-refactoring-run/references/packs/php/pest-mutate.md": 140,
    "skills/continuous-refactoring-run/references/packs/php/php-cs-fixer.md": 2180,
    "skills/continuous-refactoring-run/references/packs/php/phpcs.md": 110,
    "skills/continuous-refactoring-run/references/packs/php/phpmd.md": 3170,
    "skills/continuous-refactoring-run/references/packs/php/phpstan.md": 2790,
    "skills/continuous-refactoring-run/references/packs/php/phpunit.md": 1780,
    "skills/continuous-refactoring-run/references/packs/php/pint.md": 100,
    "skills/continuous-refactoring-run/references/packs/php/psalm.md": 820,
    "skills/continuous-refactoring-run/references/packs/php/psr-4.md": 1110,
    "skills/continuous-refactoring-run/references/packs/php/rector.md": 1300,
    "skills/continuous-refactoring-run/references/packs/php/roave-bc-check.md": 580,
    "skills/continuous-refactoring-run/references/packs/php/semgrep.md": 520,
    "skills/continuous-refactoring-run/references/packs/twig-php/twig-cs-fixer.md": 250,
    "skills/continuous-refactoring-run/references/packs/twig-php/twigstan.md": 200,
    "skills/continuous-refactoring-run/references/planning-a-baseline-ticket.md": 1530,
    "skills/continuous-refactoring-run/references/prerequisites/git.md": 80,
    "skills/continuous-refactoring-run/references/prerequisites/onboarding-setup.md": 100,
    "skills/continuous-refactoring-run/references/principles.md": 1070,
    "skills/continuous-refactoring-run/references/reconcile.md": 590,
    "skills/continuous-refactoring-run/references/refactoring-operations.md": 1640,
    "skills/continuous-refactoring-run/references/rejection.md": 900,
    "skills/continuous-refactoring-run/references/reporting-progress.md": 320,
    "skills/continuous-refactoring-run/references/reviewing-a-change.md": 1030,
    "skills/continuous-refactoring-run/references/reviewing-a-merge-request.md": 950,
    "skills/continuous-refactoring-run/references/selection.md": 740,
    "skills/continuous-refactoring-run/references/signals.md": 870,
    "skills/continuous-refactoring-run/references/structural-candidate-search.md": 600,
    "skills/continuous-refactoring-run/references/tooling-model.md": 2440,
    "skills/continuous-refactoring-run/references/tooling-parser.md": 1400,
    "skills/continuous-refactoring-run/references/track-choice.md": 660,
    "skills/continuous-refactoring-run/references/track-scan.md": 1900,
    "skills/continuous-refactoring-run/references/tracker-file-templates.md": 930,
    "skills/continuous-refactoring-run/references/updating-the-base.md": 1300,
    "skills/continuous-refactoring-run/references/worklist.md": 1330,
}


def word_budget_issues(repo_root, budget=None):
    """Every skill file stays within its word budget, and every skill file has one."""
    budget = WORD_BUDGET if budget is None else budget
    issues = []
    skills_dir = pathlib.Path(repo_root) / "skills"
    for f in sorted(skills_dir.rglob("*.md")):
        rel = f.relative_to(repo_root).as_posix()
        words = len(f.read_text().split())
        limit = budget.get(rel)
        if limit is None:
            issues.append(Issue(rel, f"no word budget: add `\"{rel}\": <limit>` to WORD_BUDGET ({words} words now)"))
        elif words > limit:
            issues.append(Issue(rel, f"over its word budget: {words} words, limit {limit} — cut, or raise the limit in WORD_BUDGET"))
    for rel in sorted(budget):
        if not (pathlib.Path(repo_root) / rel).is_file():
            issues.append(Issue(rel, "WORD_BUDGET names a file that does not exist"))
    return issues


def validate_repo(repo_root):
    repo_root = pathlib.Path(repo_root)
    issues = []
    skills_dir = repo_root / "skills"
    suite_names = sorted(d.name for d in skills_dir.iterdir() if d.is_dir())

    ledger_text = (repo_root / LEDGER_PATH).read_text() if (repo_root / LEDGER_PATH).exists() else None
    if ledger_text is None:
        issues.append(Issue(LEDGER_PATH, f"missing reference ledger — required at {LEDGER_PATH}"))
        ledger = {}
    else:
        ledger = parse_ledger(ledger_text)

    context_text = (repo_root / GLOSSARY_PATH).read_text() if (repo_root / GLOSSARY_PATH).exists() else None
    if context_text is None:
        issues.append(Issue(GLOSSARY_PATH, f"missing glossary — required at {GLOSSARY_PATH}"))
        glossary = Glossary(terms=[], avoid=[])
    else:
        glossary = parse_glossary(context_text)

    skills_text = {}
    # Full text per skill — SKILL.md plus every file it ships under
    # references/, concatenated. Progressive disclosure moved a lot of a
    # skill's actual content out of SKILL.md and behind a pointer (see
    # writing-for-agents): the semantic checks below (glossary usage, ADR-0004
    # propagation) are about what the *skill*
    # says, not what its entry-point file happens to say directly, so they
    # read this instead of skills_text.
    skills_text_full = {}
    # path (relative to repo root, e.g. "skills/refactor-scan/SKILL.md" or
    # ".../references/foo.md") -> text, for every file in scope below — the
    # orphan-reference and duplication advisories both need to see the whole
    # suite at once, not one skill at a time.
    all_text_by_path = {}
    reference_files = []  # (skill, relative_path) for every references/ file

    for d in sorted(skills_dir.iterdir()):
        if not d.is_dir():
            continue
        md = d / "SKILL.md"
        if not md.exists():
            issues.append(Issue(d.name, "missing SKILL.md"))
            continue
        text = md.read_text()
        skills_text[d.name] = text
        all_text_by_path[md.relative_to(repo_root).as_posix()] = text
        full_parts = [text]
        shipped = any(shipped for _, shipped in ledger.get(d.name, []))
        issues += frontmatter_issues(text, d.name)
        issues += section_issues(text, d.name, requires_fallback=shipped)
        issues += global_ref_issues(text, d.name, set(suite_names), ledger)
        issues += local_ref_issues(text, repo_root, skill=d.name, citing_dir=d)
        issues += adr_issues(text, skill=d.name)
        issues += scratch_ref_issues(text, skill=d.name)
        issues += ticket_ref_issues(text, skill=d.name)

        # Every file a skill ships under references/ — not just its top-level
        # *.md — is in scope for the same four checks: a reference doc or
        # script can live nested (e.g. packs/php/composer.md), and a
        # non-.md file (e.g. tooling_tree.py) can carry an ADR, .scratch/, or
        # ticket/PR citation in its own docstrings/comments just as easily as
        # prose can. Skip compiled bytecode and its cache directory — never
        # source, never shipped intentionally.
        references_dir = d / "references"
        for ref_file in sorted(references_dir.rglob("*")):
            if ref_file.is_dir() or ref_file.suffix == ".pyc" or "__pycache__" in ref_file.parts:
                continue
            ref_text = ref_file.read_text()
            ref_skill = f"{d.name}/references/{ref_file.relative_to(references_dir)}"
            ref_rel_path = ref_file.relative_to(repo_root).as_posix()
            issues += local_ref_issues(ref_text, repo_root, skill=ref_skill, citing_dir=ref_file.parent)
            issues += adr_issues(ref_text, skill=ref_skill)
            issues += scratch_ref_issues(ref_text, skill=ref_skill)
            issues += ticket_ref_issues(ref_text, skill=ref_skill)
            # The glossary defines every term and lists every avoid-word, so
            # it stays out of the text the vocabulary checks read: a term
            # counts as used only where a skill uses it.
            if ref_rel_path != GLOSSARY_PATH:
                full_parts.append(ref_text)
            all_text_by_path[ref_rel_path] = ref_text
            reference_files.append((d.name, ref_rel_path))

        skills_text_full[d.name] = "\n".join(full_parts)

    issues += vocab_issues(glossary.terms, glossary.avoid, skills_text_full, set(VOCAB_ALLOW))

    # --- fixture project self-containment ---
    # fixtures/<lang>/<name>/project/** simulates a real target repo's own
    # file tree — it's what a real skill run would write into a real target,
    # so it must read exactly the way real output would: the same
    # ticket/PR/ADR/.scratch ban that keeps skills/** self-contained applies
    # doubly here, since this content stands in for the thing being shipped,
    # not the shipping mechanism itself.
    for project_dir in sorted(repo_root.glob("fixtures/*/*/project")):
        for f in sorted(project_dir.rglob("*")):
            if not f.is_file():
                continue
            rel = f.relative_to(repo_root).as_posix()
            text = f.read_text()
            issues += ticket_ref_issues(text, skill=rel)
            issues += adr_issues(text, skill=rel)
            issues += scratch_ref_issues(text, skill=rel)

    # --- human-facing docs ---
    doc_paths = [repo_root / "README.md"] + sorted((repo_root / "docs").rglob("*.md"))
    for f in doc_paths:
        if not f.is_file():
            continue
        rel = f.relative_to(repo_root).as_posix()
        if rel.startswith(DOC_CITATION_EXEMPT_DIRS):
            continue
        issues += doc_citation_issues(f.read_text(), rel)

    # --- scenarios: each names the skill files it covers ---
    issues += scenario_covers_issues(repo_root)

    # --- word budget per skill file ---
    issues += word_budget_issues(repo_root)

    # --- the tooling model: schemas, fixed form, generated docs ---
    issues += tooling_model_issues(repo_root)

    # --- Tier 2: semantic checks ---
    adr_dir = repo_root / "docs" / "adr"
    issues += adr0004_propagation_issues(skills_text_full)

    if context_text:
        issues += glossary_reverse_issues(skills_text_full, context_text)

    if adr_dir.is_dir():
        issues += adr_staleness_issues(skills_text, adr_dir)
        issues += adr_banner_issues(repo_root)

    # --- writing-for-agents advisories ---
    issues += size_issues(skills_text)
    issues += orphaned_reference_issues(reference_files, all_text_by_path)
    issues += duplication_issues(all_text_by_path, allow=set(DUPLICATION_ALLOW))
    issues += completion_clarity_issues(skills_text)

    return sorted(issues, key=lambda i: (i.skill, i.message))


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Static validation of the skill suite (Tier 1 + Tier 2)",
        epilog=(
            "Tier 2 checks: ADR-0004 rule propagation, glossary reverse check, "
            "ADR staleness detection"
        ),
    )
    ap.add_argument("root", nargs="?", default=".", help="suite repo root (default: current directory)")
    args = ap.parse_args(argv)

    issues = validate_repo(args.root)
    errors = [i for i in issues if not is_advisory(i)]
    if issues:
        print("Suite skill validation report:")
        for i in issues:
            prefix = "warning" if is_advisory(i) else "error"
            print(f"  {prefix}: {i.skill}: {i.message}")
    else:
        print("All suite skills validated clean.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())