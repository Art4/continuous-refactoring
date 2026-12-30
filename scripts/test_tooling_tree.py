"""Tests for the tooling-tree parser (skills/continuous-refactoring-run/references/tooling_tree.py)

The model (Roles, Tools and Stages in Packs) and the graph outputs computed from the seed the caller
hands in. Synthetic Packs test the rules; the suite's own Packs are loaded to test the data.
"""

import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
import weakref

_REFERENCES = pathlib.Path(__file__).resolve().parents[1] / "skills" / "continuous-refactoring-run" / "references"
_spec = importlib.util.spec_from_file_location("tooling_tree", _REFERENCES / "tooling_tree.py")
tp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tp)

TRACKER_FILE = "docs/agents/issue-tracker.md"


def make_repo(onboarded=True):
    tmp = tempfile.TemporaryDirectory()
    root = pathlib.Path(tmp.name)
    if onboarded:
        (root / "docs/agents").mkdir(parents=True)
        (root / TRACKER_FILE).write_text("# Issue tracker\n\n## Refactoring operations\n\n- **Search:** `gh issue list`\n")
    return tmp, root


def stage(slug, track="Safety Net", requires=(), waits_for=(), **extra):
    return {"slug": slug, "name": slug.upper(), "track": track, "requires": list(requires), "waits_for": list(waits_for), **extra}


def tool(slug, stages, roles=("alpha",), status="recommended", uses="uses", **extra):
    return {"tool": slug, "name": slug.title(), "uses": uses, "roles": list(roles), "status": status,
            "details": f"{slug}.md", "stages": stages, **extra}


def pack(name, tools, applies_when="Always.", scope=None):
    doc = {"pack": name, "applies_when": applies_when, "tools": tools}
    if scope is not None:
        doc["scope"] = scope
    return doc


ROLES = {"roles": [
    {"slug": slug, "name": slug.title(), "purpose": "p", "signal": None}
    for slug in ("alpha", "beta", "gamma", "delta")
]}


class Model:
    """Synthetic Packs on disk for the lifetime of a test."""

    def __init__(self, packs, roles=None):
        root = pathlib.Path(tempfile.mkdtemp())
        weakref.finalize(self, shutil.rmtree, root, True)
        for doc in packs:
            (root / "packs" / doc["pack"]).mkdir(parents=True)
            (root / "packs" / doc["pack"] / "pack.json").write_text(json.dumps(doc))
        (root / "roles.json").write_text(json.dumps(roles or ROLES))
        self.packs_dir, self.roles_json = root / "packs", root / "roles.json"

    def load(self):
        return tp.load_model(self.packs_dir, self.roles_json)

    def compute(self, seed=None, onboarded=True):
        model = self.load()
        repo_tmp, repo = make_repo(onboarded)
        with repo_tmp:
            full = {"fulfilled": [], "rejected": {}, "packs": None, "not_applicable": [], "requested": [], "runtime": {}}
            full.update(seed or {})
            return tp.compute(repo, model, full)


def chain():
    """alpha: a1 -> a2 (one Tool); beta: b1 requires a2, in Guardrails: g1 requires a1."""
    return Model([pack("main", [
        tool("a", [stage("a1"), stage("a2", requires=["a1"])], roles=["alpha"]),
        tool("b", [stage("b1", requires=["a2"])], roles=["beta"]),
        tool("g", [stage("g1", track="Guardrails", requires=["a1"])], roles=["gamma"]),
    ])])


def languages():
    """A role filled once per scope: Code Style (alpha) in php (two competing Tools) and in twig, and a
    php Stage that requires static analysis (beta), which a twig Tool also plays."""
    return Model([
        pack("php", [
            tool("fixer", [stage("fixer")], roles=["alpha"]),
            tool("pint", [stage("pint")], roles=["alpha"], status="recognized"),
            tool("analyser", [stage("analyser")], roles=["beta"]),
            tool("refactor", [stage("refactor", requires=["beta"])], roles=["gamma"]),
        ], scope="php"),
        pack("twig", [
            tool("twig-fixer", [stage("twig-fixer")], roles=["alpha"]),
            tool("twig-lint", [stage("twig-lint")], roles=["beta"]),
        ], scope="twig"),
    ])


class ScopeTests(unittest.TestCase):
    def test_a_role_is_filled_once_per_scope(self):
        out = languages().compute({"fulfilled": ["fixer"]})
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
        self.assertEqual(filled[("alpha", "php")], "fixer")
        self.assertIsNone(filled[("alpha", "twig")])
        self.assertIn("twig-fixer", out["tracks"]["Safety Net"]["backlog"])
        out_tools = {t["tool"] for t in out["tools"] if t["out"]}
        self.assertNotIn("twig-fixer", out_tools)

    def test_tools_of_one_scope_still_compete(self):
        out = languages().compute({"fulfilled": ["pint"]})
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
        self.assertEqual(filled[("alpha", "php")], "pint")
        self.assertEqual({t["tool"] for t in out["tools"] if t["out"]}, {"fixer"})
        self.assertIn("twig-fixer", out["tracks"]["Safety Net"]["backlog"])

    def test_both_scopes_can_be_fulfilled_side_by_side(self):
        out = languages().compute({"fulfilled": ["fixer", "twig-fixer"]})
        self.assertEqual({t["tool"] for t in out["tools"] if t["out"]}, {"pint"})  # only php's own alternative

    def test_a_required_role_is_filled_in_the_scope_of_the_stage(self):
        reasons = lambda out: {w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}
        out = languages().compute({"fulfilled": ["twig-lint"]})
        self.assertEqual(reasons(out)["refactor"], "blocked — no Tool fills the Role beta")
        out = languages().compute({"fulfilled": ["analyser"]})
        self.assertNotIn("refactor", reasons(out))

    def test_a_stage_may_not_require_a_role_nothing_of_its_scope_plays(self):
        with self.assertRaises(tp.PackError) as caught:
            Model([
                pack("php", [tool("a", [stage("a1", requires=["beta"])], roles=["alpha"])], scope="php"),
                pack("twig", [tool("b", [stage("b1")], roles=["beta"])], scope="twig"),
            ]).load()
        self.assertIn("scope php", str(caught.exception))

    def test_rejecting_a_role_closes_its_tools_in_every_scope(self):
        out = languages().compute({"rejected": {"alpha": None}})
        self.assertTrue({"fixer", "twig-fixer"} <= set(out["closed_by_rejection"]))

    def test_a_scope_must_be_a_slug(self):
        with self.assertRaises(tp.PackError):
            Model([pack("php", [tool("a", [stage("a1")])], scope="Not A Slug")]).load()

    def test_the_suites_php_pack_has_the_scope_php(self):
        model = tp.load_model()
        self.assertEqual(model["packs"]["php"]["scope"], "php")
        self.assertIsNone(model["packs"]["generic"]["scope"])


class LoadModelTests(unittest.TestCase):
    def test_the_suites_own_packs_load(self):
        model = tp.load_model()
        self.assertIn("composer", model["stages"])
        self.assertEqual(list(model["packs"])[0], "generic")

    def test_no_stage_is_recognition_only_or_an_aggregation_node(self):
        model = tp.load_model()
        for gone in ("structural-scan", "php-safety-net", "is-php-project", "static-code-analyzer", "has-real-dependency",
                     "phpstan-not-psalm", "phpstan-baseline-empty", "test-runner-if-missing"):
            self.assertNotIn(gone, model["stages"])

    def test_every_stage_belongs_to_a_tool_that_plays_a_role(self):
        model = tp.load_model()
        for slug, s in model["stages"].items():
            self.assertTrue(model["tools"][s["tool"]]["roles"], slug)

    def test_a_tool_may_share_its_slug_with_its_only_stage(self):
        model = chain().load()
        self.assertEqual(set(model["tools"]), {"a", "b", "g"})
        m = Model([pack("main", [tool("b1", [stage("b1")])])]).load()
        self.assertIn("b1", m["stages"])

    def test_a_tool_may_not_share_its_slug_with_one_of_several_stages(self):
        with self.assertRaises(tp.PackError) as caught:
            Model([pack("main", [tool("a1", [stage("a1"), stage("a2")])])]).load()
        self.assertIn("a1:", str(caught.exception))
        self.assertIn("rename the tool, not the stage", str(caught.exception))

    def test_generic_comes_first(self):
        model = Model([pack("zeta", [tool("z", [stage("z1")])]), pack("generic", [tool("g", [stage("g1")])])]).load()
        self.assertEqual(list(model["packs"]), ["generic", "zeta"])
        self.assertEqual(model["stage_order"], ["g1", "z1"])

    def test_a_pack_comes_after_the_packs_it_follows(self):
        follower = pack("alpha", [tool("a", [stage("a1")])])
        follower["follows"] = ["php"]
        model = Model([follower, pack("php", [tool("p", [stage("p1")], roles=["beta"])]),
                       pack("generic", [tool("g", [stage("g1")], roles=["gamma"])])]).load()
        self.assertEqual(list(model["packs"]), ["generic", "php", "alpha"])
        self.assertEqual(model["stage_order"], ["g1", "p1", "a1"])

    def test_follows_only_orders(self):
        follower = pack("alpha", [tool("a", [stage("a1")])])
        follower["follows"] = ["php"]
        out = Model([follower, pack("php", [tool("p", [stage("p1")], roles=["beta"])])]).compute({"packs": ["alpha"]})
        self.assertEqual(out["tracks"]["Safety Net"]["workable"], ["a1"])

    def test_follows_that_names_no_pack_or_closes_a_cycle_is_refused(self):
        lost = pack("alpha", [tool("a", [stage("a1")])])
        lost["follows"] = ["nope"]
        with self.assertRaises(tp.PackError) as caught:
            Model([lost]).load()
        self.assertIn("follows the unknown pack 'nope'", str(caught.exception))
        one, two = pack("one", [tool("a", [stage("a1")])]), pack("two", [tool("b", [stage("b1")], roles=["beta"])])
        one["follows"], two["follows"] = ["two"], ["one"]
        with self.assertRaises(tp.PackError) as caught:
            Model([one, two]).load()
        self.assertIn("form a cycle: one, two", str(caught.exception))

    def test_broken_models_are_refused(self):
        cases = {
            "unknown role": [pack("m", [tool("a", [stage("a1")], roles=["nope"])])],
            "no role": [pack("m", [tool("a", [stage("a1")], roles=[])])],
            "bad track": [pack("m", [tool("a", [stage("a1", track="Elsewhere")])])],
            "duplicate stage": [pack("m", [tool("a", [stage("a1")]), tool("b", [stage("a1")])])],
            "duplicate tool": [pack("m", [tool("a", [stage("a1")]), tool("a", [stage("a2")])])],
            "tool with a role's slug": [pack("m", [tool("alpha", [stage("alpha")])])],
            "stage with a role's slug": [pack("m", [tool("a", [stage("alpha")])])],
            "requires unknown": [pack("m", [tool("a", [stage("a1", requires=["zz"])])])],
            "waits_for unknown": [pack("m", [tool("a", [stage("a1", waits_for=["zz"])])])],
            "any-of with a role": [pack("m", [tool("a", [stage("a1", requires=[["alpha", "a2"]]), stage("a2")])])],
            "any-of of one": [pack("m", [tool("a", [stage("a1", requires=[["a2"]]), stage("a2")])])],
            "bad status": [pack("m", [tool("a", [stage("a1")], status="maybe")])],
            "no applies_when": [{"pack": "m", "tools": [tool("a", [stage("a1")])]}],
            "bad min_runtime": [pack("m", [tool("a", [stage("a1")], min_runtime={"php": 7})])],
            "cycle": [pack("m", [tool("a", [stage("a1", requires=["a2"]), stage("a2", requires=["a1"])])])],
            "waits_for cycle": [pack("m", [tool("a", [stage("a1", waits_for=["a2"]), stage("a2", waits_for=["a1"])])])],
            "waits_for cycle over a role": [pack("m", [tool("a", [stage("a1", waits_for=["beta"])]), tool("b", [stage("b1", requires=["a1"])], roles=["beta"])])],
            "waits_for a role nothing plays": [pack("m", [tool("a", [stage("a1", waits_for=["gamma"])])])],
        }
        for label, packs in cases.items():
            with self.subTest(label), self.assertRaises(tp.PackError):
                Model(packs).load()

    def test_a_pack_written_with_the_old_after_key_is_told_to_rename_it(self):
        packs = [pack("m", [tool("a", [stage("a1", after=[])])])]
        with self.assertRaisesRegex(tp.PackError, "after is now named waits_for"):
            Model(packs).load()

    def test_a_stage_may_not_require_a_stage_of_a_later_track(self):
        packs = [pack("m", [tool("a", [stage("a1", requires=["g1"])]), tool("g", [stage("g1", track="Guardrails")], roles=["gamma"])])]
        with self.assertRaises(tp.PackError):
            Model(packs).load()
        ok = [pack("m", [tool("a", [stage("a1", track="Guardrails", requires=["s1"])]), tool("s", [stage("s1")], roles=["gamma"])])]
        Model(ok).load()

    def test_a_role_requirement_follows_the_same_track_rule(self):
        packs = [pack("m", [tool("a", [stage("a1", requires=["gamma"])]), tool("g", [stage("g1", track="Guardrails")], roles=["gamma"])])]
        with self.assertRaises(tp.PackError):
            Model(packs).load()

    def test_unreadable_files_are_refused(self):
        m = Model([pack("m", [tool("a", [stage("a1")])])])
        (m.packs_dir / "m" / "pack.json").write_text("{not json")
        with self.assertRaises(tp.PackError):
            m.load()
        with tempfile.TemporaryDirectory() as empty, self.assertRaises(tp.PackError):
            tp.load_model(pathlib.Path(empty))


