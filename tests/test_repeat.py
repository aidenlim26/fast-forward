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

    def test_installed_retest_links_each_count_to_the_original_questions(self) -> None:
        data = experiment("installed-v18")
        self.assertEqual(data["package"], "v18/dist/fast-forward.zip")
        sources = {name: experiment(name)["cases"] for name in ("carry", "validation")}
        rows = data["cases"]
        self.assertEqual(set(rows), set(sources["carry"]) | set(sources["validation"]))
        for key, row in rows.items():
            with self.subTest(key=key):
                ref = sources[row["source"].removesuffix(".json")][key]
                self.assertTrue(row["current"] and row["reply"].strip())
                mark = row["follow_up"]
                self.assertIn(
                    mark, ("direct", "manual", "complete", "partial", "formula")
                )
                self.assertEqual(mark == "direct", ref["next"] is None)
                self.assertEqual(mark == "formula", key == "S1")
                if mark in ("complete", "partial"):
                    self.assertIn(".html", row["reply"])
                    self.assertNotEqual(
                        row["observed"]["first"], row["observed"]["next"]
                    )
                    self.assertRegex(row["file_sha256"], r"^[0-9a-f]{64}$")
                else:
                    self.assertNotIn("observed", row)
                    self.assertNotIn(".html", row["reply"])
        self.assertEqual(rows["C8N"]["follow_up"], "partial")
        self.assertEqual(rows["K4R"]["follow_up"], "manual")
        docs = (HERE / "README.md").read_text(encoding="utf-8")
        table = docs.split("## Retesting the public v18 download")[1].split("\n## ")[0]
        for name, caption in (
            ("carry", "first set, excluding Sheets"),
            ("validation", "independent set"),
        ):
            marks = [
                rows[k]["follow_up"]
                for k, ref in sources[name].items()
                if ref["next"] and k != "S1"
            ]
            score = f"{marks.count('complete')}/{len(marks)}"
            self.assertIn(f"| New batch in the {caption} | {score} |", table)
        direct = sum(row["follow_up"] == "direct" for row in rows.values())
        self.assertIn(f"without an extra file | {direct}/{direct} |", table)
        self.assertIn(f"Current requests | {len(rows)}/{len(rows)} |", table)
