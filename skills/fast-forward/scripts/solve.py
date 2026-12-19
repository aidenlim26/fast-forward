"""Check activity selection, task order or a decision over a range of demand. JSON in, JSON out."""

import json
import re
import sys
from typing import Any

Row = dict[str, Any]
LIMIT = 128 * 1024


def require(condition: Any, message: str) -> None:
    if not condition:
        raise ValueError(message)


def unique(items: list[tuple[str, Any]]) -> Row:
    result = dict(items)
    require(len(items) == len(result), "Duplicate JSON key")
    return result


def fields(data: Any, mandatory: str, optional: str = "") -> None:
    keys = set(mandatory.split())
    require(
        isinstance(data, dict) and keys <= data.keys() <= keys | set(optional.split()),
        f"Expected {mandatory}. Optional fields: {optional or 'none'}",
    )


def label(value: Any) -> str:
    if not (
        isinstance(value, str)
        and value == value.strip()
        and 1 <= len(value) <= 96
        and value.isprintable()
    ):
        raise ValueError("Use short, unambiguous labels without surrounding spaces")
    return value


def count(n: Any, low: int = 0, high: int = 1000000) -> int:
    require(
        type(n) is int and low <= n <= high, f"Expected whole number in {low}..{high}"
    )
    return int(n)


def labels(values: Any, low: int = 0, high: int = 64) -> list[str]:
    require(
        isinstance(values, list) and low <= len(values) <= high,
        f"Expected {low}..{high} labels",
    )
    result = [label(x) for x in values]
    require(len({x.casefold() for x in result}) == len(result), "Duplicate label")
    return result


def named_rows(values: Any, maximum: int) -> list[str]:
    require(
        isinstance(values, list)
        and 1 <= len(values) <= maximum
        and all(isinstance(r, dict) for r in values),
        f"Provide 1..{maximum} items",
    )
    return labels([x.get("name") for x in values])


def cover(data: Row) -> Row:
    """Inspect every candidate subset. Count setup once and evidence per activity."""
    fields(data, "kind needs options", "budget setup")
    needs = data["needs"]
    require(
        isinstance(needs, dict) and 1 <= len(needs) <= 40, "Use 1..40 required outcomes"
    )
    quotas = {label(key): count(val, 1, 16) for key, val in needs.items()}
    labels(list(quotas))
    setup = data.get("setup", {})
    require(isinstance(setup, dict), "Setup maps groups to minutes")
    prices = {label(k): count(v) for k, v in setup.items()}
    labels(list(prices))
    options = data["options"]
    names = named_rows(options, 16)
    n = len(names)
    required = 0
    conflicts = []
    masks = {key: 0 for key in quotas}
    costs = []
    setup_masks = {key: 0 for key in prices}
    for i, item in enumerate(options):
        fields(item, "name minutes covers", "required excludes setup")
        costs.append(count(item["minutes"]))
        require(
            type(item.get("required", False)) is bool, "Required must be true or false"
        )
        bit = 1 << i
        if item.get("required"):
            required |= bit
        for key in labels(item["covers"]):
            require(key in masks, "Use only outcomes from needs")
            masks[key] |= bit
        if "setup" in item:
            group = label(item["setup"])
            require(group in prices, "Unknown setup group")
            setup_masks[group] |= bit
        for other in labels(item.get("excludes", [])):
            require(other in names and other != names[i], "Invalid exclusion")
            conflicts.append(bit | (1 << names.index(other)))
    target = count(data["budget"]) if "budget" in data else None
    ranking: list[tuple[int, int, int]] = []
    feasible = 0
    for choices in range(1 << n):
        if choices & required != required or any(choices & c == c for c in conflicts):
            continue
        if any(
            (choices & masks[k]).bit_count() < amount for k, amount in quotas.items()
        ):
            continue
        minutes = sum(t for j, t in enumerate(costs) if choices & (1 << j))
        minutes += sum(prices[g] for g, m in setup_masks.items() if choices & m)
        feasible += 1
        candidate = (minutes, choices.bit_count(), choices)
        if len(ranking) < 2 or candidate < ranking[1]:
            ranking = sorted([*ranking, candidate])[:2]
    if not ranking:
        return {
            "status": "infeasible",
            "reason": "No permitted combination covers all requirements.",
        }
    cost, _, chosen = ranking[0]

    def selected(mask: int) -> list[str]:
        return [name for j, name in enumerate(names) if mask & (1 << j)]

    result: Row = {
        "status": "optimal" if target is None or target >= cost else "over_budget",
        "minutes": cost,
        "selected": selected(chosen),
        "coverage": {k: selected(chosen & mask) for k, mask in masks.items()},
        "setup": [k for k, m in setup_masks.items() if chosen & m],
        "valid_combinations": feasible,
        "alternative_minutes": ranking[1][0] if len(ranking) > 1 else None,
        "alternative": selected(ranking[1][2]) if len(ranking) > 1 else None,
    }
    if target is not None:
        result["margin"] = target - cost
    return result


