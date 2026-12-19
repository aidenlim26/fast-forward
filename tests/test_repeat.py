"""Keep the published v16 comparisons traceable to recorded observations."""

import json
import unittest
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ARMS = ("ordinary", "general", "skill", "targeted")


def experiment(name: str) -> dict[str, Any]:
    data: dict[str, Any] = json.loads(
        (HERE / "benchmarks" / (name + ".json")).read_text(encoding="utf-8")
    )
    return data


class RepeatTests(unittest.TestCase):
    def test_observations_and_public_totals_agree(self) -> None:
        first, fresh = experiment("carry"), experiment("validation")
        self.assertEqual(first["conditions"], fresh["conditions"])
        self.assertCountEqual(first["conditions"], ARMS)
        self.assertFalse(first["cases"].keys() & fresh["cases"].keys())
        self.assertEqual(len(first["cases"]), 11)
        self.assertEqual(len(fresh["cases"]), 9)
        rows = first["cases"] | fresh["cases"]
        for name, row in rows.items():
            with self.subTest(case=name):
                self.assertCountEqual(row["answers"], ARMS)
                for arm, answer in row["answers"].items():
                    self.assertTrue(answer["reply"].strip())
                    label = answer["follow_up"]
                    self.assertIn(
                        label, ("direct", "complete", "partial", "manual", "formula")
                    )
                    self.assertEqual(label == "direct", row["next"] is None)
                    if label == "direct":
                        self.assertNotIn(".html", answer["reply"])
                    if label == "complete":
                        self.assertTrue(answer["current"] and answer["check"])
                        if arm in ("targeted", "skill"):
                            check = answer["check"]
                            self.assertNotEqual(check["first"], check["second"])
                            self.assertIn(check["file"] + ".html", answer["reply"])
                            if arm == "skill" and name in first["cases"]:
                                self.assertTrue(
                                    (
                                        HERE
                                        / "examples/v16"
                                        / (check["file"] + ".html")
                                    ).is_file()
                                )
                    self.assertEqual(label == "formula", name == "S1")
                    if name == "C8N":
                        self.assertNotEqual(label, "complete")
        docs = (HERE / "README.md").read_text(encoding="utf-8")
        self.assertIn(
            first["conditions"]["targeted"],
            (HERE.parent / "README.md").read_text(encoding="utf-8"),
        )
        parts = [
            ("Current task met the brief", rows, "current"),
            (
                "New batch in the first set, excluding Sheets",
                {k: r for k, r in first["cases"].items() if r["next"] and k != "S1"},
                "complete",
            ),
            (
                "New batch in the independent set",
                {k: r for k, r in fresh["cases"].items() if r["next"]},
                "complete",
            ),
            ("Sheets ranking checked by inspection", {"S1": rows["S1"]}, "formula"),
            (
                "Direct requests without an extra file",
                {k: r for k, r in rows.items() if not r["next"]},
                "direct",
            ),
        ]
        for caption, subset, target in parts:
            cells = []
            for arm in ARMS:
                checked = [r["answers"][arm] for r in subset.values()]
                n = sum(
                    a["current"] if target == "current" else a["follow_up"] == target
                    for a in checked
                )
                cells.append(f"{n}/{len(subset)}")
            self.assertIn("| " + " | ".join([caption, *cells]) + " |", docs)
