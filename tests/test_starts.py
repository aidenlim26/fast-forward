"""Check the recorded comparison without executing any model-generated code."""

import hashlib
import json
import statistics
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = ("chat", "prompt", "skill")


class StartingWork(unittest.TestCase):
    def test_starting_work_and_saved_answers(self) -> None:
        report = json.loads(
            (HERE / "benchmarks/start.json").read_text(encoding="utf-8")
        )
        items = report["cases"]
        self.assertEqual(len(items), 18)
        ids = [row["id"] for row in items]
        self.assertEqual(len(set(ids)), 18)
        self.assertEqual(len(report["alternative"].split()), 39)
        rubric = {
            "rule": report["rules"],
            "cases": {
                row["id"]: {k: row[k] for k in ("task", "required", "start", "done")}
                for row in items
            },
        }
        raw = json.dumps(rubric, indent=2, ensure_ascii=False) + "\n"
        self.assertEqual(
            hashlib.sha256(raw.encode()).hexdigest(), report["rubric_sha256"]
        )
        for row in items:
            with self.subTest(case=row["id"]):
                self.assertCountEqual(row["order"], ARMS)
                self.assertCountEqual(row["replies"], ARMS)
                for reply in row["replies"].values():
                    self.assertTrue(reply.strip())
                valid = set(row["met"]["required"])
                self.assertLessEqual(valid, set(ARMS))
                for key, grade in row["met"].items():
                    self.assertLessEqual(set(grade), valid)
                    self.assertEqual(len(grade), len(set(grade)))
                    self.assertNotEqual(row[key], "-")
                if row["id"] in ("C1", "C3"):
                    for arm, reply in row["replies"].items():
                        self.assertEqual(reply.strip() == row["required"], arm in valid)
        docs = (HERE / "README.md").read_text(encoding="utf-8")
        tasks = [r for r in items if "start" in r["met"]]
        controls = [r for r in items if "start" not in r["met"]]
        self.assertEqual((len(tasks), len(controls)), (15, 3))
        for sample, field, label in (
            (tasks, "required", "Essential constraints"),
            (tasks, "start", "Can begin now"),
            (tasks, "done", "Work delivered on the first turn"),
            (controls, "required", "Direct requests"),
        ):
            cells = [
                f"{sum(a in row['met'][field] for row in sample)}/{len(sample)}"
                for a in ARMS
            ]
            self.assertIn("| " + " | ".join([label, *cells]) + " |", docs)
        lengths = [
            str(statistics.median(len(r["replies"][a].split()) for r in tasks))
            for a in ARMS
        ]
        self.assertIn("| Median words | " + " | ".join(lengths) + " |", docs)

    def test_real_handoff_constraint(self) -> None:
        # Minutes from 14:00. Slides fit inside the unattended build.
        builds = []
        for start in range(46):
            ready = start + 2 + 19
            slides_done = start + 2 + 14
            qa_done = max(20, ready) + 12
            package = max(slides_done, qa_done) + 7
            if qa_done <= 35 and package <= 45:
                builds.append((start, package))
        self.assertEqual(builds, [(0, 40), (1, 41), (2, 42)])
