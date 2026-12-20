"""Exercise the installed wording checker as an assistant would, via JSON on stdin."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class WordingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.script = ROOT / "skills/fast-forward/scripts/wording.py"

    def run_cli(self, text: bytes, *args: str) -> subprocess.CompletedProcess[bytes]:
        return subprocess.run(
            [sys.executable, "-I", "-B", str(self.script), *args],
            input=text,
            capture_output=True,
            timeout=5,
            check=False,
        )

    def check(
        self, payload: dict[str, object], passages: list[int], excluded: list[int]
    ) -> None:
        result = self.run_cli(json.dumps(payload).encode())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        self.assertEqual(
            json.loads(result.stdout),
            {
                "review_passages": passages,
                "review_terms": excluded,
            },
        )

    def test_unquoted_full_sentence_after_paraphrase(self) -> None:
        source = [
            "The door is stiff.",
            "I tugged it twice. The labels on the tubs have faded.",
        ]
        self.check(
            {
                "passages": source,
                "draft": "Two people said the labels on the tubs have faded.",
            },
            [2],
            [],
        )
        self.check(
            {
                "passages": source,
                "draft": "Two people had trouble reading worn tub labels.",
            },
            [],
            [],
        )

    def test_case_and_punctuation_and_complete_short_lines(self) -> None:
        self.check(
            {
                "passages": [
                    "No chairs! Room is otherwise fine.",
                    "One two three four five six seven.",
                ],
                "draft": "No chairs. They wrote TWO—three…four / five SIX.",
            },
            [1, 2],
            [],
        )

    def test_match_terms_on_word_boundaries(self) -> None:
        self.check(
            {
                "draft": "Annex A. Zoë gets a new desk in Meeting-room 6.",
                "exclude": ["Ann", "Zoe\u0308", "meeting room 6", "Room 60"],
            },
            [],
            [2, 3],
        )

    def test_short_fragments_and_long_restricted_terms(self) -> None:
        self.check(
            {
                "draft": " ".join(["old"] * 25000) + " The hall closes at nine today.",
                "passages": [
                    "New. " * 21000 + "No seats!",
                    "The hall closes at nine today.",
                ],
                "exclude": [
                    "the hall closes at nine today",
                    "the hall closes at nine tomorrow",
                ],
            },
            [2],
            [1],
        )

    def test_no_crossing_source_boundaries(self) -> None:
        self.check(
            {
                "draft": "Try the old blue button next.",
                "passages": ["Use it now and try the old", "blue button next to Send"],
            },
            [],
            [],
        )

    def test_rejects_unusable_input_without_echo_or_success(self) -> None:
        for bad in (
            b'{"draft":"secret"}',
            b'{"draft":"secret","exclude":"bad"}',
            b'{"draft":"secret","exclude":["  "]}',
            b'{"draft": "secret","exclude":[],"passages":[]}',
            b'{"passages":[3],"draft":"secret"}',
            b'{"passages":["hello"],"draft":"secret","unknown":true}',
            b'{"passages":["hello"],"draft":"secret","draft":"again"}',
            b'{"draft":"secret", "passages":["bad',
            b"\xffsecret",
            b"[" * 1050 + b"]" * 1050,
            b"x" * 270000,
        ):
            with self.subTest(size=len(bad)):
                result = self.run_cli(bad)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertNotIn(b"secret", result.stderr)
                self.assertNotIn(b"Traceback", result.stderr)

    def test_no_file_arguments_or_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            result = self.run_cli(
                b'{"draft":"abc","exclude":["abc"]}', str(Path(folder) / "out")
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(list(Path(folder).iterdir()), [])

    def test_both_archives_work_without_a_project(self) -> None:
        for filename in ("fast-forward.zip", "fast-forward-claude-code.zip"):
            with (
                tempfile.TemporaryDirectory() as folder,
                ZipFile(ROOT / "dist" / filename) as archive,
            ):
                archive.extractall(folder)
                self.script = Path(folder) / "fast-forward/scripts/wording.py"
                self.check(
                    {"draft": "The figure is twelve.", "exclude": ["twelve"]}, [], [1]
                )