def clock(value: Any) -> int:
    require(
        isinstance(value, str)
        and re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value),
        "Use a 24-hour time on one day, e.g. 09:00",
    )
    return int(value[:2]) * 60 + int(value[-2:])


def stamp(t: int) -> str:
    return f"{t // 60:02d}:{t % 60:02d}"


def order(data: Row) -> Row:
    """Every feasible order has an earliest realisation with no later finish."""
    fields(data, "kind start due tasks")
    start, due = clock(data["start"]), clock(data["due"])
    require(start < due, "Use one day and a deadline after the start")
    tasks = data["tasks"]
    names = named_rows(tasks, 9)
    n = len(names)
    opens, ends, durations = [], [], []
    resource: list[set[str]] = []
    requires: list[set[int]] = []
    for i, t in enumerate(tasks):
        fields(t, "name minutes", "owner after opens by")
        owner = t.get("owner", "You")
        workers = labels([owner] if isinstance(owner, str) else owner, 1, 8)
        resource.append({person.casefold() for person in workers})
        durations.append(count(t["minutes"], 1, 1439))
        opens.append(max(start, clock(t.get("opens", "00:00"))))
        ends.append(clock(t.get("by", "23:59")))
        parents = t.get("after", [])
        require(
            isinstance(parents, list) and len(parents) < n, "Use a list of task numbers"
        )
        ids = {count(p, 1, n) - 1 for p in parents}
        require(len(ids) == len(parents) and i not in ids, "Invalid prerequisite")
        requires.append(ids)
    left = set(range(n))
    while left:
        ready = {i for i in left if not left.intersection(requires[i])}
        require(ready, "Cyclic prerequisite")
        left -= ready
    you = [i for i, r in enumerate(resource) if "you" in r]
    overlaps = [{j for j in range(n) if resource[i] & resource[j]} for i in range(n)]
    # Enumerate only work orders that respect dependencies. Earlier placed
    # tasks on disjoint resources can still run concurrently.
    best: tuple[int, tuple[int, ...], list[int]] | None = None
    first: dict[int, int] = {}
    finish = [0] * n
    feasible = 0

    def visit(
        seq: tuple[int, ...], pending: set[int], first_you: int | None, elapsed: int
    ) -> None:
        nonlocal best, feasible
        if not pending:
            feasible += 1
            if first_you is not None:
                first[first_you] = min(first.get(first_you, 1440), elapsed)
            if best is None or elapsed < best[0]:
                best = (elapsed, seq, finish.copy())
            return
        for i in sorted(pending):
            if requires[i] & pending:
                continue
            begin = opens[i]
            for j in seq:
                if j in requires[i] or j in overlaps[i]:
                    begin = max(begin, finish[j])
            done = begin + durations[i]
            if done > ends[i]:
                continue
            finish[i] = done
            first_id = i if first_you is None and i in you else first_you
            visit((*seq, i), pending - {i}, first_id, max(elapsed, done))

    visit((), set(range(n)), None, start)
    if not best:
        return {
            "status": "infeasible",
            "reason": "No order fits the availability windows on this day, even without the final deadline.",
        }
    return timeline(
        best,
        start,
        due,
        names,
        ends,
        durations,
        overlaps,
        requires,
        you,
        first,
        feasible,
    )