class SeedFileTests(unittest.TestCase):
    def setUp(self):
        self.model = chain().load()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def seed(self, data):
        path = pathlib.Path(self.tmp.name) / "seed.json"
        path.write_text(data if isinstance(data, str) else json.dumps(data))
        return tp.load_seed(path, self.model)

    def test_a_full_seed(self):
        seed = self.seed({"fulfilled": ["a1"], "rejected": {"b1": None, "g": {"php": "7.1"}},
                          "packs": ["main"], "not_applicable": ["g1"], "runtime": {"php": "7.4"}})
        self.assertEqual(seed["fulfilled"], ["a1"])
        self.assertEqual(seed["rejected"], {"b1": None, "g": {"php": "7.1"}})
        self.assertEqual(seed["packs"], ["main"])

    def test_defaults(self):
        seed = self.seed({})
        self.assertEqual(seed, {"fulfilled": [], "rejected": {}, "packs": None, "not_applicable": [], "requested": [], "runtime": {}})

    def test_rejected_may_be_a_plain_list_and_a_role_a_tool_or_a_stage(self):
        self.assertEqual(self.seed({"rejected": ["alpha", "b", "g1"]})["rejected"], {"alpha": None, "b": None, "g1": None})

    def test_the_prerequisites_may_be_named_and_are_ignored(self):
        seed = self.seed({"fulfilled": ["git", "onboarding-setup", "a1"], "rejected": {"git": None}})
        self.assertEqual(seed["fulfilled"], ["a1"])
        self.assertEqual(seed["rejected"], {})

    def test_what_cannot_be_used_raises(self):
        bad = [
            "not json", "[]", {"surprise": 1},
            {"fulfilled": "a1"}, {"fulfilled": ["nope"]}, {"fulfilled": ["alpha"]}, {"fulfilled": ["a"]},
            {"rejected": ["nope"]}, {"rejected": 3}, {"rejected": {"b1": "later"}}, {"rejected": {"b1": {"php": "x"}}},
            {"rejected": {"b1": {"php": "7", "node": "8"}}},
            {"fulfilled": ["a1"], "rejected": ["a1"]},
            {"packs": ["nope"]}, {"packs": "main"}, {"not_applicable": ["nope"]},
            {"requested": ["nope"]}, {"requested": ["a1"]},
            {"runtime": {"php": 7}}, {"runtime": []},
        ]
        for data in bad:
            with self.subTest(data), self.assertRaises(tp.SeedError):
                self.seed(data)

    def test_cli_exits_with_2_on_a_broken_seed_or_pack(self):
        m = chain()
        repo_tmp, repo = make_repo()
        with repo_tmp, tempfile.TemporaryDirectory() as d:
            seed = pathlib.Path(d) / "seed.json"
            seed.write_text('{"fulfilled": ["nope"]}')
            script = str(_REFERENCES / "tooling_tree.py")
            run = lambda *a: subprocess.run([sys.executable, script, *a], capture_output=True, text=True)  # noqa: E731
            self.assertEqual(run("--packs", str(m.packs_dir), "--seed", str(seed), str(repo)).returncode, 2)
            (m.packs_dir / "main" / "pack.json").write_text("{")
            self.assertEqual(run("--packs", str(m.packs_dir), str(repo)).returncode, 2)

    def test_cli_prints_the_outputs(self):
        repo_tmp, repo = make_repo()
        with repo_tmp, tempfile.TemporaryDirectory() as d:
            seed = pathlib.Path(d) / "seed.json"
            seed.write_text('{"packs": ["generic"], "fulfilled": ["ci-runner"]}')
            out = subprocess.run([sys.executable, str(_REFERENCES / "tooling_tree.py"), "--seed", str(seed), str(repo)],
                                 capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            data = json.loads(out.stdout)
            self.assertEqual(data["packs"], ["generic"])
            self.assertEqual(data["tracks"]["Safety Net"]["backlog"], ["editorconfig"])


class OutputTests(unittest.TestCase):
    def test_tracks_list_nodes_in_pack_order_with_name_tool_and_search(self):
        out = chain().compute()
        self.assertEqual([n["node"] for n in out["tracks"]["Safety Net"]["nodes"]], ["a1", "a2", "b1"])
        self.assertEqual(out["tracks"]["Guardrails"]["nodes"][0],
                         {"node": "g1", "name": "G1", "tool": "uses", "search": ["G1", "uses"], "on_request": False})

    def test_search_holds_the_tool_once_and_none_for_a_convention(self):
        m = Model([pack("m", [tool("a", [stage("a1")], uses="A1"), tool("b", [stage("b1")], uses=None, roles=["beta"])])])
        nodes = {n["node"]: n for n in m.compute()["tracks"]["Safety Net"]["nodes"]}
        self.assertEqual(nodes["a1"]["search"], ["A1"])
        self.assertEqual(nodes["b1"]["tool"], None)
        self.assertEqual(nodes["b1"]["search"], ["B1"])

    def test_nothing_decided_means_everything_is_in_the_backlog(self):
        out = chain().compute()
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["a1", "a2", "b1"])
        self.assertEqual(out["tracks"]["Guardrails"]["backlog"], ["g1"])
        self.assertFalse(out["safety_net_fulfilled"])

    def test_the_tools_are_listed_with_their_names_and_whether_they_are_out(self):
        m = Model([pack("m", [
            tool("p", [stage("p1")], roles=["alpha"]),
            tool("q", [stage("q1")], roles=["alpha"], status="recognized"),
        ])])
        tools = {t["tool"]: t for t in m.compute({"fulfilled": ["q1"]})["tools"]}
        self.assertEqual(tools["q"], {"tool": "q", "name": "Q", "roles": ["alpha"], "status": "recognized", "pack": "m", "out": False})
        self.assertTrue(tools["p"]["out"])

    def test_workable_is_the_backlog_without_what_waits(self):
        out = chain().compute({"fulfilled": ["a1"]})
        self.assertEqual(out["tracks"]["Safety Net"]["workable"], ["a2"])
        self.assertEqual(out["tracks"]["Guardrails"]["workable"], [])
        self.assertEqual(chain().compute(onboarded=False)["tracks"]["Safety Net"]["workable"], [])

    def test_the_tree_lists_every_stage_with_its_edges(self):
        stages = {s["stage"]: s for s in chain().compute()["tree"]["stages"]}
        self.assertEqual(stages["a2"]["requires"], ["a1"])
        self.assertEqual(stages["g1"]["track"], "Guardrails")
        self.assertEqual(stages["b1"]["roles"], ["beta"])

    def test_without_the_operations_section_nothing_can_be_worked(self):
        out = chain().compute(onboarded=False)
        self.assertFalse(out["prerequisites"]["onboarding-setup"])
        self.assertTrue(all("onboarding-setup" in w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]))
        self.assertEqual({w["node"] for w in out["tracks"]["Safety Net"]["withheld"]}, {"a1", "a2", "b1"})

    def test_the_prerequisites_are_never_in_a_track(self):
        out = chain().compute()
        listed = {n["node"] for t in out["tracks"].values() for n in t["nodes"]}
        self.assertFalse(listed & {"git", "onboarding-setup"})


