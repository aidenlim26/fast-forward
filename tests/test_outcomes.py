"""Exercise the opt-in local report through the same command a reviewer runs."""

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPORT = Path(__file__).resolve().parents[1] / "scripts/outcomes.py"
FIELDS = ["id", "audience", "used", "met_brief", "worth_effort"]


class OutcomeTests(unittest.TestCase):
    def report(self, rows: list[list[str]]) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "reviews.csv"
            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(FIELDS)
                writer.writerows(rows)
            before = path.read_bytes()
            result = subprocess.run(
                [sys.executable, "-I", "-S", str(REPORT), str(path)],
                cwd=folder,
                capture_output=True,
                text=True,
                check=False,
                timeout=10,
            )
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual(list(Path(folder).iterdir()), [path])
            return result

    def test_each_condition_is_required(self) -> None:
        rows = [
            ["a", "tech", "yes", "yes", "yes"],
            ["b", "tech", "no", "yes", "yes"],
            ["c", "study", "yes", "no", "yes"],
            ["d", "study", "yes", "yes", "no"],
            ["e", "decisions", "yes", "", ""],
            ["f", "decisions", "no", "", ""],
        ]
        result = self.report(rows)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("all  1/6  16.67%  pending 1", result.stdout)
        self.assertIn("tech  1/2", result.stdout)
        self.assertIn("study  0/2", result.stdout)
        self.assertIn("decisions  0/2", result.stdout)

    def test_missing_outcomes_never_inflate_the_rate(self) -> None:
        rows = [[str(i), "tech", "yes", "yes", "yes"] for i in range(19)]
        rows.append(["19", "study", "", "", ""])
        result = self.report(rows)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("all  19/20  95.00%  pending 1", result.stdout)
        rows.append(["20", "study", "", "", ""])
        self.assertIn("all  19/21  90.48%  pending 2", self.report(rows).stdout)

    def test_rounding_cannot_imply_the_target_was_met(self) -> None:
        rows = [[str(i), "tech", "yes", "yes", "yes"] for i in range(208)]
        rows.extend([[str(i), "tech", "no", "", ""] for i in range(208, 219)])
        result = self.report(rows)
        self.assertEqual(result.returncode, 0)
        self.assertIn("all  208/219  94.98%", result.stdout)
        self.assertIn("misses 11", result.stdout)
        self.assertIn("below 95%", result.stdout)

    def test_reject_invalid_input_without_echoing_values(self) -> None:
        row = ["private", "tech", "yes", "yes", "yes"]
        for rows in (
            [],
            [row, row],
            [row[:-1]],
            [[*row, "extra"]],
            [[*row[:-1], "perhaps"]],
            [["", *row[1:]]],
            [["private", "other", *row[2:]]],
        ):
            with self.subTest(rows=len(rows)):
                result = self.report(rows)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("private", result.stderr + result.stdout)
                self.assertNotIn("Traceback", result.stderr)
                self.assertIn("error", result.stderr.lower())
