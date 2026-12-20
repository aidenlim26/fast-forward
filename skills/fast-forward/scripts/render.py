"""Build one offline worksheet from JSON on stdin. No dependencies or network."""

import argparse
import base64
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from typing import Any

ASSETS = Path(__file__).resolve().parents[1] / "assets"
LIMIT = 128 * 1024
KINDS = (
    "compare",
    "deadline",
    "practice",
    "measure",
    "branches",
    "coverage",
    "session",
)


def unique(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("Duplicate input key")
    return data


def record(data: Any, required: str, optional: str = "") -> None:
    keys = set(required.split())
    if (
        not isinstance(data, dict)
        or keys - data.keys()
        or data.keys() - keys - set(optional.split())
    ):
        extra = f" Optional: {optional}." if optional else ""
        raise ValueError(f"Expected these fields: {required}.{extra}")


def text(value: Any, field: str, length: int = 100) -> None:
    if (
        not isinstance(value, str)
        or not value.strip()
        or len(value) > length
        or re.search(r"[\x00-\x08\x0b-\x1f\x7f\ud800-\udfff]", value)
    ):
        raise ValueError(f"{field} needs 1–{length} readable characters")


def integer(value: Any, field: str, low: int, high: int) -> None:
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{field} must be an integer from {low} to {high}")


def clock(value: Any) -> str:
    if not isinstance(value, str) or not re.fullmatch(
        r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value
    ):
        raise ValueError("Use 24-hour times like 09:05 on one day")
    return value


def check_list(rows: Any, name: str, low: int, high: int) -> None:
    if not isinstance(rows, list) or not low <= len(rows) <= high:
        raise ValueError(f"{name} needs {low}–{high} items")


def validate_measurement(data: dict[str, Any]) -> None:
    record(data, "kind title mode outcome total groups rows")
    if data["mode"] not in ("percent", "rate"):
        raise ValueError("Use percent for a share or rate for output per unit")
    for key in ("outcome", "total"):
        text(data[key], key, 40)
    if data["outcome"].strip().casefold() == data["total"].strip().casefold():
        raise ValueError("Give the outcome and denominator different labels")
    groups = data["groups"]
    check_list(groups, "groups", 1, 2)
    for group in groups:
        text(group, "group", 50)
    if len({name.strip().casefold() for name in groups}) != len(groups):
        raise ValueError("Give the groups distinct names")
    check_list(data["rows"], "rows", 1, 24)
    names: set[str] = set()
    for row in data["rows"]:
        record(row, "name values", "note")
        text(row["name"], "observation", 60)
        key = row["name"].strip().casefold()
        if key in names:
            raise ValueError("Give each observation a different name")
        names.add(key)
        note = row.get("note", "")
        if note != "":
            text(note, "note", 180)
        check_list(row["values"], "values", len(groups), len(groups))
        for pair in row["values"]:
            check_list(pair, "outcome and total", 2, 2)
            for item in pair:
                if item is not None:
                    integer(item, "observation", 0, 1000000)
            count, total = pair
            if count is not None and total is not None:
                if total == 0 and count:
                    raise ValueError("An outcome needs a positive denominator")
                if data["mode"] == "percent" and count > total:
                    raise ValueError("A part cannot exceed the whole")


def validate_branches(data: dict[str, Any]) -> None:
    """Start with a question. Every choice must lead to an eventual action."""
    record(data, "kind title nodes")
    nodes = data["nodes"]
    check_list(nodes, "nodes", 3, 32)
    reachable = {1}
    for number, item in enumerate(nodes, 1):
        if number not in reachable:
            raise ValueError(f"Step {number} cannot be reached from the first question")
        if isinstance(item, dict) and "action" in item:
            record(item, "action detail", "draft")
            text(item["action"], "action", 180)
            text(item["detail"], "detail", 1000)
            if "draft" in item:
                text(item["draft"], "draft", 1800)
            continue
        record(item, "ask check choices")
        text(item["ask"], "ask", 180)
        text(item["check"], "check", 1000)
        choices = item["choices"]
        check_list(choices, "choices", 2, 6)
        seen: set[str] = set()
        destinations: set[int] = set()
        for choice in choices:
            record(choice, "when next")
            text(choice["when"], "when", 150)
            integer(choice["next"], "later step number", number + 1, len(nodes))
            label = " ".join(choice["when"].casefold().split())
            if label in seen or choice["next"] in destinations:
                raise ValueError(
                    f"Give step {number} distinct answers and destinations"
                )
            seen.add(label)
            destinations.add(choice["next"])
        reachable.update(destinations)


def validate(data: Any) -> None:
    if not isinstance(data, dict) or data.get("kind") not in KINDS:
        raise ValueError(
            "Unknown worksheet. Use compare, deadline, practice, measure, branches, coverage or session"
        )
    text(data.get("title"), "title")
    if data["kind"] == "session":
        record(data, "kind title result minutes steps")
        integer(data["minutes"], "minutes", 1, 1440)
        text(data["result"], "result")
        check_list(data["steps"], "steps", 2, 12)
        labels: set[str] = set()
        total = 0
        for step in data["steps"]:
            record(step, "label do minutes")
            text(step["label"], "label", 70)
            text(step["do"], "do", 650)
            integer(step["minutes"], "minutes", 1, 1440)
            labels.add(" ".join(step["label"].split()).casefold())
            total += step["minutes"]
        if len(labels) != len(data["steps"]):
            raise ValueError("Use a distinct label for each entry")
        if total != data["minutes"]:
            raise ValueError(f"Steps use {total} minutes. Match the session budget.")
    elif data["kind"] == "coverage":
        record(data, "kind title expected observed")
        for key in ("expected", "observed"):
            ids = data[key]
            check_list(ids, key, 1 if key == "expected" else 0, 1000)
            for identifier in ids:
                text(identifier, key, 120)
                if identifier != identifier.strip() or re.search(
                    r"[\t\r\n\u0085\u200b\u2028\u2029\ufeff]", identifier
                ):
                    raise ValueError(
                        "Use one ID per item without surrounding spaces or tabs"
                    )
        if len(set(data["expected"])) != len(data["expected"]):
            raise ValueError("Use distinct IDs for the required list")
    elif data["kind"] == "branches":
        validate_branches(data)
    elif data["kind"] == "measure":
        validate_measurement(data)
    elif data["kind"] == "practice":
        record(data, "kind title cards", "retryBeforeReveal")
        retry = data.get("retryBeforeReveal", False)
        if not isinstance(retry, bool):
            raise ValueError("retryBeforeReveal must be a boolean")
        check_list(data["cards"], "cards", 1, 60)
        seen: set[str] = set()
        pairs = 0
        for card in data["cards"]:
            record(card, "question answer", "hint fresh")
            if retry and "hint" in card:
                raise ValueError("Omit hints when using an unaided retry")
            if "hint" in card:
                text(card["hint"], "hint", 2500)
            group = [card]
            if "fresh" in card:
                if not retry:
                    raise ValueError("A fresh check needs retryBeforeReveal")
                record(card["fresh"], "question answer")
                group.append(card["fresh"])
                pairs += 1
            for item in group:
                for key in ("question", "answer"):
                    text(item[key], key, 2500)
                seen.add(" ".join(item["question"].split()).casefold())
        if pairs and (pairs != len(data["cards"]) or len(seen) != 2 * pairs):
            raise ValueError("Give every card its own distinct fresh question")
    elif data["kind"] == "compare":
        record(data, "kind title uses options")
        integer(data["uses"], "uses", 1, 1000000)
        check_list(data["options"], "options", 2, 2)
        for item in data["options"]:
            record(item, "name setup work review")
            text(item["name"], "option")
            for key in ("setup", "work", "review"):
                integer(item[key], key, 0, 1000000)
        if len({x["name"].strip().casefold() for x in data["options"]}) < 2:
            raise ValueError("Give the two options different names")
    else:
        record(data, "kind title start due tasks")
        if clock(data["due"]) <= clock(data["start"]):
            raise ValueError("Deadline must follow the start on the same day")
        check_list(data["tasks"], "tasks", 1, 40)
        for number, task in enumerate(data["tasks"], 1):
            record(task, "name minutes", "owner after opens by")
            text(task["name"], "task")
            text(task.get("owner", "You"), "owner", 60)
            integer(task["minutes"], "minutes", 1, 1440)
            parents = task.get("after", [])
            check_list(parents, "after", 0, number - 1)
            for parent in parents:
                integer(parent, "earlier task number", 1, number - 1)
            if len(set(parents)) != len(parents):
                raise ValueError("Duplicate prerequisite")
            if clock(task.get("opens", "00:00")) >= clock(task.get("by", "23:59")):
                raise ValueError("A task's availability must end after it opens")


def render(data: Any) -> str:
    validate(data)
    kind = data["kind"]

    def asset(name: str) -> str:
        return (ASSETS / name).read_text(encoding="utf-8")

    # Keep an inert, data-free shell inside the signed script. A browser export
    # always starts from this shell rather than a copy of a live document.
    styles = asset("style.css")
    if kind in ("measure", "branches", "session"):
        styles += asset(kind + ".css")
    frame = asset("sheet.html").replace("{{STYLE}}", styles)
    literal = (
        json.dumps(frame, ensure_ascii=True)
        .replace("<", r"\u003c")
        .replace(">", r"\u003e")
        .replace("{", r"\u007b")
    )
    code = "\n".join(
        [
            '"use strict";',
            "const sheetFrame = " + literal + ";",
            asset("copy.js"),
            asset("common.js"),
            asset(kind + ".js"),
        ]
    )
    digest = base64.b64encode(hashlib.sha256(code.encode()).digest()).decode()
    payload = json.dumps(
        data, ensure_ascii=True, allow_nan=False, separators=(",", ":")
    )
    payload = (
        payload.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    )
    parts = {
        "TITLE": html.escape(data["title"]),
        "PAYLOAD": payload,
        "HASH": digest,
        "APP": code,
    }
    # One substitution pass keeps marker-like input literal.
    return re.sub(r"\{\{([A-Z]+)\}\}", lambda m: parts[m[1]], frame)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("filename", help="New .html file in the current folder")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9 _-]{0,89}\.html", args.filename):
        parser.error("Use a new filename such as rehearsal.html in the current folder")
    try:
        raw = sys.stdin.buffer.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise ValueError("Worksheet exceeds 128 KiB")
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
        page = render(data).encode("utf-8")
        target = Path(args.filename)
        with target.open("xb") as out:
            out.write(page)
        print(f"Created {target} ({len(page)} bytes)")
    except FileExistsError:
        parser.error("File already exists. Choose a new filename.")
    except (UnicodeError, RecursionError, json.JSONDecodeError):
        parser.error("Provide one UTF-8 JSON object on stdin")
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