def timeline(
    best: tuple[int, tuple[int, ...], list[int]],
    start: int,
    due: int,
    names: list[str],
    ends: list[int],
    durations: list[int],
    overlaps: list[set[int]],
    requires: list[set[int]],
    you: list[int],
    first: dict[int, int],
    feasible: int,
) -> Row:
    when, seq, finish = best
    latest = [min(t, due) - d for t, d in zip(ends, durations)]
    for pos in range(len(seq) - 1, -1, -1):
        i = seq[pos]
        for j in seq[pos + 1 :]:
            if i in requires[j] or j in overlaps[i]:
                latest[i] = min(latest[i], latest[j] - durations[i])
    possible = when <= due
    return {
        "status": "optimal" if possible else "late",
        "finish": stamp(when),
        "minutes": when - start,
        "margin": due - when,
        "latest_start_this_order": stamp(min(latest)) if possible else None,
        "first_action_finish": {
            names[i]: stamp(first[i]) if i in first else None for i in you
        },
        "valid_orders": feasible,
        "steps": [
            {
                "task": names[i],
                "start": stamp(finish[i] - durations[i]),
                "end": stamp(finish[i]),
                "latest_start": stamp(latest[i]) if possible else None,
            }
            for i in sorted(seq, key=lambda j: finish[j] - durations[j])
        ],
    }


def switching(data: Row) -> Row:
    """Sweep whole quantities. A winning choice can switch back at a batch boundary."""
    fields(data, "kind low high now options", "limit")
    low = count(data["low"])
    high = count(data["high"], low, min(low + 4999, 1_000_000))
    now = count(data["now"], low, high)
    limit = count(data["limit"], high=10**13) if "limit" in data else None
    names = named_rows(data["options"], 8)
    require(len(names) >= 2, "Compare at least two alternatives")
    offers = []
    for name, option in zip(names, data["options"]):
        fields(option, "name", "fixed each batch per_batch min max")
        require(
            ("batch" in option) == ("per_batch" in option),
            "Provide both batch size and cost per batch",
        )
        require(
            option.keys() & {"fixed", "each", "per_batch"},
            "Specify the cost, including zero",
        )
        minimum = count(option.get("min", 0))
        maximum = count(option.get("max", 1_000_000), minimum)
        offers.append(
            (
                name,
                minimum,
                maximum,
                count(option.get("fixed", 0)),
                count(option.get("each", 0)),
                count(option.get("batch", 1), 1),
                count(option.get("per_batch", 0)),
            )
        )
    feasible = set(names)
    always = set(names)
    ranges: list[Row] = []
    current: dict[str, int] = {}
    for n in range(low, high + 1):
        costs: dict[str, int] = {}
        for name, start, end, fixed, each, batch, per_batch in offers:
            if start <= n <= end:
                cost = fixed + each * n + per_batch * ((n + batch - 1) // batch)
                if limit is None or cost <= limit:
                    costs[name] = cost
        if n == now:
            current = costs
        least = min(costs.values(), default=None)
        winners = [key for key, value in costs.items() if value == least]
        feasible.intersection_update(costs)
        always.intersection_update(winners)
        if ranges and winners == ranges[-1]["best"]:
            ranges[-1]["to"] = n
        else:
            ranges.append({"from": n, "to": n, "best": winners})
    return {
        "now_costs": current,
        "ranges": ranges,
        "feasible_throughout": [k for k in names if k in feasible],
        "best_throughout": [k for k in names if k in always],
    }


def main() -> None:
    try:
        raw = sys.stdin.buffer.read(LIMIT + 1)
        require(len(raw) <= LIMIT, "Input exceeds 128 KiB")
        request = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
        solvers = {"cover": cover, "order": order, "switch": switching}
        require(
            isinstance(request, dict)
            and isinstance(request.get("kind"), str)
            and request["kind"] in solvers,
            "Use order, cover or switch",
        )
        result = solvers[request["kind"]](request)
        print(json.dumps(result, ensure_ascii=True))
    except (ValueError, UnicodeError, RecursionError) as error:
        print(f"Cannot solve: {error}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
