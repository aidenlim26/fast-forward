"""Keep the published observations traceable. Never execute a stored response."""

import json
import unittest
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ARMS = ("ordinary", "v6", "v7_candidate")


def read(name: str) -> Any:
    return json.loads((HERE / "v7" / f"{name}.json").read_text(encoding="utf-8"))


class ObservationTests(unittest.TestCase):
    def test_comparison_table_matches_recorded_grades(self) -> None:
        cases = read("cases")
        data = read("observations")
        review = data["comparison"]
        self.assertEqual(set(review), {r["id"] for r in cases})
        for row in cases:
            item = review[row["id"]]
            self.assertEqual(set(item["replies"]), set(ARMS))
            self.assertTrue(set(item["pass"]) <= set(ARMS))
            self.assertTrue(set(item.get("practical_edge", [])) <= set(item["pass"]))
            for arm, reply in item["replies"].items():
                self.assertTrue(reply.strip())
                if "exact" in row:
                    self.assertEqual(
                        reply.strip() == row["exact"], arm in item["pass"], row["id"]
                    )

        text = (HERE / "README.md").read_text(encoding="utf-8")
        table = text.split("## v7 comparison")[1].split("###")[0].replace("**", "")
        groups = {"tech": "Engineering", "study": "Study", "decisions": "Decisions"}
        tasks = [r for r in cases if r["technique"] != "control"]
        for audience, title in groups.items():
            rows = [review[r["id"]] for r in tasks if r["audience"] == audience]
            self.check_row(table, title, rows)
        self.check_row(table, "Substantive requests", [review[r["id"]] for r in tasks])
        controls = [review[r["id"]] for r in cases if r["technique"] == "control"]
        self.check_row(table, "Direct-answer controls", controls)
        self.check_row(table, "Separate file tasks", list(data["workflows"].values()))

    def check_row(self, text: str, title: str, rows: list[dict[str, Any]]) -> None:
        totals = [sum(arm in row["pass"] for row in rows) for arm in ARMS]
        cells = [title] + [f"{n}/{len(rows)}" for n in totals]
        self.assertIn("| " + " | ".join(cells) + " |", text)

    def test_workflow_and_recheck_records(self) -> None:
        data = read("observations")
        jobs = read("workflows")
        self.assertEqual(set(data["workflows"]), {j["key"] for j in jobs})
        for job in jobs:
            observed = data["workflows"][job["key"]]
            self.assertEqual(set(observed["outputs"]), set(ARMS))
            for result in observed["outputs"].values():
                self.assertTrue(result["files"] and result["chat"])
                for name in [*job["files"], *result["files"]]:
                    self.assertFalse(Path(name).is_absolute())
                    self.assertNotIn("..", Path(name).parts)
        critical = {
            r["id"] for r in read("cases") if r["technique"] == "Critical path analysis"
        }
        extra = {r["id"] for r in read("handoffs")}
        self.assertTrue(critical.isdisjoint(extra))
        self.assertEqual(set(data["recheck"]), critical | extra | {"deadline"})