class RequiresTests(unittest.TestCase):
    def test_a_stage_waits_for_its_required_parent(self):
        out = chain().compute()
        reasons = {w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}
        self.assertNotIn("a1", reasons)
        self.assertEqual(reasons["a2"], "blocked by required parent a1")
        out = chain().compute({"fulfilled": ["a1"]})
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["a2", "b1"])
        self.assertEqual([w["node"] for w in out["tracks"]["Safety Net"]["withheld"]], ["b1"])

    def test_a_rejected_parent_closes_the_child_and_everything_below(self):
        out = chain().compute({"rejected": {"a1": None}})
        self.assertEqual(out["closed_by_rejection"], ["a2", "b1", "g1"])
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], [])
        reasons = {w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["a2"], "closed — a1 was declined")
        self.assertEqual(reasons["b1"], "closed — a1 was declined")
        self.assertTrue(out["safety_net_fulfilled"])

    def test_a_rejected_stage_is_neither_in_the_backlog_nor_withheld_nor_closed(self):
        out = chain().compute({"rejected": {"b1": None}})
        self.assertNotIn("b1", out["tracks"]["Safety Net"]["backlog"])
        self.assertNotIn("b1", [w["node"] for w in out["tracks"]["Safety Net"]["withheld"]])
        self.assertNotIn("b1", out["closed_by_rejection"])

    def test_an_any_of_group_needs_one_member_and_closes_when_all_are_gone(self):
        m = Model([pack("m", [
            tool("a", [stage("a1")], roles=["alpha"]),
            tool("b", [stage("b1")], roles=["beta"]),
            tool("c", [stage("c1", requires=[["a1", "b1"]])], roles=["gamma"]),
        ])])
        waiting = {w["node"]: w["reason"] for w in m.compute()["tracks"]["Safety Net"]["withheld"]}
        self.assertIn("none of the alternatives fulfilled: a1, b1", waiting["c1"])
        self.assertNotIn("c1", [w["node"] for w in m.compute({"fulfilled": ["b1"]})["tracks"]["Safety Net"]["withheld"]])
        self.assertNotIn("c1", m.compute({"rejected": {"a1": None}})["closed_by_rejection"])
        self.assertIn("c1", m.compute({"rejected": {"a1": None, "b1": None}})["closed_by_rejection"])

    def test_an_any_of_group_with_a_recognized_member_closes_once_the_other_is_rejected(self):
        m = Model([pack("m", [
            tool("a", [stage("a1")], roles=["alpha"]),
            tool("r", [stage("r1")], roles=["beta"], status="recognized"),
            tool("c", [stage("c1", requires=[["a1", "r1"]])], roles=["gamma"]),
        ])])
        self.assertIn("c1", m.compute({"rejected": {"a1": None}})["closed_by_rejection"])
        self.assertNotIn("c1", m.compute({"rejected": {"a1": None}, "fulfilled": ["r1"]})["closed_by_rejection"])
        self.assertNotIn("c1", m.compute()["closed_by_rejection"])

    def test_a_diamond_closes_once(self):
        m = Model([pack("m", [
            tool("a", [stage("a1")], roles=["alpha"]),
            tool("b", [stage("b1", requires=["a1"])], roles=["beta"]),
            tool("c", [stage("c1", requires=["a1"])], roles=["gamma"]),
            tool("d", [stage("d1", requires=["b1", "c1"])], roles=["delta"]),
        ])])
        self.assertEqual(m.compute({"rejected": {"a1": None}})["closed_by_rejection"], ["b1", "c1", "d1"])

    def test_a_parent_in_a_pack_that_does_not_apply_closes_the_child(self):
        m = Model([
            pack("generic", [tool("g", [stage("g1")], roles=["alpha"])]),
            pack("extra", [tool("x", [stage("x1", requires=["g1"])], roles=["beta"])]),
            pack("later", [tool("y", [stage("y1", requires=["x1"])], roles=["gamma"])]),
        ])
        out = m.compute({"packs": ["generic", "later"]})
        self.assertEqual(out["closed_by_rejection"], ["y1"])


class GuardrailsTests(unittest.TestCase):
    def test_guardrails_wait_for_the_safety_net(self):
        out = chain().compute({"fulfilled": ["a1"]})
        self.assertEqual(out["tracks"]["Guardrails"]["withheld"], [{"node": "g1", "reason": "waiting on the Safety Net"}])
        self.assertFalse(out["safety_net_fulfilled"])

    def test_the_safety_net_is_fulfilled_once_every_stage_is_decided(self):
        out = chain().compute({"fulfilled": ["a1", "a2"], "rejected": {"b1": None}})
        self.assertTrue(out["safety_net_fulfilled"])
        self.assertTrue(out["tracks"]["Safety Net"]["fulfilled"])
        self.assertEqual(out["tracks"]["Guardrails"]["withheld"], [])

    def test_a_stage_closed_by_a_rejection_counts_as_decided(self):
        self.assertTrue(chain().compute({"rejected": {"a1": None}})["safety_net_fulfilled"])

    def test_a_state_handed_in_for_the_computed_state_does_not_exist(self):
        with self.assertRaises(tp.SeedError), tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "s.json"
            path.write_text('{"fulfilled": ["structural-scan"]}')
            tp.load_seed(path, chain().load())


class WaitsForTests(unittest.TestCase):
    def model(self):
        return Model([pack("m", [
            tool("a", [stage("a1")], roles=["alpha"]),
            tool("b", [stage("b1", waits_for=["a1"])], roles=["beta"]),
        ])])

    def test_a_stage_waits_until_its_predecessor_is_decided(self):
        out = self.model().compute()
        self.assertEqual(out["tracks"]["Safety Net"]["withheld"], [{"node": "b1", "reason": "waiting on: a1"}])

    def test_fulfilled_releases_it(self):
        self.assertEqual(self.model().compute({"fulfilled": ["a1"]})["tracks"]["Safety Net"]["withheld"], [])

    def test_rejected_releases_it(self):
        out = self.model().compute({"rejected": {"a1": None}})
        self.assertEqual(out["tracks"]["Safety Net"]["withheld"], [])
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["b1"])

    def test_a_predecessor_closed_by_a_rejection_releases_it(self):
        m = Model([pack("m", [
            tool("p", [stage("p1")], roles=["alpha"]),
            tool("a", [stage("a1", requires=["p1"])], roles=["beta"]),
            tool("b", [stage("b1", waits_for=["a1"])], roles=["gamma"]),
        ])])
        self.assertEqual([w["node"] for w in m.compute({"rejected": {"p1": None}})["tracks"]["Safety Net"]["withheld"]], ["a1"])
        self.assertNotIn("b1", [w["node"] for w in m.compute({"rejected": {"p1": None}})["tracks"]["Safety Net"]["withheld"]])

    def test_it_waits_on_every_predecessor(self):
        m = Model([pack("m", [
            tool("a", [stage("a1")], roles=["alpha"]),
            tool("b", [stage("b1")], roles=["beta"]),
            tool("c", [stage("c1", waits_for=["a1", "b1"])], roles=["gamma"]),
        ])])
        out = m.compute({"fulfilled": ["a1"]})
        self.assertEqual([w for w in out["tracks"]["Safety Net"]["withheld"] if w["node"] == "c1"][0]["reason"], "waiting on: b1")


class WaitsForARoleTests(unittest.TestCase):
    def model(self):
        """Role alpha: tool p (recommended) or tool q (recognized). s waits for the Role."""
        return Model([pack("m", [
            tool("p", [stage("p1")], roles=["alpha"]),
            tool("q", [stage("q1")], roles=["alpha"], status="recognized"),
            tool("s", [stage("s1", waits_for=["alpha"])], roles=["beta"]),
        ])])

    def withheld(self, seed=None):
        return self.model().compute(seed)["tracks"]["Safety Net"]["withheld"]

    def test_it_waits_until_the_role_is_decided(self):
        self.assertEqual(self.withheld(), [{"node": "s1", "reason": "waiting on: alpha"}])

    def test_whichever_tool_fills_the_role_releases_it(self):
        self.assertEqual(self.withheld({"fulfilled": ["p1"]}), [])
        self.assertEqual(self.withheld({"fulfilled": ["q1"]}), [])

    def test_a_rejected_tool_with_no_other_left_to_fill_it_releases_it(self):
        self.assertEqual(self.withheld({"rejected": {"p": None}}), [])

    def test_a_rejected_role_releases_it(self):
        out = self.model().compute({"rejected": {"alpha": None}})
        self.assertEqual(out["tracks"]["Safety Net"]["withheld"], [])
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["s1"])

    def test_only_tools_of_its_own_scope_count(self):
        m = Model([
            pack("m", [
                tool("p", [stage("p1")], roles=["alpha"]),
                tool("s", [stage("s1", waits_for=["alpha"])], roles=["beta"]),
            ], scope="m"),
            pack("n", [tool("o", [stage("o1")], roles=["alpha"])], scope="n"),
        ])
        withheld = m.compute({"fulfilled": ["o1"]})["tracks"]["Safety Net"]["withheld"]
        self.assertEqual(withheld, [{"node": "s1", "reason": "waiting on: alpha"}])


class RolesAndToolsTests(unittest.TestCase):
    def model(self):
        """Role alpha: tool p (recommended, two stages) or tool q (recognized). rr requires the Role."""
        return Model([pack("m", [
            tool("p", [stage("p1"), stage("p2", requires=["p1"])], roles=["alpha"]),
            tool("q", [stage("q1")], roles=["alpha"], status="recognized"),
            tool("r", [stage("rr", requires=["alpha"])], roles=["beta"]),
        ])])

    def test_a_recognized_tool_is_never_proposed(self):
        out = self.model().compute()
        self.assertEqual([n["node"] for n in out["tracks"]["Safety Net"]["nodes"]], ["p1", "p2", "rr"])
        self.assertNotIn("q1", out["tracks"]["Safety Net"]["backlog"])

    def test_a_role_requirement_waits_until_a_tool_fills_the_role(self):
        reasons = {w["node"]: w["reason"] for w in self.model().compute()["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["rr"], "blocked — no Tool fills the Role alpha")
        out = self.model().compute({"fulfilled": ["p1"]})
        self.assertIn("rr", out["tracks"]["Safety Net"]["backlog"])
        self.assertNotIn("rr", [w["node"] for w in out["tracks"]["Safety Net"]["withheld"]])

    def test_a_recognized_tool_that_is_there_fills_the_role_and_takes_the_other_tools_place(self):
        out = self.model().compute({"fulfilled": ["q1"]})
        self.assertEqual({r["role"]: r["filled_by"] for r in out["roles"]}["alpha"], "q")
        self.assertEqual([n["node"] for n in out["tracks"]["Safety Net"]["nodes"]], ["rr"])
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["rr"])
        self.assertEqual(out["tracks"]["Safety Net"]["withheld"], [])
        self.assertTrue(self.model().compute({"fulfilled": ["q1", "rr"]})["safety_net_fulfilled"])

    def test_when_both_are_there_the_recommended_tool_stays(self):
        out = self.model().compute({"fulfilled": ["p1", "q1"]})
        self.assertEqual({r["role"]: r["filled_by"] for r in out["roles"]}["alpha"], "p")
        self.assertIn("p2", out["tracks"]["Safety Net"]["backlog"])

    def test_a_tool_that_took_its_place_does_not_hold_the_waits_for_of_others(self):
        m = Model([pack("m", [
            tool("p", [stage("p1")], roles=["alpha"]),
            tool("q", [stage("q1")], roles=["alpha"], status="recognized"),
            tool("s", [stage("s1", waits_for=["p1"])], roles=["beta"]),
        ])])
        self.assertEqual(m.compute({"fulfilled": ["q1"]})["tracks"]["Safety Net"]["withheld"], [])
        self.assertEqual(m.compute()["tracks"]["Safety Net"]["withheld"], [{"node": "s1", "reason": "waiting on: p1"}])

    def test_rejecting_a_tool_closes_its_stages_and_not_the_other_tools_of_the_role(self):
        m = Model([pack("m", [
            tool("p", [stage("p1")], roles=["alpha"]),
            tool("s", [stage("s1")], roles=["alpha"]),
            tool("r", [stage("rr", requires=["alpha"])], roles=["beta"]),
        ])])
        out = m.compute({"rejected": {"p": None}})
        self.assertEqual(out["closed_by_rejection"], ["p1"])
        self.assertNotIn("p1", out["tracks"]["Safety Net"]["backlog"])
        self.assertNotIn("p1", [w["node"] for w in out["tracks"]["Safety Net"]["withheld"]])
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["s1", "rr"])
        self.assertEqual({r["role"]: r["filled_by"] for r in out["roles"]}["alpha"], None)

    def test_rejecting_a_role_closes_its_tools_and_whatever_requires_it(self):
        out = self.model().compute({"rejected": {"alpha": None}})
        self.assertEqual(out["closed_by_rejection"], ["p1", "p2", "q1", "rr"])
        self.assertEqual({w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}["rr"], "closed — alpha was declined")

    def test_a_role_nothing_can_fill_any_more_closes_what_requires_it(self):
        out = self.model().compute({"rejected": {"p": None}})
        self.assertIn("rr", out["closed_by_rejection"])
        self.assertEqual({w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}["rr"],
                         "closed — no Tool can fill the Role alpha any more")

    def test_a_role_with_only_a_recognized_tool_that_is_missing_closes_nothing_without_a_rejection(self):
        m = Model([pack("m", [
            tool("q", [stage("q1")], roles=["alpha"], status="recognized"),
            tool("r", [stage("rr", requires=["alpha"])], roles=["beta"]),
        ])])
        self.assertEqual(m.compute()["closed_by_rejection"], [])

    def test_a_single_stage_tool_rejected_by_its_shared_slug_is_one_rejection(self):
        m = Model([pack("m", [tool("b1", [stage("b1")])])])
        self.assertEqual(m.compute({"rejected": {"b1": None}})["tracks"]["Safety Net"]["backlog"], [])


