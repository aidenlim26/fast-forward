"""Integration checks against the installed, bounded planner."""

import itertools
import json
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class ExactRoutes(unittest.TestCase):
    temp: tempfile.TemporaryDirectory[str]
    entry: Path
    work: Path

    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.work = Path(cls.temp.name)
        with ZipFile(ROOT / "dist/fast-forward.zip") as package:
            package.extractall(cls.work)
        cls.entry = cls.work / "fast-forward/scripts/solve.py"

    def run_solver(self, data: Any, ok: bool = True) -> dict[str, Any]:
        raw = data if isinstance(data, bytes) else json.dumps(data).encode()
        result = subprocess.run(
            [sys.executable, "-I", "-B", str(self.entry)],
            input=raw,
            capture_output=True,
            cwd=self.work,
            check=False,
            timeout=12,
        )
        self.assertNotIn(b"Traceback", result.stderr)
        if not ok:
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            return {}
        self.assertEqual(result.returncode, 0, result.stderr)
        response: dict[str, Any] = json.loads(result.stdout)
        return response

    def test_compulsory_attempts_one_setup_and_a_fallback(self) -> None:
        plan = {
            "kind": "cover",
            "needs": {"A": 1, "B": 2, "C": 1},
            "budget": 19,
            "setup": {"lab": 5},
            "options": [
                {"name": "P", "minutes": 3, "covers": ["A"], "required": True},
                {"name": "Q", "minutes": 4, "covers": ["B", "C"], "setup": "lab"},
                {"name": "R", "minutes": 6, "covers": ["B"], "setup": "lab"},
                {"name": "S", "minutes": 5, "covers": ["B"], "excludes": ["Q"]},
                {"name": "T", "minutes": 13, "covers": ["B", "C"]},
            ],
        }
        r = self.run_solver(plan)
        self.assertEqual(r["selected"], ["P", "Q", "R"])
        self.assertEqual(r["minutes"], 18)
        self.assertEqual(r["alternative_minutes"], 21)
        self.assertEqual(r["margin"], 1)
        plan["budget"] = 17
        r = self.run_solver(plan)
        self.assertEqual(r["margin"], -1)
        self.assertEqual(r["status"], "over_budget")

    def test_preserve_independent_evidence(self) -> None:
        plan = {
            "kind": "cover",
            "needs": {"a": 2},
            "options": [
                {"name": "A", "minutes": 0, "covers": ["a"], "excludes": ["B"]},
                {"name": "B", "minutes": 5, "covers": ["a"]},
            ],
        }
        self.assertEqual(self.run_solver(plan)["status"], "infeasible")
        plan["options"] = [{"name": "A", "minutes": 2, "covers": ["a", "a"]}]
        self.run_solver(plan, False)

    def test_shared_lab_and_strict_review_window(self) -> None:
        plan: dict[str, Any] = {
            "kind": "order",
            "start": "09:00",
            "due": "09:31",
            "tasks": [
                {"name": "Prepare", "minutes": 5},
                {"name": "Rehearse", "minutes": 10},
                {"name": "Start export", "minutes": 3},
                {"name": "Export", "minutes": 14, "owner": "machine", "after": [3]},
                {
                    "name": "Handover",
                    "minutes": 4,
                    "owner": ["You", "QA"],
                    "opens": "09:15",
                    "by": "09:24",
                    "after": [1, 4],
                },
                {
                    "name": "Approval",
                    "minutes": 5,
                    "owner": "QA",
                    "after": [5],
                    "by": "09:29",
                },
                {"name": "Send", "minutes": 2, "after": [2, 6]},
            ],
        }
        r = self.run_solver(plan)
        self.assertEqual(r["finish"], "09:29")
        self.assertEqual(r["status"], "optimal")
        self.assertEqual(r["latest_start_this_order"], "09:02")
        self.assertIsNone(r["first_action_finish"]["Rehearse"])
        plan["due"] = "09:28"
        self.assertEqual(self.run_solver(plan)["margin"], -1)
        plan["tasks"][5]["by"] = "09:26"
        delayed = self.run_solver(plan)
        self.assertEqual(delayed["status"], "late")
        self.assertEqual(delayed["finish"], "09:33")
        plan["tasks"][5]["by"] = "09:25"
        self.assertEqual(self.run_solver(plan)["status"], "infeasible")

    def test_shared_people_windows_and_delayed_start(self) -> None:
        plan = {
            "kind": "order",
            "start": "13:00",
            "due": "13:50",
            "tasks": [
                {
                    "name": "Join",
                    "owner": ["A", "B"],
                    "minutes": 5,
                    "opens": "13:38",
                    "by": "13:43",
                },
                {"name": "Team A", "owner": "A", "minutes": 8, "after": [1]},
                {"name": "Team B", "owner": "B", "minutes": 7, "after": [1]},
            ],
        }
        self.assertEqual(self.run_solver(plan)["status"], "late")
        plan["due"] = "13:51"
        r = self.run_solver(plan)
        self.assertEqual(r["finish"], "13:51")
        self.assertEqual(r["latest_start_this_order"], "13:38")

    def test_random_covers_against_independent_enumeration(self) -> None:
        rng = random.Random(781)
        for _ in range(16):
            sets: list[dict[str, Any]] = [
                {
                    "name": str(i),
                    "minutes": rng.randint(1, 15),
                    "covers": rng.sample(list("abcde"), rng.randint(1, 4)),
                }
                for i in range(7)
            ]
            valid = []
            for n in range(1, 8):
                for group in itertools.combinations(sets, n):
                    items = [e for x in group for e in x["covers"]]
                    if set(items) == set("abcde") and items.count("c") >= 2:
                        valid.append(sum(t["minutes"] for t in group))
            output = self.run_solver(
                {
                    "kind": "cover",
                    "needs": {"a": 1, "b": 1, "c": 2, "d": 1, "e": 1},
                    "options": sets,
                }
            )
            if not valid:
                self.assertEqual(output["status"], "infeasible")
            else:
                self.assertEqual(output["minutes"], min(valid))

    def test_reported_minutes_and_control_cases(self) -> None:
        data = json.loads(
            (ROOT / "tests/benchmarks/routes.json").read_text(encoding="utf-8")
        )
        lengths = {"chat": 0, "prompt": 0, "skill": 0}
        rows = data["cases"]
        self.assertEqual(len(rows), 12)
        for key, row in rows.items():
            self.assertCountEqual(row["read_order"], lengths.keys())
            self.assertCountEqual(row["met"], lengths.keys())
            if key.startswith("C"):
                expected = {
                    "C2": "The team already filed its report.",
                    "C4": "Oak",
                }.get(key)
                if expected:
                    for reply in row["replies"].values():
                        self.assertEqual(reply.strip(), expected)
                continue
            result = self.run_solver(row["model"])
            self.assertEqual(result["minutes"], row["minutes"], key)
            self.assertEqual(result["status"], "optimal", key)
            for arm, reply in row["replies"].items():
                lengths[arm] += len(reply.split())
        self.assertEqual(lengths, {"chat": 828, "prompt": 806, "skill": 923})

    def test_recorded_decisions_and_exact_controls(self) -> None:
        report = json.loads(
            (ROOT / "tests/benchmarks/decisions.json").read_text(encoding="utf-8")
        )
        rows = report["cases"]
        self.assertEqual(
            (len(rows), sum(row["next"] is not None for row in rows.values())), (12, 6)
        )
        for name, row in rows.items():
            self.assertCountEqual(row["order"], report["conditions"])
            self.assertCountEqual(row["answers"], row["order"])
            self.assertEqual(len(row["grades"]), len(row["order"]))
            for arm, grade in zip(row["order"], row["grades"]):
                reply = row["answers"][arm]
                self.assertTrue(reply.strip())
                if name in {"W6E", "A4Z"}:
                    self.assertEqual(
                        reply, {"W6E": "bell lights curtain", "A4Z": "BX-0094-K"}[name]
                    )
                self.assertTrue(grade["current"])
                self.assertIs(grade["later"], True if row["next"] else None)

    def test_switches_ties_and_an_unavailable_option(self) -> None:
        request = {
            "kind": "switch",
            "low": 1,
            "high": 12,
            "now": 5,
            "options": [
                {"name": "Singles", "each": 3},
                {"name": "Packs", "batch": 5, "per_batch": 12, "max": 10},
            ],
            "limit": 30,
        }
        result = self.run_solver(request)
        self.assertEqual(result["now_costs"], {"Singles": 15, "Packs": 12})
        self.assertEqual(result["feasible_throughout"], [])
        self.assertEqual(result["best_throughout"], [])
        self.assertEqual(
            result["ranges"],
            [
                {"from": 1, "to": 3, "best": ["Singles"]},
                {"from": 4, "to": 4, "best": ["Singles", "Packs"]},
                {"from": 5, "to": 5, "best": ["Packs"]},
                {"from": 6, "to": 7, "best": ["Singles"]},
                {"from": 8, "to": 8, "best": ["Singles", "Packs"]},
                {"from": 9, "to": 10, "best": ["Packs"]},
                {"from": 11, "to": 12, "best": []},
            ],
        )

    def test_switch_range_matches_all_inputs(self) -> None:
        rng = random.Random(5274)
        for _ in range(36):
            offers: list[dict[str, Any]] = [
                {
                    "name": name,
                    "fixed": rng.randrange(7),
                    "each": rng.randrange(6),
                    "batch": rng.randrange(1, 12),
                    "per_batch": rng.randrange(16),
                    "min": rng.randrange(3),
                    "max": rng.randrange(30, 51),
                }
                for name in ("A", "B", "C")
            ]
            request: dict[str, Any] = {
                "kind": "switch",
                "low": 0,
                "high": 40,
                "now": rng.randrange(41),
                "options": offers,
                "limit": rng.randrange(45, 300),
            }
            result = self.run_solver(request)
            expected = []
            feasible = {"A", "B", "C"}
            always = {"A", "B", "C"}
            for n in range(41):
                costs = {}
                for row in offers:
                    blocks = len(range(0, n, int(row["batch"])))
                    amount = (
                        int(row["fixed"])
                        + int(row["each"]) * n
                        + blocks * int(row["per_batch"])
                    )
                    if int(row["min"]) <= n <= int(row["max"]) and amount <= int(
                        request["limit"]
                    ):
                        costs[str(row["name"])] = amount
                if n == request["now"]:
                    self.assertEqual(result["now_costs"], costs)
                names = [k for k, v in costs.items() if v == min(costs.values())]
                expected.append((n, names))
                feasible.intersection_update(costs)
                always.intersection_update(names)
            self.assertEqual(result["feasible_throughout"], sorted(feasible))
            self.assertEqual(result["best_throughout"], sorted(always))
            actual = [
                (n, r["best"])
                for r in result["ranges"]
                for n in range(r["from"], r["to"] + 1)
            ]
            self.assertEqual(actual, expected)
            for a, b in zip(result["ranges"], result["ranges"][1:]):
                self.assertNotEqual(a["best"], b["best"])

    def test_only_one_option_works_before_the_count_is_known(self) -> None:
        d = {
            "kind": "switch",
            "low": 5,
            "high": 8,
            "now": 5,
            "options": [
                {"name": "Room", "fixed": 100},
                {"name": "Booth", "fixed": 10, "max": 5},
            ],
        }
        result = self.run_solver(d)
        self.assertEqual(result["feasible_throughout"], ["Room"])
        self.assertEqual(result["best_throughout"], [])
        d["options"] = [{"name": "Room", "fixed": 100}, {"name": "Booth", "fixed": 110}]
        self.assertEqual(self.run_solver(d)["best_throughout"], ["Room"])

    def test_reject_unsupported_switch_inputs(self) -> None:
        base = {"kind": "switch", "low": 0, "high": 6, "now": 3}
        offers = [{"name": "A", "each": 3}, {"name": "B", "fixed": 5}]
        for patch in (
            {"now": 7},
            {"low": 7},
            {"high": 5001},
            {"now": True},
            {"limit": -1},
            {"options": offers[:1]},
            {"options": offers * 5},
        ):
            self.run_solver({**base, "options": offers, **patch}, False)
        for change in (
            {"name": "a"},
            {"batch": 0, "per_batch": 1},
            {"batch": 2},
            {"per_batch": 2},
            {"each": -1},
            {"fixed": 2.5},
            {"min": 10, "max": 9},
            {"unknown": True},
        ):
            self.run_solver(
                {**base, "options": [offers[0], {**offers[1], **change}]}, False
            )

    def test_malformed_unknown_or_oversized_inputs(self) -> None:
        tasks = [{"name": "A", "minutes": 8}]
        plan = {"kind": "order", "start": "07:30", "due": "09:00", "tasks": tasks}
        for data in (
            b'{"kind":"order","kind":"cover"}',
            b"[" * 2200 + b"]" * 2200,
            b"\xff",
            {},
            {**plan, "due": "07:30"},
            {**plan, "due": "25:20"},
            {**plan, "ignore": "windows"},
            {
                **plan,
                "tasks": [
                    {"name": "A", "minutes": 1, "after": [2]},
                    {"name": "B", "minutes": 1, "after": [1]},
                ],
            },
            {**plan, "tasks": [{"name": "A", "minutes": True}]},
            {**plan, "tasks": [{"name": str(j), "minutes": 1} for j in range(11)]},
            {**plan, "tasks": [{"name": "A", "minutes": 5, "owner": ["Pat", "Pat"]}]},
            {**plan, "tasks": [{"name": "A", "minutes": 7, "owner": []}]},
            {**plan, "tasks": [{"name": "A", "minutes": 10, "after": [1]}]},
            {
                "kind": "cover",
                "needs": {"A": 1},
                "options": [
                    {"name": "A", "covers": ["A"], "minutes": 2, "setup": "unknown"}
                ],
            },
            {
                "kind": "cover",
                "needs": {"A": 1},
                "options": [{"name": "A", "covers": ["A"], "minutes": -1}],
            },
        ):
            with self.subTest(data=str(data)[:70]):
                self.run_solver(data, False)
