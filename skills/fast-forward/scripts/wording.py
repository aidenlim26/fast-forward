"""Spot literal wording to review. Report 1-based input positions only."""

import json
import re
import sys
import unicodedata

LIMIT = 256 * 1024
Words = tuple[str, ...]


def words(text: str) -> Words:
    plain = unicodedata.normalize("NFKC", text).casefold()
    return tuple(re.findall(r"[^\W_]+", plain))


def entries(items: list[tuple[str, object]]) -> dict[str, object]:
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("Use each field only once.")
    return result


def strings(value: object) -> list[str]:
    if not isinstance(value, list) or len(value) > 512:
        raise ValueError("Expected a list of up to 512 strings.")
    if any(not isinstance(x, str) or not words(x) for x in value):
        raise ValueError("Every entry needs at least one word.")
    return value


def check(payload: object) -> dict[str, list[int]]:
    if not isinstance(payload, dict) or payload.keys() - {
        "draft",
        "passages",
        "exclude",
    }:
        raise ValueError("Use draft and either passages or exclude.")
    text = payload.get("draft")
    if not isinstance(text, str) or not (draft := words(text)):
        raise ValueError("Supply a draft with at least one word.")
    passages = strings(payload.get("passages", []))
    excluded = strings(payload.get("exclude", []))
    if not passages and not excluded:
        raise ValueError("Supply passages or terms to check.")
    # Index short matches once per needed length, including a single word.
    index: dict[int, set[Words]] = {}
    padded = " " + " ".join(draft) + " "

    def occurs(seq: Words) -> bool:
        size = len(seq)
        if size == 0 or size > len(draft):
            return False
        if size > 5:
            return (" " + " ".join(seq) + " ") in padded
        if size not in index:
            index[size] = {draft[i : i + size] for i in range(len(draft) - size + 1)}
        return seq in index[size]

    def repeated(original: str) -> bool:
        seq = words(original)
        if any(occurs(seq[i : i + 5]) for i in range(len(seq) - 4)):
            return True
        for phrase in re.split(r"[.!?。！？\r\n]+", original):
            short = words(phrase)
            if len(short) < 5 and occurs(short):
                return True
        return False

    return {
        "review_passages": [i for i, v in enumerate(passages, 1) if repeated(v)],
        "review_terms": [i for i, v in enumerate(excluded, 1) if occurs(words(v))],
    }


def main() -> int:
    try:
        if len(sys.argv) != 1:
            raise ValueError("Use standard input only.")
        data = sys.stdin.buffer.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError("Limit input to 256 KiB.")
        result = check(json.loads(data.decode("utf-8"), object_pairs_hook=entries))
    except (ValueError, RecursionError):
        print(
            "Invalid wording check. Use UTF-8 JSON on stdin with draft and a nonempty list of passages or exclude terms. Limit input to 256 KiB.",
            file=sys.stderr,
        )
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