class HorizonTests(unittest.TestCase):
    """A Stage more than two levels of unfulfilled blockers deep is beyond the horizon: no ticket is filed for it yet."""

    def beyond(self, model, seed=None, track="Safety Net"):
        return model.compute(seed)["tracks"][track]["beyond_horizon"]

    def straight(self):
        return Model([pack("m", [
            tool("s", [stage("s1"), stage("s2", requires=["s1"]), stage("s3", requires=["s2"]), stage("s4", requires=["s3"])]),
        ])])

    def test_a_chain_is_cut_after_two_levels(self):
        self.assertEqual(self.beyond(self.straight()), [
            {"node": "s3", "level": 3, "behind": "s2"},
            {"node": "s4", "level": 4, "behind": "s3"},
        ])

    def test_a_fulfilled_stage_moves_the_horizon(self):
        self.assertEqual(self.beyond(self.straight(), {"fulfilled": ["s1"]}), [{"node": "s4", "level": 3, "behind": "s3"}])
        self.assertEqual(self.beyond(self.straight(), {"fulfilled": ["s1", "s2"]}), [])

    def test_the_backlog_still_holds_what_lies_beyond(self):
        out = self.straight().compute()
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["s1", "s2", "s3", "s4"])
        self.assertFalse(out["tracks"]["Safety Net"]["fulfilled"])

    def test_waits_for_counts_as_a_level(self):
        m = Model([pack("m", [
            tool("a", [stage("a1")], roles=["alpha"]),
            tool("b", [stage("b1", waits_for=["a1"])], roles=["beta"]),
            tool("c", [stage("c1", waits_for=["b1"])], roles=["gamma"]),
        ])])
        self.assertEqual(self.beyond(m), [{"node": "c1", "level": 3, "behind": "b1"}])
        self.assertEqual(self.beyond(m, {"rejected": {"a1": None}}), [])

    def test_an_any_of_group_counts_its_nearest_member(self):
        m = Model([pack("m", [
            tool("p", [stage("p1"), stage("p2", requires=["p1"])], roles=["alpha"]),
            tool("q", [stage("q1")], roles=["beta"]),
            tool("x", [stage("x1", requires=[["p2", "q1"]]), stage("x2", requires=["x1"])], roles=["gamma"]),
        ])])
        self.assertEqual(self.beyond(m), [{"node": "x2", "level": 3, "behind": "x1"}])

    def test_a_required_role_counts_through_the_first_stage_of_a_tool_that_can_fill_it(self):
        m = Model([pack("m", [
            tool("p", [stage("p1"), stage("p2", requires=["p1"])], roles=["alpha"]),
            tool("q", [stage("q1")], roles=["alpha"], status="recognized"),
            tool("r", [stage("r1", requires=["alpha"]), stage("r2", requires=["r1"])], roles=["beta"]),
        ])])
        self.assertEqual(self.beyond(m), [{"node": "r2", "level": 3, "behind": "r1"}])
        self.assertEqual(self.beyond(m, {"fulfilled": ["q1"]}), [])

    def test_levels_are_counted_across_tracks(self):
        m = Model([pack("m", [
            tool("s", [stage("s1"), stage("s2", requires=["s1"])], roles=["alpha"]),
            tool("g", [stage("g1", track="Guardrails", requires=["s2"])], roles=["beta"]),
        ])])
        self.assertEqual(self.beyond(m, track="Guardrails"), [{"node": "g1", "level": 3, "behind": "s2"}])

    def test_without_a_seed_nothing_is_beyond(self):
        model = self.straight().load()
        repo_tmp, repo = make_repo()
        with repo_tmp:
            out = tp.compute(repo, model)
        self.assertNotIn("beyond_horizon", out["tracks"]["Safety Net"])

    def test_the_suites_phpstan_levels_stop_two_levels_ahead(self):
        model = tp.load_model()
        safety_net = [s for s in model["stage_order"] if model["stages"][s]["track"] == "Safety Net"]
        levels = [f"phpstan-level-{n}" for n in range(0, 6)]
        repo_tmp, repo = make_repo()
        with repo_tmp:
            out = tp.compute(repo, model, {
                "fulfilled": sorted(set(safety_net) | set(levels)), "rejected": {}, "packs": ["generic", "php"],
                "not_applicable": [], "requested": [], "runtime": {"php": "8.2"},
            })
        beyond = {b["node"]: b for b in out["tracks"]["Guardrails"]["beyond_horizon"]}
        self.assertNotIn("phpstan-level-6", beyond)
        self.assertNotIn("phpstan-level-7", beyond)
        self.assertEqual(beyond["phpstan-level-8"], {"node": "phpstan-level-8", "level": 3, "behind": "phpstan-level-7"})
        self.assertIn("phpstan-level-10", beyond)


class OnRequestTests(unittest.TestCase):
    def model(self):
        """Role alpha: tool p (recommended) or tool o (on request). Guardrails: tool m on request, which
        waits for nothing; tool w waits for m; tool s in the Safety Net on request."""
        return Model([pack("m", [
            tool("p", [stage("p1")], roles=["alpha"]),
            tool("o", [stage("o1")], roles=["alpha"], status="on-request"),
            tool("s", [stage("s1")], roles=["delta"], status="on-request"),
            tool("m", [stage("m1", track="Guardrails"), stage("m2", track="Guardrails", requires=["m1"])],
                 roles=["beta"], status="on-request"),
            tool("w", [stage("w1", track="Guardrails", waits_for=["m1"])], roles=["gamma"]),
        ])])

    def test_a_stage_nobody_asked_for_is_listed_but_not_in_the_backlog(self):
        out = self.model().compute({"fulfilled": ["p1"]})
        nodes = {n["node"]: n for t in out["tracks"].values() for n in t["nodes"]}
        self.assertTrue(nodes["m1"]["on_request"])
        self.assertFalse(nodes["w1"]["on_request"])
        self.assertEqual(out["tracks"]["Guardrails"]["backlog"], ["w1"])
        self.assertNotIn("m1", [w["node"] for w in out["tracks"]["Guardrails"]["withheld"]])

    def test_it_holds_neither_the_safety_net_nor_a_stage_waiting_for_it(self):
        out = self.model().compute({"fulfilled": ["p1"]})
        self.assertTrue(out["safety_net_fulfilled"])
        self.assertEqual(out["tracks"]["Guardrails"]["workable"], ["w1"])

    def test_once_asked_for_its_stages_are_ordinary_backlog_stages(self):
        out = self.model().compute({"fulfilled": ["p1"], "requested": ["m1"]})
        self.assertEqual(out["tracks"]["Guardrails"]["backlog"], ["m1", "m2", "w1"])
        self.assertEqual(out["tracks"]["Guardrails"]["workable"], ["m1"])
        reasons = {w["node"]: w["reason"] for w in out["tracks"]["Guardrails"]["withheld"]}
        self.assertEqual(reasons["w1"], "waiting on: m1")
        out = self.model().compute({"requested": ["s1"]})
        self.assertIn("s1", out["tracks"]["Safety Net"]["backlog"])
        self.assertFalse(out["safety_net_fulfilled"])

    def test_its_runtime_floor_blocks_nothing_until_it_is_asked_for(self):
        m = Model([pack("m", [tool("o", [stage("o1", track="Guardrails")], status="on-request", min_runtime={"php": "8.1"})])])
        self.assertEqual(m.compute({"runtime": {"php": "7.4"}})["runtime_blocked"], [])
        out = m.compute({"runtime": {"php": "7.4"}, "requested": ["o1"]})
        self.assertEqual([b["node"] for b in out["runtime_blocked"]], ["o1"])

    def test_present_it_fills_its_role_after_a_recommended_tool(self):
        out = self.model().compute({"fulfilled": ["o1"]})
        self.assertEqual({r["role"]: r["filled_by"] for r in out["roles"]}["alpha"], "o")
        self.assertIn("p", [t["tool"] for t in out["tools"] if t["out"]])
        out = self.model().compute({"fulfilled": ["o1", "p1"]})
        self.assertEqual({r["role"]: r["filled_by"] for r in out["roles"]}["alpha"], "p")


