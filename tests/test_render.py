"""Exercise the installed file generator in an empty, disconnected directory."""

import base64
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PACKAGE = ROOT / "dist" / "fast-forward.zip"


def example(kind: str) -> dict[str, Any]:
    data: dict[str, Any] = json.loads(
        (HERE / f"examples/{kind}.json").read_text(encoding="utf-8")
    )
    return data


class FileTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        with ZipFile(PACKAGE) as archive:
            archive.extractall(self.root)
        self.script = self.root / "fast-forward/scripts/render.py"
        self.page = self.root / "output.html"

    def make(
        self, data: Any, filename: str = "output.html"
    ) -> subprocess.CompletedProcess[bytes]:
        payload = data if isinstance(data, bytes) else json.dumps(data).encode()
        return subprocess.run(
            [sys.executable, "-I", "-B", str(self.script), filename],
            input=payload,
            cwd=self.root,
            capture_output=True,
            timeout=6,
            check=False,
        )

    def test_each_example_opens_with_its_own_data_and_code(self) -> None:
        for kind in (
            "compare",
            "deadline",
            "practice",
            "measure",
            "retry",
            "branches",
            "coverage",
            "session",
        ):
            with self.subTest(kind=kind):
                data = example(kind)
                result = self.make(data)
                self.assertEqual(result.returncode, 0, result.stderr)
                html = self.page.read_text(encoding="utf-8")
                payload = html.split('type="application/json">', 1)[1].split(
                    "</script>", 1
                )[0]
                self.assertEqual(json.loads(payload), data)
                code = html.split("<script>", 1)[1].split("</script>", 1)[0]
                digest = base64.b64encode(
                    hashlib.sha256(code.encode()).digest()
                ).decode()
                self.assertIn("script-src 'sha256-" + digest + "'", html)
                self.assertIn("default-src 'none'", html)
                self.assertNotIn("{{", html)
                self.assertNotRegex(
                    html,
                    r"(?i)\b(?:innerHTML|outerHTML|fetch|XMLHttpRequest|localStorage|eval)\b",
                )
                self.assertNotRegex(
                    html, r"(?i)<(iframe|script|link|img) [^>]*(src|href)="
                )
                self.page.unlink()

    def test_session_needs_a_feasible_budget_and_unambiguous_fields(self) -> None:
        data = example("session")
        first, *others = data["steps"]
        invalid: list[dict[str, Any]] = [
            {"minutes": 29},
            {"minutes": 31},
            {"minutes": True},
            {"minutes": 1441},
            {"result": " "},
            {"answers": ["old"]},
            {"steps": []},
            {"steps": [first]},
            {"steps": [{**first, "minutes": 0}, *others]},
            {"steps": [{**first, "do": " "}, *others]},
            {"steps": [{**first, "label": " THREAT "}, *others]},
            {"steps": [{**first, "private": "omit"}, *others]},
        ]
        for change in invalid:
            with self.subTest(change=change):
                self.assertNotEqual(self.make({**data, **change}).returncode, 0)
                self.assertFalse(self.page.exists())
        result = self.make(data)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_coverage_keeps_identity_and_rejects_ambiguous_inputs(self) -> None:
        data = example("coverage")
        invalid: list[dict[str, object]] = [
            {"expected": []},
            {"expected": ["A", "A"]},
            {"expected": ["X", " X"]},
            {"observed": ["line\nbreak"]},
            {"observed": ["one\ttwo"]},
            {"observed": [" "]},
            {"observed": [0]},
            {"observed": None},
            {"observed": ["value"] * 1001},
        ]
        for bad in invalid:
            with self.subTest(field=list(bad)):
                fail = self.make({**data, **bad})
                self.assertNotEqual(fail.returncode, 0)
                self.assertNotIn(b"Traceback", fail.stderr)
                self.assertFalse(self.page.exists())
        valid = {**data, "expected": ["00", "0", "a", "A"], "observed": []}
        built = self.make(valid)
        self.assertEqual(built.returncode, 0, built.stderr)

    def test_decisions_reject_dead_ends_and_ambiguous_routes(self) -> None:
        data = example("branches")
        question, *tail = data["nodes"]
        first, second = question["choices"]
        invalid = [
            {**data, "path": [1]},
            {**data, "nodes": []},
            {**data, "nodes": [*data["nodes"], tail[-1]]},
            {**data, "nodes": [{**question, "action": "act"}, *tail]},
            {**data, "nodes": [question, *tail[:-1], {"action": "end"}]},
        ]
        for choices in (
            [],
            [first],
            [first, first],
            [first, {**second, "when": " " + first["when"].upper()}],
            [first, {**second, "next": 2}],
            *[[first, {**second, "next": n}] for n in (1, True, -1, 8, 2.5, "3")],
        ):
            invalid.append({**data, "nodes": [{**question, "choices": choices}, *tail]})
        for case in invalid:
            with self.subTest(nodes=len(case["nodes"])):
                result = self.make(case)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn(b"Traceback", result.stderr)
                self.assertFalse(self.page.exists())

    def test_decisions_accept_rejoining_paths_and_literal_text(self) -> None:
        data = example("branches")
        # The second and third questions can share a next action.
        nodes = data["nodes"][:-1]
        nodes[2]["choices"][1]["next"] = 5
        nodes[2]["check"] = "</script> {{HASH}} & <svg>"
        result = self.make({**data, "nodes": nodes})
        self.assertEqual(result.returncode, 0, result.stderr)
        html = self.page.read_text(encoding="utf-8")
        self.assertNotIn(nodes[2]["check"], html)
        self.assertEqual(html.count("</script>"), 2)

    def test_measurement_rejects_ambiguous_or_invalid_observations(self) -> None:
        sample = example("measure")
        bad_inputs: list[dict[str, Any]] = [
            {"mode": "guess"},
            {"groups": ["one", " ONE "]},
            {"groups": ["one"]},
            {"rows": []},
            {"outcome": sample["total"]},
            {"rows": [sample["rows"][0]] * 2},
            {"rows": [{"name": "a", "values": [[1, 10], [2, 4]], "note": 5}]},
        ]
        for pair in ([3, 2], [True, 1], [1, -3], [2.5, 9], [1, 0], [1], [1, 2, 3]):
            bad_inputs.append({"rows": [{"name": "a", "values": [pair, [1, 1]]}]})
        for fields in bad_inputs:
            with self.subTest(fields=fields):
                r = self.make({**sample, **fields})
                self.assertNotEqual(r.returncode, 0)
                self.assertNotIn(b"Traceback", r.stderr)
                self.assertFalse(self.page.exists())
        valid = {
            **sample,
            "mode": "rate",
            "groups": ["Day shift"],
            "rows": [
                {"name": "Day 1", "values": [[12, 2]]},
                {"name": "Day 2", "values": [[0, 0]]},
                {"name": "Day 3", "values": [[None, None]]},
            ],
        }
        result = self.make(valid)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_retry_requires_boolean_and_keeps_the_second_attempt_unaided(self) -> None:
        invalid: tuple[object, ...] = ("true", 1, None, {}, [])
        for value in invalid:
            r = self.make({**example("retry"), "retryBeforeReveal": value})
            self.assertNotEqual(r.returncode, 0)
            self.assertFalse(self.page.exists())
            self.assertIn(b"retryBeforeReveal", r.stderr)
        r = self.make({**example("practice"), "retryBeforeReveal": True})
        self.assertNotEqual(r.returncode, 0)
        self.assertIn(b"hint", r.stderr)
        self.assertFalse(self.page.exists())

    def test_fresh_checks_are_complete_distinct_and_unaided(self) -> None:
        data = example("retry")
        a, b, c = data["cards"]
        fresh = a["fresh"]
        for value in [
            {**data, "retryBeforeReveal": False},
            {**data, "cards": [a, b, {"question": "What?", "answer": "An answer"}]},
            {**data, "cards": [a, b, {**c, "fresh": fresh}]},
            {**data, "cards": [{**a, "fresh": {"question": "Try"}}]},
            {**data, "cards": [{**a, "fresh": {**fresh, "hint": "clue"}}]},
            {
                **data,
                "cards": [{**a, "fresh": {**fresh, "question": a["question"].upper()}}],
            },
        ]:
            result = self.make(value)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn(b"Traceback", result.stderr)
            self.assertFalse(self.page.exists())
        for card in data["cards"]:
            del card["fresh"]
        legacy = self.make(data)
        self.assertEqual(legacy.returncode, 0, legacy.stderr)

    def test_public_examples_are_reproducible_offline(self) -> None:
        with ZipFile(ROOT / "dist/examples.zip") as archive:
            self.assertIsNone(archive.testzip())
            snapshots = {"turnout", "facilitators", "handoff", "release", "spanish"}
            self.assertEqual(len(archive.namelist()), 8 + len(snapshots))
            for name in snapshots:
                snapshot = HERE / "examples" / "v16" / (name + ".html")
                self.assertEqual(
                    archive.read(f"Fast Forward/{name}.html"), snapshot.read_bytes()
                )
                page = snapshot.read_text(encoding="utf-8")
                code = page.split("<script>", 1)[1].split("</script>", 1)[0]
                digest = base64.b64encode(
                    hashlib.sha256(code.encode()).digest()
                ).decode()
                self.assertIn("default-src 'none'", page)
                self.assertIn("script-src 'sha256-" + digest + "'", page)
                self.assertNotRegex(
                    page,
                    r"(?i)\b(innerHTML|outerHTML|fetch|XMLHttpRequest|localStorage|eval)\b",
                )
                self.assertNotRegex(
                    page, r"(?i)<(iframe|script|link|img) [^>]*(src|href)="
                )
            for kind in (
                "compare",
                "deadline",
                "practice",
                "measure",
                "retry",
                "branches",
                "coverage",
                "session",
            ):
                self.assertEqual(self.make(example(kind)).returncode, 0)
                self.assertEqual(
                    archive.read("Fast Forward/" + kind + ".html"),
                    self.page.read_bytes(),
                )
                self.page.unlink()

    def test_user_text_cannot_close_the_payload(self) -> None:
        data = example("practice")
        label = "</script><img src=x onerror=alert(1)> {{APP}} & 中文"
        data["cards"][0]["question"] = label
        data["title"] = label
        self.assertEqual(self.make(data).returncode, 0)
        html = self.page.read_text(encoding="utf-8")
        self.assertNotIn("<img", html)
        self.assertEqual(html.count("</script>"), 2)
        self.assertIn(
            label,
            json.loads(
                html.split('type="application/json">', 1)[1].split("</script>", 1)[0]
            )["title"],
        )

    def test_cannot_replace_any_file_or_follow_a_link(self) -> None:
        self.page.write_text("keep", encoding="utf-8")
        (self.root / "alias.html").symlink_to(self.page)
        for name in (
            "output.html",
            "alias.html",
            "../unsafe.html",
            "safe.js",
            "fast-forward/two.html",
            ".hidden.html",
        ):
            self.assertNotEqual(self.make(example("deadline"), name).returncode, 0)
            self.assertEqual(self.page.read_text(encoding="utf-8"), "keep")

    def test_invalid_or_ambiguous_inputs_leave_no_partial_page(self) -> None:
        deck = example("practice")
        vals = example("compare")
        plan = example("deadline")
        first = plan["tasks"][0]
        for case in (
            b'{"kind":"compare","kind":"practice"}',
            b"not json",
            b"\xff",
            b" " * 140000,
            b"[" * 1500 + b"]" * 1500,
            b'{"title":"\\ud800"}',
            {**deck, "cards": []},
            {**deck, "cards": [{"question": "Why?"}]},
            {**deck, "cards": [{"question": "Why?", "answer": " "}]},
            {**deck, "title": "\x00"},
            {**deck, "title": "\udff0"},
            {**vals, "options": vals["options"][:1]},
            {**vals, "uses": True},
            {**vals, "uses": -3},
            {**vals, "uses": 0.5},
            {**vals, "units": "days"},
            {**vals, "options": [vals["options"][0]] * 2},
            {**plan, "start": "23:18"},
            {**plan, "due": "25:09"},
            {**plan, "progress": {"at": "14:22", "done": [1]}},
            {**plan, "tasks": [{**first, "done": True}]},
            {**plan, "tasks": [{**first, "after": [1]}]},
            {**plan, "tasks": [{**first, "after": [0]}]},
            {**plan, "tasks": [{**first, "minutes": -3}]},
            {**plan, "tasks": [{**first, "opens": "09:00", "by": "08:00"}]},
        ):
            with self.subTest(case=repr(case)[:80]):
                result = self.make(case)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn(b"Traceback", result.stderr)
                self.assertFalse(self.page.exists())
