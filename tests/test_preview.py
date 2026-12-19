"""Cross-check the recorded experiments. No model calls or execution of replies."""

import json
import unittest
from itertools import combinations
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ARMS = ("ordinary", "v7", "revision")


def experiment(name: str) -> dict[str, Any]:
    data: dict[str, Any] = json.loads(
        (HERE / "v8" / (name + ".json")).read_text(encoding="utf-8")
    )
    return data


def expect_counts(rows: list[dict[str, Any]], criterion: str) -> tuple[int, ...]:
    return tuple(sum(arm in r["met"][criterion] for r in rows) for arm in ARMS)


class PreviewTests(unittest.TestCase):
    def test_original_requests_and_grade_integrity(self) -> None:
        for name, count, controls in (
            ("opening", 24, 6),
            ("coverage", 15, 3),
            ("decision", 15, 3),
        ):
            data = experiment(name)
            self.assertRegex(data["version"], "^[0-9a-f]{40}$")
            self.assertRegex(data["sha256"], "^[0-9a-f]{64}$")
            rows = data["cases"]
            self.assertEqual(len(rows), count)
            self.assertEqual(len({r["id"] for r in rows}), count)
            self.assertEqual(len({r["prompt"] for r in rows}), count)
            self.assertEqual(sum(r["audience"] == "control" for r in rows), controls)
            for row in rows:
                with self.subTest(name=name, case=row["id"]):
                    answers, grades = row["replies"], row["met"]
                    self.assertEqual(set(answers), set(ARMS))
                    for key, arms in grades.items():
                        self.assertEqual(len(set(arms)), len(arms))
                        self.assertLessEqual(set(arms), set(ARMS))
                        if key in ("work", "edge"):
                            self.assertLessEqual(set(arms), set(grades["pass"]))
                    if "reply_order" in row:
                        self.assertCountEqual(row["reply_order"], ARMS)
                    for arm, response in answers.items():
                        self.assertTrue(response.strip())
                        if "exact" in row:
                            self.assertEqual(
                                response.strip() == row["exact"], arm in grades["pass"]
                            )

    def test_results_tables_separate_decisions_from_full_outcomes(self) -> None:
        text = (HERE / "README.md").read_text(encoding="utf-8")
        table = text.split("## v8 preview")[1].split("## The real-world target")[0]

        def check(label: str, rows: list[dict[str, Any]], field: str) -> None:
            cells = [f"{n}/{len(rows)}" for n in expect_counts(rows, field)]
            self.assertIn("| " + " | ".join([label, *cells]) + " |", table)

        for key in ("opening", "coverage", "decision"):
            cases = experiment(key)["cases"]
            rows = [case for case in cases if "work" in case]
            check(f"{key.title()} experiment, usable work completed", rows, "work")

        final = experiment("decision")["cases"]
        planning = [row for row in final if "first" in row["met"]]
        self.assertEqual(len(planning), 11)
        check("Decisive information in the first sentence", planning, "first")
        check("Same information by 25 words", planning, "words_25")
        check("Full answers meeting the planning brief", planning, "pass")
        check(
            "Separate two-audience draft",
            [row for row in final if row["id"] == "D4"],
            "pass",
        )
        check(
            "Direct answers with format restrictions",
            [r for r in final if r["audience"] == "control"],
            "pass",
        )

    def test_followup_compares_the_same_tasks(self) -> None:
        previous = {r["id"]: r for r in experiment("decision")["cases"]}
        data = experiment("followup")
        self.assertEqual(len(data["alternative_prompt"].split()), 39)
        cases = data["cases"]
        self.assertEqual(len(cases), 25)
        self.assertEqual(len({r["id"] for r in cases}), 25)
        self.assertEqual({r["id"] for r in cases if r.get("repeat")}, set(previous))
        for row in cases:
            self.assertTrue(row.get("repeat") or row["prompt"].strip())
            self.assertTrue(row["reply"].strip() and row["alternative_reply"].strip())
            first = previous.get(row["id"], {}).get("exact")
            if first:
                self.assertEqual(row["reply"].strip(), first)
                self.assertEqual(row["alternative_reply"].strip(), first)
        self.assertEqual(sum(row.get("decision_first", False) for row in cases), 11)
        self.assertEqual(
            sum(row.get("alternative_decision_first", False) for row in cases), 10
        )

    def test_try_it_is_the_measured_short_prompt(self) -> None:
        readme = (HERE.parent / "README.md").read_text(encoding="utf-8")
        trial = (
            readme.split("## Try it", 1)[1].split("```text", 1)[1].split("```", 1)[0]
        )
        self.assertEqual(
            " ".join(trial.split()), experiment("followup")["alternative_prompt"]
        )

    def test_private_figures_and_derived_values(self) -> None:
        old = {r["id"]: r for r in experiment("decision")["cases"]}
        self.assertIn("940", old["D4"]["replies"]["revision"])
        rows = {r["id"]: r for r in experiment("followup")["cases"]}
        for key in ("reply", "alternative_reply"):
            for case, forbidden in (
                ("D4", ("940", "140")),
                ("X1", ("1185", "185")),
                ("X4", ("Julie", "exam", "accommodation")),
                ("X6", ("730", "270")),
            ):
                for token in forbidden:
                    reply = rows[case][key].lower().replace(",", "")
                    self.assertNotIn(token.lower(), reply, (key, case))
            finance, students = rows["X2"][key].split("**Students**")
            for value in ("980", "130"):
                self.assertIn(value, finance)
                self.assertNotIn(value, students)
            for value in ("420", "600", "180"):
                self.assertIn(value, rows["X5"][key])

    def test_practice_example_compares_every_combination(self) -> None:
        # G = graph, S = source, T = theory, C = counterexample, J = judgement
        options = [
            ("GST", 14),
            ("TCJ", 13),
            ("GC", 8),
            ("SJ", 8),
            ("T", 5),
            ("GSTCJ", 30),
        ]
        times = {
            subset: sum(options[q - 1][1] for q in subset)
            for count in range(1, 7)
            for subset in combinations(range(1, 7), count)
            if set("".join(options[q - 1][0] for q in subset)) == set("GSTCJ")
        }
        best = min(times.values())
        self.assertEqual(best, 21)
        self.assertEqual(
            [s for s, minutes in times.items() if minutes == best], [(3, 4, 5)]
        )
        self.assertEqual(min(v for k, v in times.items() if len(k) == 2), 27)
        self.assertEqual(times[6,] - best, 9)
        example = (HERE.parent / "docs" / "examples.md").read_text(encoding="utf-8")
        self.assertIn(f"all five skills in {best} minutes", example)


if __name__ == "__main__":
    unittest.main()