class AppliesWhenTests(unittest.TestCase):
    def model(self):
        return Model([
            pack("generic", [tool("g", [stage("g1")], roles=["alpha"])]),
            pack("extra", [tool("x", [stage("x1"), stage("x2", requires=["x1"], applies_when="Only sometimes.")], roles=["beta"])]),
        ])

    def test_every_pack_applies_without_a_list(self):
        self.assertEqual(self.model().compute()["packs"], ["generic", "extra"])

    def test_a_pack_that_does_not_apply_is_absent_everywhere(self):
        out = self.model().compute({"packs": ["generic"]})
        self.assertEqual(out["packs"], ["generic"])
        self.assertEqual([n["node"] for n in out["tracks"]["Safety Net"]["nodes"]], ["g1"])
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["g1"])
        self.assertTrue(self.model().compute({"packs": ["generic"], "fulfilled": ["g1"]})["safety_net_fulfilled"])

    def test_a_stage_that_does_not_apply_is_absent(self):
        out = self.model().compute({"not_applicable": ["x2"]})
        self.assertEqual(out["tracks"]["Safety Net"]["backlog"], ["g1", "x1"])
        self.assertNotIn("x2", [n["node"] for n in out["tracks"]["Safety Net"]["nodes"]])

    def test_what_requires_a_stage_that_does_not_apply_does_not_apply_either(self):
        out = chain().compute({"not_applicable": ["a1"]})
        self.assertEqual(out["closed_by_rejection"], [])
        for track in out["tracks"].values():
            self.assertEqual((track["nodes"], track["backlog"], track["withheld"]), ([], [], []))

    def test_an_any_of_group_applies_while_one_member_does(self):
        m = Model([pack("m", [
            tool("a", [stage("a1")], roles=["alpha"]),
            tool("b", [stage("b1")], roles=["beta"]),
            tool("c", [stage("c1", requires=[["a1", "b1"]])], roles=["gamma"]),
        ])])
        def nodes(not_applicable):
            return [n["node"] for n in m.compute({"not_applicable": not_applicable})["tracks"]["Safety Net"]["nodes"]]
        self.assertEqual(nodes(["a1"]), ["b1", "c1"])
        self.assertEqual(nodes(["a1", "b1"]), [])

    def test_a_stage_with_its_own_condition_is_in_the_model(self):
        self.assertEqual(self.model().load()["stages"]["x2"]["applies_when"], "Only sometimes.")


class RuntimeTests(unittest.TestCase):
    def model(self):
        return Model([pack("m", [
            tool("a", [stage("a1"), stage("a2", requires=["a1"])], roles=["alpha"], min_runtime={"php": "7.2"}),
            tool("b", [stage("b1")], roles=["beta"], min_runtime={"node": "18"}),
        ])])

    def test_a_tool_below_its_minimum_runtime_is_blocked_at_its_first_stage(self):
        out = self.model().compute({"runtime": {"php": "7.0"}})
        self.assertEqual(out["runtime_blocked"], [{"node": "a1", "reason": "php runtime 7.0 is below a1's minimum php >= 7.2"}])
        reasons = {w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["a1"], out["runtime_blocked"][0]["reason"])
        self.assertEqual(reasons["a2"], "blocked by required parent a1")
        self.assertNotIn("b1", reasons)

    def test_the_minimum_itself_and_above_are_not_blocked(self):
        for version in ("7.2", "7.2.0", "8.1", "^8.0", ">=7.4"):
            self.assertEqual(self.model().compute({"runtime": {"php": version}})["runtime_blocked"], [], version)

    def test_versions_are_compared_by_numbers_not_by_text(self):
        m = Model([pack("m", [tool("a", [stage("a1")], min_runtime={"php": "8.10"})])])
        self.assertEqual(len(m.compute({"runtime": {"php": "8.9"}})["runtime_blocked"]), 1)
        self.assertEqual(m.compute({"runtime": {"php": "8.10.1"}})["runtime_blocked"], [])

    def test_a_version_it_cannot_read_blocks_nothing(self):
        for version in ("latest", "", "bookworm"):
            self.assertEqual(self.model().compute({"runtime": {"php": version}})["runtime_blocked"], [], version)

    def test_no_runtime_handed_in_blocks_nothing(self):
        self.assertEqual(self.model().compute()["runtime_blocked"], [])
        self.assertEqual(self.model().compute({"runtime": {"node": "20"}})["runtime_blocked"], [])

    def test_another_runtime_is_compared_on_its_own(self):
        out = self.model().compute({"runtime": {"php": "8.2", "node": "16"}})
        self.assertEqual([b["node"] for b in out["runtime_blocked"]], ["b1"])

    def test_a_blocked_stage_that_was_rejected_is_still_listed(self):
        out = self.model().compute({"runtime": {"php": "7.0"}, "rejected": {"a1": {"php": "8.1"}}})
        self.assertEqual([b["node"] for b in out["runtime_blocked"]], ["a1"])

    def test_a_pack_that_does_not_apply_is_not_checked(self):
        m = Model([
            pack("generic", [tool("g", [stage("g1")], roles=["alpha"])]),
            pack("php", [tool("a", [stage("a1")], roles=["beta"], min_runtime={"php": "7.2"})]),
        ])
        self.assertEqual(m.compute({"packs": ["generic"], "runtime": {"php": "5.6"}})["runtime_blocked"], [])


class ReversalTests(unittest.TestCase):
    def model(self):
        return Model([pack("m", [
            tool("a", [stage("a1")], roles=["alpha"]),
            tool("b", [stage("b1")], roles=["beta"]),
        ])])

    def test_a_rejection_whose_blocker_the_runtime_now_meets_is_reported(self):
        out = self.model().compute({"rejected": {"a1": {"php": "7.4"}, "b1": {"php": "8.1"}}, "runtime": {"php": "8.0"}})
        self.assertEqual([r["node"] for r in out["reversals"]], ["a1"])
        self.assertIn("8.0", out["reversals"][0]["reason"])

    def test_a_rejection_without_a_blocker_is_never_reported(self):
        self.assertEqual(self.model().compute({"rejected": {"a1": None}, "runtime": {"php": "9.0"}})["reversals"], [])

    def test_no_runtime_means_no_reversal(self):
        self.assertEqual(self.model().compute({"rejected": {"a1": {"php": "7.4"}}})["reversals"], [])

    def test_a_blocker_may_name_another_runtime(self):
        out = self.model().compute({"rejected": {"a1": {"node": "20"}}, "runtime": {"node": "22", "php": "5.6"}})
        self.assertEqual([r["node"] for r in out["reversals"]], ["a1"])

    def test_a_rejected_role_or_tool_can_be_reversed_too(self):
        out = self.model().compute({"rejected": {"alpha": {"php": "7.4"}, "b": {"php": "7.4"}}, "runtime": {"php": "8.0"}})
        self.assertEqual([r["node"] for r in out["reversals"]], ["alpha", "b"])


