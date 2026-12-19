"""Compare time-based enumeration with the bundled order search."""

import itertools
import random
import runpy
import unittest
from pathlib import Path
from typing import Any

SCRIPT = Path(__file__).resolve().parents[1] / "skills/fast-forward/scripts/solve.py"
solve_order = runpy.run_path(str(SCRIPT))["order"]


def independently_place(tasks: list[dict[str, Any]]) -> int | None:
    """Try every integer start time for small tasks, without choosing an order."""
    best = None
    workers = [set(t["owner"]) for t in tasks]
    spaces = [
        range(int(t["opens"][-2:]), int(t["by"][-2:]) - t["minutes"] + 1) for t in tasks
    ]
    for starts in itertools.product(*spaces):
        ends = [s + t["minutes"] for s, t in zip(starts, tasks)]
        if any(
            ends[p - 1] > starts[i] for i, t in enumerate(tasks) for p in t["after"]
        ):
            continue
        if any(
            workers[i] & workers[j] and starts[i] < ends[j] and starts[j] < ends[i]
            for i, j in itertools.combinations(range(len(tasks)), 2)
        ):
            continue
        best = min(max(ends), best if best is not None else 1440)
    return best


class OrderComparisons(unittest.TestCase):
    def test_all_integer_placements_and_tied_orders(self) -> None:
        rng = random.Random(1887)
        outcomes = set()
        for _ in range(320):
            items = []
            for i in range(rng.randint(2, 4)):
                items.append(
                    {
                        "name": str(i),
                        "owner": rng.sample(
                            ["You", "Team", "Equipment"], rng.randint(1, 2)
                        ),
                        "minutes": rng.randint(1, 3),
                        "opens": f"09:0{rng.randint(0, 3)}",
                        "by": f"09:0{rng.randint(4, 9)}",
                        "after": [j for j in range(1, i + 1) if rng.random() < 0.25],
                    }
                )
            expected = independently_place(items)
            result = solve_order(
                {"kind": "order", "start": "09:00", "due": "09:06", "tasks": items}
            )
            outcomes.add(result["status"])
            if expected is None:
                self.assertEqual(result["status"], "infeasible", items)
                continue
            self.assertEqual(result["minutes"], expected, items)
            self.assertEqual(result["status"], "optimal" if expected <= 6 else "late")
            self.assertEqual(len(result["steps"]), len(items))
            if expected <= 6:
                latest = result["latest_start_this_order"]
                self.assertLessEqual(latest, result["steps"][0]["latest_start"])
                self.assertGreaterEqual(latest, "09:00")
        self.assertEqual(outcomes, {"infeasible", "late", "optimal"})

    def test_distinct_owners_and_first_action_tradeoff(self) -> None:
        request = {
            "kind": "order",
            "start": "09:00",
            "due": "09:40",
            "tasks": [
                {"name": "Rehearse", "minutes": 15},
                {"name": "Launch", "minutes": 3},
                {"name": "Export", "owner": "Computer", "minutes": 18, "after": [2]},
                {
                    "name": "Approval",
                    "owner": ["YOU", "Editor"],
                    "minutes": 5,
                    "after": [1, 3],
                    "opens": "09:20",
                    "by": "09:30",
                },
            ],
        }
        result = solve_order(request)
        self.assertEqual(result["finish"], "09:26")
        self.assertEqual(
            result["first_action_finish"],
            {"Launch": "09:26", "Rehearse": None, "Approval": None},
        )
        self.assertEqual(result["latest_start_this_order"], "09:04")