class SuiteDataTests(unittest.TestCase):
    """The suite's own Packs, computed with a seed a run would hand in."""

    @classmethod
    def setUpClass(cls):
        cls.model = tp.load_model()

    def compute(self, seed):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            full = {"fulfilled": [], "rejected": {}, "packs": None, "not_applicable": [], "requested": [], "runtime": {}}
            full.update(seed)
            return tp.compute(repo, self.model, full)

    def test_the_tracks_hold_the_stages_a_ticket_is_filed_for(self):
        out = self.compute({})
        self.assertEqual(len(out["tracks"]["Safety Net"]["nodes"]), 21)
        self.assertEqual(len(out["tracks"]["Guardrails"]["nodes"]), 35)
        listed = {n["node"] for t in out["tracks"].values() for n in t["nodes"]}
        self.assertNotIn("psalm", listed)

    def test_names_come_from_the_pack(self):
        nodes = {n["node"]: n for t in self.compute({})["tracks"].values() for n in t["nodes"]}
        self.assertEqual(nodes["phpstan-level-3"]["name"], "PHPStan Level 3")
        self.assertEqual(nodes["editorconfig"]["name"], ".editorconfig")
        self.assertEqual(nodes["psr-4"]["tool"], None)

    def test_a_rejected_composer_closes_the_php_pack(self):
        out = self.compute({"rejected": {"composer": None}})
        for slug in ("psr-4", "php-cs-fixer-adoption", "php-cs-fixer-rollout", "phpunit", "phpstan-level-0", "rector-type-coverage", "phpmd-adoption", "phpmd-rollout"):
            self.assertIn(slug, out["closed_by_rejection"], slug)
        self.assertNotIn("ci-runner", out["closed_by_rejection"])

    def test_without_the_php_pack_the_safety_net_needs_only_the_generic_stages(self):
        out = self.compute({"packs": ["generic"], "fulfilled": ["ci-runner", "editorconfig"]})
        self.assertTrue(out["safety_net_fulfilled"])
        self.assertEqual([w["node"] for w in out["tracks"]["Guardrails"]["withheld"]], [])
        self.assertEqual(out["tracks"]["Guardrails"]["backlog"], [])

    def test_psalm_takes_the_place_of_phpstan(self):
        out = self.compute({"fulfilled": ["composer", "psalm"]})
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
        self.assertEqual(filled[("static-analysis", "php")], "psalm")
        listed = {n["node"] for t in out["tracks"].values() for n in t["nodes"]}
        self.assertFalse({s for s in listed if s.startswith("phpstan-")})
        self.assertIn("rector-php-set", out["tracks"]["Safety Net"]["backlog"])
        reasons = {w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["rector-php-set"], "waiting on: code-style")
        self.assertNotIn("psalm-taint-analysis", out["tracks"]["Safety Net"]["backlog"])
        self.assertIn("psalm-taint-analysis", {n["node"] for n in out["tracks"]["Guardrails"]["nodes"]})

    def test_pint_ecs_and_phpcs_take_the_place_of_php_cs_fixer(self):
        for tool in ("pint", "ecs", "phpcs"):
            out = self.compute({"fulfilled": ["composer", "phpstan-level-0", tool]})
            filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
            self.assertEqual(filled[("code-style", "php")], tool)
            safety_net = out["tracks"]["Safety Net"]
            self.assertNotIn("php-cs-fixer-adoption", {n["node"] for n in safety_net["nodes"]})
            self.assertNotIn(tool, {n["node"] for n in safety_net["nodes"]})
            self.assertIn("rector-php-set", safety_net["workable"])

    def test_the_php_cs_fixer_rollout_holds_up_neither_rector_nor_the_safety_net(self):
        stages = self.model["stages"]
        self.assertEqual(stages["php-cs-fixer-rollout"]["track"], "Guardrails")
        self.assertEqual(stages["php-cs-fixer-rollout"]["requires"], ["php-cs-fixer-adoption"])
        rector = [s for s in stages.values() if s["tool"] == "rector"]
        self.assertTrue(rector)
        for stage in rector:
            self.assertNotIn("php-cs-fixer-rollout", stage["waits_for"], stage)
            self.assertIn("code-style", stage["waits_for"], stage)
        out = self.compute({"fulfilled": ["composer", "phpstan-level-0", "php-cs-fixer-adoption"]})
        self.assertIn("rector-php-set", out["tracks"]["Safety Net"]["workable"])

    def test_the_phpmd_rollout_follows_the_adoption(self):
        stages = self.model["stages"]
        self.assertEqual(stages["phpmd-adoption"]["name"], "PHPMD")
        self.assertEqual(stages["phpmd-rollout"]["track"], "Guardrails")
        self.assertEqual(stages["phpmd-rollout"]["requires"], ["phpmd-adoption"])
        base = ["composer", "phpstan-level-0", "phpstan-level-1", "phpstan-level-2", "phpstan-level-3", "phpstan-level-4", "phpstan-level-5"]
        out = self.compute({"fulfilled": base + ["phpmd-adoption"]})
        self.assertIn("phpmd-rollout", out["tracks"]["Guardrails"]["backlog"])
        out = self.compute({"rejected": {"phpmd": None}})
        self.assertIn("phpmd-adoption", out["closed_by_rejection"])
        self.assertIn("phpmd-rollout", out["closed_by_rejection"])

    def test_phpstan_is_proposed_when_the_role_is_empty(self):
        out = self.compute({"fulfilled": ["composer"]})
        self.assertIn("phpstan-level-0", out["tracks"]["Safety Net"]["backlog"])
        self.assertEqual({w["node"] for w in out["tracks"]["Safety Net"]["withheld"] if w["node"] == "phpstan-level-0"}, set())

    def test_rector_waits_for_static_analysis_and_for_the_code_style_decision(self):
        reasons = {w["node"]: w["reason"] for w in self.compute({"fulfilled": ["composer"]})["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["rector-php-set"], "blocked — no Tool fills the Role static-analysis")
        reasons = {w["node"]: w["reason"] for w in self.compute({"fulfilled": ["composer", "phpstan-level-0"]})["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["rector-php-set"], "waiting on: code-style")

    def test_the_phpstan_levels_are_a_chain(self):
        stages = self.model["stages"]
        for n in range(1, 11):
            self.assertEqual(stages[f"phpstan-level-{n}"]["requires"], [f"phpstan-level-{n - 1}"])
        self.assertEqual(stages["phpstan-level-5"]["track"], "Safety Net")
        self.assertEqual(stages["phpstan-level-6"]["track"], "Guardrails")

    def test_phpstan_levels_4_and_5_wait_for_the_rector_sets_that_shrink_their_baselines(self):
        stages = self.model["stages"]
        self.assertEqual(stages["phpstan-level-4"]["waits_for"], ["rector-dead-code"])
        self.assertEqual(stages["phpstan-level-5"]["waits_for"], ["rector-type-coverage"])
        chain = ["composer", "php-cs-fixer-adoption", "phpstan-level-0", "phpstan-level-1", "phpstan-level-2", "phpstan-level-3"]
        reasons = {w["node"]: w["reason"] for w in self.compute({"fulfilled": chain})["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["phpstan-level-4"], "waiting on: rector-dead-code")
        out = self.compute({"fulfilled": chain, "rejected": {"rector-dead-code": None}})
        self.assertIn("phpstan-level-4", out["tracks"]["Safety Net"]["workable"])
        out = self.compute({"fulfilled": chain + ["phpstan-level-4", "rector-php-set", "rector-dead-code", "rector-code-quality"]})
        reasons = {w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["phpstan-level-5"], "waiting on: rector-type-coverage")
        out = self.compute({"fulfilled": chain + ["phpstan-level-4"], "rejected": {"rector": None}})
        self.assertIn("phpstan-level-5", out["tracks"]["Safety Net"]["workable"])

    def test_the_rector_phpunit_set_is_a_guardrails_stage(self):
        self.assertEqual(self.model["stages"]["rector-phpunit-set"]["track"], "Guardrails")

    def test_the_bc_check_stands_before_type_coverage_and_only_for_a_semver_promise(self):
        self.assertEqual(self.model["stages"]["roave-bc-check"]["track"], "Safety Net")
        self.assertIn("applies_when", self.model["stages"]["roave-bc-check"])
        self.assertIn("roave-bc-check", self.model["stages"]["rector-type-coverage"]["waits_for"])
        ready = {"fulfilled": ["composer", "rector-dead-code", "rector-code-quality", "php-cs-fixer-adoption",
                               "phpstan-level-0", "phpstan-level-1", "phpstan-level-2", "phpstan-level-3",
                               "rector-php-set", "ci-runner"]}
        reasons = {w["node"]: w["reason"] for w in self.compute(ready)["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["rector-type-coverage"], "waiting on: roave-bc-check")
        out = self.compute({**ready, "not_applicable": ["roave-bc-check"]})
        self.assertIn("rector-type-coverage", out["tracks"]["Safety Net"]["workable"])

    def test_mutation_testing_is_recommended_and_pest_takes_its_place(self):
        self.assertEqual(self.model["tools"]["infection"]["status"], "recommended")
        self.assertEqual(self.model["stages"]["infection"]["requires"], ["test-coverage-metadata-required"])
        self.assertEqual(self.model["stages"]["infection"]["waits_for"], [])
        self.assertIsNone(self.model["roles"]["mutation-testing"]["signal"])
        out = self.compute({"fulfilled": ["pest-mutate"]})
        self.assertEqual({r["role"]: r["filled_by"] for r in out["roles"]}["mutation-testing"], "pest-mutate")
        self.assertIn("infection", [t["tool"] for t in out["tools"] if t["out"]])

    def test_infection_comes_before_the_coverage_it_helps_reach(self):
        safety_net = [s for s in self.model["stages"] if self.model["stages"][s]["track"] == "Safety Net"]
        out = self.compute({"fulfilled": safety_net + ["test-coverage-floor", "test-coverage-metadata-required"]})
        backlog = out["tracks"]["Guardrails"]["backlog"]
        self.assertLess(backlog.index("infection"), backlog.index("test-coverage-complete"))

    def test_small_tests_come_after_full_coverage_and_not_after_the_strict_stage(self):
        stage = self.model["stages"]["test-coverage-small"]
        self.assertEqual(stage["requires"], ["test-coverage-complete"])
        self.assertEqual(stage["track"], "Guardrails")
        self.assertEqual(self.model["tools"]["code-coverage"]["status"], "recommended")
        safety_net = [s for s in self.model["stages"] if self.model["stages"][s]["track"] == "Safety Net"]
        done = ["test-coverage-floor", "test-coverage-metadata-required", "test-coverage-complete"]
        out = self.compute({"fulfilled": safety_net + done, "not_applicable": ["test-coverage-metadata-strict"]})
        self.assertIn("test-coverage-small", out["tracks"]["Guardrails"]["backlog"])

    def test_level_1_waits_for_phpstan_phpunit_which_needs_phpunit(self):
        stages = self.model["stages"]
        self.assertEqual(stages["phpstan-phpunit"]["requires"], ["phpstan-level-0", "phpunit"])
        self.assertEqual(stages["phpstan-level-1"]["waits_for"], ["phpstan-phpunit"])
        self.assertEqual(stages["phpstan-tests"]["track"], "Guardrails")
        self.assertEqual(stages["phpstan-tests"]["requires"], ["phpstan-level-6"])
        self.assertEqual(stages["phpstan-level-6"]["waits_for"], [])
        base = ["composer", "php-cs-fixer-adoption", "phpstan-level-0"]
        out = self.compute({"fulfilled": base})
        reasons = {w["node"]: w["reason"] for w in out["tracks"]["Safety Net"]["withheld"]}
        self.assertEqual(reasons["phpstan-level-1"], "waiting on: phpstan-phpunit")
        out = self.compute({"fulfilled": base, "rejected": {"phpstan-phpunit": None}})
        self.assertIn("phpstan-level-1", out["tracks"]["Safety Net"]["workable"])

    def test_the_strict_rules_start_at_level_5_and_roll_out_in_guardrails(self):
        stages = self.model["stages"]
        self.assertEqual(stages["phpstan-strict-rules-adoption"]["requires"], ["phpstan-level-5"])
        self.assertEqual(stages["phpstan-strict-rules-adoption"]["track"], "Guardrails")
        self.assertEqual(stages["phpstan-strict-rules-rollout"]["requires"], ["phpstan-strict-rules-adoption"])
        self.assertEqual(stages["phpstan-strict-rules-rollout"]["track"], "Guardrails")

    def test_the_strict_phpunit_stages_are_a_chain_the_floor_waits_on(self):
        stages = self.model["stages"]
        self.assertEqual(stages["phpunit-strict-risky"]["requires"], ["phpunit"])
        self.assertEqual(stages["phpunit-strict-issues"]["requires"], ["phpunit-strict-risky"])
        self.assertEqual(stages["phpunit-random-order"]["requires"], ["phpunit-strict-issues"])
        self.assertEqual(stages["test-coverage-floor"]["waits_for"], ["phpunit-strict-risky"])
        safety_net = [s for s in stages if stages[s]["track"] == "Safety Net"]
        backlog = self.compute({"fulfilled": safety_net})["tracks"]["Guardrails"]["backlog"]
        self.assertLess(backlog.index("phpunit-strict-risky"), backlog.index("test-coverage-floor"))

    def test_the_mutation_score_is_on_request_and_carries_the_signal(self):
        self.assertEqual(self.model["tools"]["infection-minimum"]["status"], "on-request")
        self.assertEqual(self.model["stages"]["infection-minimum"]["requires"], ["infection"])
        self.assertEqual(self.model["roles"]["mutation-score"]["signal"], "Untested / hard-to-test")
        self.assertNotIn("infection-minimum", self.compute({})["tracks"]["Guardrails"]["backlog"])
        self.assertIn("infection-minimum", self.compute({"requested": ["infection-minimum"]})["tracks"]["Guardrails"]["backlog"])

    def test_the_security_scanners_are_proposed_only_on_request(self):
        for slug in ("semgrep", "psalm-taint-analysis"):
            self.assertEqual(self.model["tools"][slug]["status"], "on-request", slug)
        out = self.compute({"fulfilled": [s for s in self.model["stages"] if self.model["stages"][s]["track"] == "Safety Net"]})
        self.assertNotIn("semgrep", out["tracks"]["Guardrails"]["backlog"])
        self.assertIn("semgrep", self.compute({"requested": ["semgrep"]})["tracks"]["Guardrails"]["backlog"])

    def test_secret_detection_is_on_request_and_waits_for_ci(self):
        self.assertEqual(self.model["tools"]["secret-detection"]["status"], "on-request")
        self.assertEqual(self.model["stages"]["secret-detection"]["waits_for"], ["ci-runner"])
        self.assertIsNone(self.model["roles"]["secret-scanning"]["signal"])

    def test_a_php_floor_below_a_tools_minimum_blocks_its_first_stage(self):
        out = self.compute({"runtime": {"php": "5.6"}})
        self.assertEqual({b["node"] for b in out["runtime_blocked"]}, {"phpstan-level-0", "infection"})
        out = self.compute({"runtime": {"php": "5.6"}, "requested": ["infection-minimum"]})
        self.assertEqual({b["node"] for b in out["runtime_blocked"]}, {"phpstan-level-0", "infection", "infection-minimum"})
        out = self.compute({"runtime": {"php": "5.2"}})
        self.assertEqual({b["node"] for b in out["runtime_blocked"]}, {"phpstan-level-0", "php-cs-fixer-adoption", "phpunit", "infection"})
        self.assertEqual(self.compute({"runtime": {"php": "8.3"}})["runtime_blocked"], [])

    def test_the_tracks_partition_the_ticketable_stages(self):
        out = self.compute({})
        sn, gr = ({n["node"] for n in out["tracks"][t]["nodes"]} for t in ("Safety Net", "Guardrails"))
        self.assertFalse(sn & gr)

    def test_the_tree_output_names_every_stage_once(self):
        slugs = [s["stage"] for s in self.compute({})["tree"]["stages"]]
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertEqual(slugs, self.model["stage_order"])

    def test_every_details_file_exists(self):
        for slug, t in self.model["tools"].items():
            self.assertTrue((t["dir"] / t["details"]).is_file(), f"{slug}: {t['details']}")


_FIXTURES = pathlib.Path(__file__).resolve().parents[1] / "fixtures" / "php"
OWN_PACK = _FIXTURES / "php-own-pack" / "project" / "docs" / "agents" / "tooling-pack"
CLASHING_PACK = _FIXTURES / "php-own-pack-clash" / "project" / "docs" / "agents" / "tooling-pack"


class TwigPackTests(unittest.TestCase):
    """The Twig PHP Pack: it applies where the PHP project requires Twig, and stands beside the PHP Tools."""

    @classmethod
    def setUpClass(cls):
        cls.model = tp.load_model()

    def compute(self, seed=None):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            full = {"fulfilled": [], "rejected": {}, "packs": None, "not_applicable": [], "requested": [], "runtime": {}}
            full.update(seed or {})
            return tp.compute(repo, self.model, full)

    def listed(self, out):
        return {n["node"] for t in out["tracks"].values() for n in t["nodes"]}

    def test_its_stages_appear_where_the_pack_applies(self):
        out = self.compute({"packs": ["generic", "php", "twig-php"]})
        self.assertLessEqual({"twig-cs-fixer", "twigstan"}, self.listed(out))
        self.assertNotIn("twig-cs-fixer", out["tracks"]["Safety Net"]["backlog"])
        self.assertIn("twig-cs-fixer", {n["node"] for n in out["tracks"]["Guardrails"]["nodes"]})

    def test_they_do_not_appear_where_it_does_not(self):
        out = self.compute({"packs": ["generic", "php"]})
        self.assertFalse({"twig-cs-fixer", "twigstan"} & self.listed(out))

    def test_it_fills_its_roles_beside_the_php_tools(self):
        out = self.compute({"packs": ["generic", "php", "twig-php"], "fulfilled": ["composer", "php-cs-fixer-adoption", "twig-cs-fixer"]})
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
        self.assertEqual(filled[("code-style", "php")], "php-cs-fixer")
        self.assertEqual(filled[("code-style", "twig-php")], "twig-cs-fixer")
        tools = {t["tool"]: t for t in out["tools"]}
        self.assertNotEqual(tools["php-cs-fixer"].get("status"), "out")

    def test_twigstan_waits_for_phpstan_level_5(self):
        seed = {"packs": ["generic", "php", "twig-php"], "fulfilled": ["composer", "twig-cs-fixer"]}
        reasons = {w["node"]: w["reason"] for w in self.compute(seed)["tracks"]["Guardrails"]["withheld"]}
        self.assertIn("twigstan", reasons)

    def test_the_fixture_requires_twig(self):
        composer = json.loads((_REFERENCES.parents[2] / "fixtures/php/php-twig/project/composer.json").read_text())
        self.assertIn("twig/twig", composer["require"])


class OnboardedFixtureTests(unittest.TestCase):
    """`php-app-onboarded`, the state r7 and r8 share: with its seed the Safety Net is met and Guardrails opens."""

    FIXTURE = _FIXTURES / "php-app-onboarded"

    @classmethod
    def setUpClass(cls):
        script = str(_REFERENCES / "tooling_tree.py")
        done = subprocess.run(
            [sys.executable, script, "--seed", str(cls.FIXTURE / "expected" / "seed.json"), str(cls.FIXTURE / "project")],
            capture_output=True, text=True,
        )
        assert done.returncode == 0, done.stderr
        cls.out = json.loads(done.stdout)

    def test_its_tracker_file_holds_the_onboarding(self):
        self.assertTrue(self.out["prerequisites"]["onboarding-setup"])

    def test_the_safety_net_is_met(self):
        self.assertEqual(self.out["tracks"]["Safety Net"]["backlog"], [])

    def test_guardrails_opens_with_level_6_and_the_rollout(self):
        workable = self.out["tracks"]["Guardrails"]["workable"]
        self.assertLessEqual({"phpstan-level-6", "php-cs-fixer-rollout"}, set(workable))

    def test_levels_8_to_10_lie_beyond_the_horizon(self):
        beyond = {b["node"] for b in self.out["tracks"]["Guardrails"]["beyond_horizon"]}
        self.assertLessEqual({"phpstan-level-8", "phpstan-level-9", "phpstan-level-10"}, beyond)
        self.assertNotIn("phpstan-level-7", beyond)

    def test_its_config_marks_rules_not_yet(self):
        config = (self.FIXTURE / "project" / ".php-cs-fixer.php").read_text()
        self.assertIn("// Not yet:", config)
        self.assertIn("level: 5", (self.FIXTURE / "project" / "phpstan.neon").read_text())


class JsPackTests(unittest.TestCase):
    """The JavaScript Pack: a third Pack beside generic and php, its Tools in a scope of their own."""

    @classmethod
    def setUpClass(cls):
        cls.model = tp.load_model()

    def compute(self, seed=None):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            full = {"fulfilled": [], "rejected": {}, "packs": None, "not_applicable": [], "requested": [], "runtime": {}}
            full.update(seed or {})
            return tp.compute(repo, self.model, full)

    def safety_net(self):
        out = self.compute({"packs": ["generic", "php"]})
        return [n["node"] for n in out["tracks"]["Safety Net"]["nodes"]]

    def test_eslints_stages_are_guardrails_alone(self):
        out = self.compute({"packs": ["generic", "php", "js"]})
        self.assertEqual([n["node"] for n in out["tracks"]["Guardrails"]["nodes"] if n["node"].startswith("eslint")],
                         ["eslint-adoption", "eslint-suppressions", "eslint-rollout"])
        self.assertFalse([n for n in out["tracks"]["Safety Net"]["nodes"] if n["node"].startswith("eslint")])

    def test_a_program_without_a_test_runner_has_no_safety_net(self):
        seed = {"packs": ["generic", "js"], "fulfilled": ["ci-runner", "editorconfig", "npm"]}
        out = self.compute(seed)
        self.assertFalse(out["safety_net_fulfilled"])
        self.assertEqual(out["tracks"]["Safety Net"]["workable"], ["js-test-runner"])
        self.assertEqual(out["tracks"]["Guardrails"]["workable"], [])
        seed["fulfilled"].append("js-test-runner")
        self.assertTrue(self.compute(seed)["safety_net_fulfilled"])

    def test_composer_does_not_stand_for_the_javascript_package_manager(self):
        out = self.compute({"packs": ["generic", "php", "js"], "fulfilled": ["composer"]})
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
        self.assertEqual(filled[("package-management", "php")], "composer")
        self.assertIsNone(filled[("package-management", "js")])
        self.assertIn("npm", out["tracks"]["Safety Net"]["workable"])

    def test_the_test_runner_waits_for_the_lock_file_where_there_are_dependencies(self):
        seed = {"packs": ["generic", "js"], "fulfilled": ["ci-runner", "editorconfig"]}
        self.assertEqual(self.compute(seed)["tracks"]["Safety Net"]["workable"], ["npm"])
        seed["not_applicable"] = ["npm"]
        self.assertEqual(self.compute(seed)["tracks"]["Safety Net"]["workable"], ["js-test-runner"])

    def js_guardrails(self, fulfilled=(), not_applicable=()):
        out = self.compute({"packs": ["generic", "js"], "not_applicable": list(not_applicable),
                            "fulfilled": ["ci-runner", "editorconfig", "npm", "js-test-runner", *fulfilled]})
        return out["tracks"]["Guardrails"]["workable"]

    def test_the_coverage_floor_waits_for_tests_that_assert(self):
        self.assertIn("js-tests-assert", self.js_guardrails())
        self.assertNotIn("js-coverage-floor", self.js_guardrails())
        self.assertIn("js-coverage-floor", self.js_guardrails(fulfilled=["js-tests-assert"]))

    def test_a_runner_without_the_switch_goes_on_to_the_coverage_floor(self):
        workable = self.js_guardrails(not_applicable=["js-tests-assert"])
        self.assertNotIn("js-tests-assert", workable)
        self.assertIn("js-coverage-floor", workable)

    def test_the_type_check_waits_for_eslint_and_plays_a_role_of_its_own(self):
        self.assertNotIn("tsc-all-files", self.js_guardrails())
        self.assertIn("tsc-all-files", self.js_guardrails(fulfilled=["eslint-adoption"]))
        done = {"packs": ["generic", "js"], "fulfilled": ["eslint-adoption", "tsc-all-files"]}
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in self.compute(done)["roles"]}
        self.assertEqual(filled[("static-analysis", "js")], "eslint")
        self.assertEqual(filled[("type-checking", "js")], "tsc")

    def test_a_project_without_a_type_check_is_not_offered_one(self):
        workable = self.js_guardrails(fulfilled=["eslint-adoption"], not_applicable=["tsc-all-files", "tsc-unchecked-files"])
        self.assertFalse([s for s in workable if s.startswith("tsc")])

    def test_scripts_without_tests_get_no_coverage_floor(self):
        out = self.compute({"packs": ["generic", "js"], "not_applicable": ["npm", "js-test-runner"],
                            "fulfilled": ["ci-runner", "editorconfig"]})
        self.assertNotIn("js-tests-assert", out["tracks"]["Guardrails"]["workable"])
        self.assertNotIn("js-coverage-floor", out["tracks"]["Guardrails"]["workable"])
        self.assertNotIn("js-coverage-floor", [n["node"] for n in out["tracks"]["Guardrails"]["nodes"]])
        self.assertEqual(out["closed_by_rejection"], [])

    def test_scripts_beside_php_hold_the_safety_net_back_in_nothing(self):
        fulfilled = [s for s in self.safety_net() if s != "roave-bc-check"]
        seed = {"packs": ["generic", "php", "js"], "fulfilled": fulfilled,
                "not_applicable": ["roave-bc-check", "npm", "js-test-runner"]}
        out = self.compute(seed)
        self.assertTrue(out["safety_net_fulfilled"])
        self.assertIn("eslint-adoption", out["tracks"]["Guardrails"]["workable"])
        self.assertNotIn("eslint-rollout", out["tracks"]["Guardrails"]["workable"])

    def test_it_fills_static_analysis_beside_phpstan(self):
        out = self.compute({"packs": ["generic", "php", "js"], "fulfilled": ["composer", "phpstan-level-0", "eslint-adoption"]})
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
        self.assertEqual(filled[("static-analysis", "php")], "phpstan")
        self.assertEqual(filled[("static-analysis", "js")], "eslint")

    def test_a_php_test_runner_does_not_stand_for_the_javascript_one(self):
        out = self.compute({"packs": ["generic", "php", "js"], "fulfilled": ["composer", "phpunit", "npm"]})
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
        self.assertEqual(filled[("testing", "php")], "phpunit-runner")
        self.assertIsNone(filled[("testing", "js")])
        self.assertIn("js-test-runner", out["tracks"]["Safety Net"]["workable"])

    def test_its_stages_do_not_appear_where_it_does_not_apply(self):
        out = self.compute({"packs": ["generic", "php"]})
        self.assertFalse([b for b in out["tracks"]["Guardrails"]["backlog"] if b.startswith("eslint")])


class OwnPackTests(unittest.TestCase):
    """A target's own Pack: added after the suite's, never redefining one of theirs."""

    @classmethod
    def setUpClass(cls):
        cls.model = tp.load_model(own_pack=OWN_PACK)

    def compute(self, seed=None):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            full = {"fulfilled": [], "rejected": {}, "packs": None, "not_applicable": [], "requested": [], "runtime": {}}
            full.update(seed or {})
            return tp.compute(repo, self.model, full)

    def test_it_comes_after_the_suites_packs_and_adds_stages_and_a_role(self):
        self.assertEqual(list(self.model["packs"]), ["generic", "php", "js", "twig-php", "example-house-rules"])
        self.assertEqual(self.model["stage_order"][-3:], ["deptrac-layers", "deptrac-strict", "mago"])
        self.assertIn("architecture-rules", self.model["roles"])
        out = self.compute()
        self.assertIn("example-house-rules", out["packs"])
        self.assertEqual([n["node"] for n in out["tracks"]["Guardrails"]["nodes"]][-2:], ["deptrac-layers", "deptrac-strict"])
        self.assertIn("mago", [n["node"] for n in out["tracks"]["Safety Net"]["nodes"]])
        self.assertIn({"role": "architecture-rules", "name": "Architecture Rules", "scope": "php", "filled_by": None}, out["roles"])

    def test_its_stages_wait_like_any_other(self):
        reasons = {w["node"]: w["reason"] for w in self.compute({"fulfilled": ["composer"]})["tracks"]["Guardrails"]["withheld"]}
        self.assertEqual(reasons["deptrac-layers"], "waiting on the Safety Net")
        self.assertEqual(reasons["deptrac-strict"], "blocked by required parent deptrac-layers")

    def test_a_tool_of_its_own_stands_beside_the_suites_for_a_role(self):
        # both are recommended: both are proposed until the target rejects the suite's
        out = self.compute({"fulfilled": ["composer"]})
        backlog = out["tracks"]["Safety Net"]["backlog"]
        self.assertTrue({"phpstan-level-0", "mago"} <= set(backlog))
        out = self.compute({"fulfilled": ["composer", "mago", "php-cs-fixer-adoption", "editorconfig"]})
        filled = {(r["role"], r["scope"]): r["filled_by"] for r in out["roles"]}
        self.assertEqual(filled[("static-analysis", "php")], "mago")
        self.assertTrue(next(t for t in out["tools"] if t["tool"] == "phpstan")["out"])
        self.assertIn("rector-php-set", out["tracks"]["Safety Net"]["workable"])

    def test_rejecting_the_suites_tool_leaves_the_role_to_the_own_one(self):
        out = self.compute({"fulfilled": ["composer"], "rejected": {"phpstan": None}})
        self.assertNotIn("phpstan-level-0", out["tracks"]["Safety Net"]["backlog"])
        self.assertIn("mago", out["tracks"]["Safety Net"]["backlog"])
        self.assertNotIn("rector-php-set", out["tracks"]["Safety Net"]["workable"])

    def test_the_seed_may_name_the_pack(self):
        out = self.compute({"packs": ["generic", "php"]})
        self.assertNotIn("example-house-rules", out["packs"])
        self.assertNotIn("mago", [n["node"] for t in out["tracks"].values() for n in t["nodes"]])

    def test_a_stage_that_reuses_a_slug_of_the_suite_is_refused(self):
        with self.assertRaises(tp.PackError) as caught:
            tp.load_model(own_pack=CLASHING_PACK)
        message = str(caught.exception)
        self.assertIn("stage phpunit is already defined in", message)
        self.assertIn(str(tp.PACKS_DIR / "php" / "pack.json"), message)
        self.assertIn(str(CLASHING_PACK / "pack.json"), message)

    def test_a_role_of_the_suite_may_not_be_defined_again(self):
        with tempfile.TemporaryDirectory() as d:
            own = pathlib.Path(d)
            (own / "pack.json").write_text(json.dumps(pack("mine", [tool("t", [stage("t1")], roles=["testing"])])))
            (own / "roles.json").write_text(json.dumps({"roles": [{"slug": "testing", "name": "T", "purpose": "p", "signal": None}]}))
            with self.assertRaises(tp.PackError) as caught:
                tp.load_model(own_pack=own)
            self.assertIn("role testing is already defined in", str(caught.exception))

    def test_a_pack_named_like_one_of_the_suite_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            own = pathlib.Path(d)
            (own / "pack.json").write_text(json.dumps(pack("php", [tool("t", [stage("t1")], roles=["testing"])])))
            with self.assertRaises(tp.PackError) as caught:
                tp.load_model(own_pack=own)
            self.assertIn("pack php is already defined in", str(caught.exception))

    def test_a_directory_without_a_pack_is_refused(self):
        with tempfile.TemporaryDirectory() as d, self.assertRaises(tp.PackError):
            tp.load_model(own_pack=pathlib.Path(d))

    def test_the_command_line_takes_it_and_exits_2_on_a_clash(self):
        script = str(_REFERENCES / "tooling_tree.py")
        repo_tmp, repo = make_repo()
        with repo_tmp:
            ok = subprocess.run([sys.executable, script, "--own-pack", str(OWN_PACK), str(repo)], capture_output=True, text=True)
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertIn("deptrac-layers", {n["node"] for n in json.loads(ok.stdout)["tracks"]["Guardrails"]["nodes"]})
            bad = subprocess.run([sys.executable, script, "--own-pack", str(CLASHING_PACK), str(repo)], capture_output=True, text=True)
            self.assertEqual(bad.returncode, 2)
            self.assertIn("stage phpunit is already defined", bad.stderr)

    def test_a_relative_path_is_relative_to_the_target_not_the_working_directory(self):
        script = str(_REFERENCES / "tooling_tree.py")
        repo_tmp, repo = make_repo()
        with repo_tmp, tempfile.TemporaryDirectory() as elsewhere:
            shutil.copytree(OWN_PACK, repo / "docs" / "agents" / "tooling-pack")
            run = subprocess.run(
                [sys.executable, script, "--own-pack", "docs/agents/tooling-pack", str(repo)],
                capture_output=True, text=True, cwd=elsewhere,
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn("deptrac-layers", {n["node"] for n in json.loads(run.stdout)["tracks"]["Guardrails"]["nodes"]})


class TrackerFileTests(unittest.TestCase):
    """The tracker file sits at the default path unless the caller names another."""

    def write_section(self, root, relative):
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("## Refactoring operations\n\n- **Search**: `gh issue list`\n")

    def onboarding_holds(self, root, *flags):
        script = str(_REFERENCES / "tooling_tree.py")
        done = subprocess.run([sys.executable, script, *flags, str(root)], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)["prerequisites"]["onboarding-setup"]

    def test_the_section_is_found_at_the_path_handed_in(self):
        repo_tmp, repo = make_repo(onboarded=False)
        with repo_tmp:
            self.write_section(repo, "agent-docs/tracker.md")
            self.assertTrue(self.onboarding_holds(repo, "--tracker-file", "agent-docs/tracker.md"))

    def test_a_file_missing_at_the_path_handed_in_is_no_section(self):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            self.assertFalse(self.onboarding_holds(repo, "--tracker-file", "agent-docs/tracker.md"))

    def test_without_the_flag_the_default_path_is_read(self):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            self.assertTrue(self.onboarding_holds(repo))

    def test_a_path_handed_in_does_not_fall_back_to_the_default_file(self):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            self.assertFalse(tp.compute(repo, tp.load_model(), tracker_file="elsewhere.md")["prerequisites"]["onboarding-setup"])


class SeedlessCallTests(unittest.TestCase):
    """Without a seed nothing is judged, so the parser gives the structure and no verdict."""

    VERDICT_KEYS = {"safety_net_fulfilled", "runtime_blocked", "reversals", "closed_by_rejection"}
    TRACK_VERDICT_KEYS = {"backlog", "workable", "withheld", "fulfilled"}

    def test_a_seedless_call_gives_no_verdict(self):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            out = tp.compute(repo, tp.load_model())
        self.assertEqual(self.VERDICT_KEYS & out.keys(), set())
        for track in out["tracks"].values():
            self.assertEqual(set(track), {"nodes"})
        self.assertTrue(all("filled_by" not in r for r in out["roles"]))
        self.assertTrue(all("out" not in t for t in out["tools"]))

    def test_a_seedless_call_keeps_the_structure(self):
        repo_tmp, repo = make_repo()
        with repo_tmp:
            out = tp.compute(repo, tp.load_model())
        self.assertIn("phpunit", {n["node"] for n in out["tracks"]["Safety Net"]["nodes"]})
        self.assertIn("phpunit", {s["stage"] for s in out["tree"]["stages"]})
        self.assertTrue(out["prerequisites"]["onboarding-setup"])
        self.assertIn("php", out["packs"])

    def test_an_empty_seed_file_is_a_judgement_and_gets_a_verdict(self):
        script = str(_REFERENCES / "tooling_tree.py")
        repo_tmp, repo = make_repo()
        with repo_tmp, tempfile.TemporaryDirectory() as d:
            seed = pathlib.Path(d) / "seed.json"
            seed.write_text("{}")
            done = subprocess.run([sys.executable, script, "--seed", str(seed), str(repo)], capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            out = json.loads(done.stdout)
        self.assertFalse(out["safety_net_fulfilled"])
        self.assertIn("backlog", out["tracks"]["Safety Net"])

    def test_the_command_line_without_a_seed_gives_no_verdict(self):
        script = str(_REFERENCES / "tooling_tree.py")
        repo_tmp, repo = make_repo()
        with repo_tmp:
            done = subprocess.run([sys.executable, script, str(repo)], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertNotIn("safety_net_fulfilled", json.loads(done.stdout))


class PortabilityTests(unittest.TestCase):
    def test_the_model_loads_whatever_the_working_directory(self):
        import os
        cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            try:
                os.chdir(d)
                self.assertIn("composer", tp.load_model()["stages"])
            finally:
                os.chdir(cwd)

    def test_the_packs_are_siblings_of_the_module(self):
        self.assertEqual(tp.PACKS_DIR, _REFERENCES / "packs")
        self.assertEqual(tp.ROLES_JSON, _REFERENCES / "roles.json")


if __name__ == "__main__":
    unittest.main()
