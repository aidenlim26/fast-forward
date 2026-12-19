"""Check the actual ZIP and command-line build, without network or model calls."""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "fast-forward"
ZIP = ROOT / "dist/fast-forward.zip"
CLAUDE_ZIP = ROOT / "dist/fast-forward-claude-code.zip"
GUIDES = {p.name for p in (SKILL / "references").glob("*.md")}


class PackageTests(unittest.TestCase):
    def test_explicit_invocation(self) -> None:
        front, body = (
            (SKILL / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)
        )
        self.assertTrue(front.startswith("---\nname: fast-forward\n"))
        self.assertIn("license: MIT", front.splitlines())
        self.assertIn("explicitly requests Fast Forward", front)
        self.assertLess(len(body.split()), 800, "Keep the entry point short")
        policy = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertEqual(policy.count("policy:"), 1)
        self.assertEqual(policy.count("allow_implicit_invocation"), 1)
        self.assertTrue(
            policy.endswith("\npolicy:\n  allow_implicit_invocation: false\n")
        )
        self.assertIn("$fast-forward", policy)

    def test_router_links(self) -> None:
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text)
        self.assertEqual(len(links), 8)
        self.assertEqual(
            {target for _, target in links}, {"references/" + n for n in GUIDES}
        )
        for name, target in links:
            guide = (SKILL / target).read_text(encoding="utf-8")
            self.assertTrue(guide.startswith(f"# {name}\n"), target)
            self.assertIn("## Example", guide, target)

    def test_archive_matches_source_and_installs(self) -> None:
        expected = {
            "fast-forward/" + path.relative_to(SKILL).as_posix(): path
            for path in SKILL.rglob("*")
            if path.is_file()
        }
        expected["fast-forward/LICENSE"] = ROOT / "LICENSE"
        with ZipFile(ZIP) as archive, tempfile.TemporaryDirectory() as install:
            self.assertIsNone(archive.testzip())
            self.assertEqual(archive.namelist(), sorted(expected))
            for entry in archive.infolist():
                self.assertRegex(
                    entry.filename,
                    r"^fast-forward/(SKILL\.md|LICENSE|agents/openai\.yaml|references/[a-z-]+\.md)$",
                )
                self.assertEqual(entry.external_attr >> 16, 0o100644)
                self.assertEqual(
                    archive.read(entry), expected[entry.filename].read_bytes()
                )
            archive.extractall(install)
            self.assertEqual(len(expected), 11)
            for name, path in expected.items():
                self.assertEqual((Path(install) / name).read_bytes(), path.read_bytes())

    def test_claude_code_is_the_same_manual_skill(self) -> None:
        with ZipFile(ZIP) as base, ZipFile(CLAUDE_ZIP) as claude:
            self.assertEqual(base.namelist(), claude.namelist())
            for name in base.namelist():
                expected = base.read(name)
                if name == "fast-forward/SKILL.md":
                    marker = b"disable-model-invocation: true\n"
                    header = claude.read(name).split(b"\n---\n", 1)[0]
                    self.assertIn(marker.strip(), header.splitlines())
                    self.assertEqual(
                        claude.read(name).replace(marker, b"", 1), expected
                    )
                else:
                    self.assertEqual(claude.read(name), expected)

    def test_evaluation_fixtures(self) -> None:
        cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        self.assertGreaterEqual(len(cases), 24)
        self.assertGreaterEqual(sum("exact" in c for c in cases), 6)
        for case in cases:
            self.assertTrue(case["prompt"].strip() and case["check"].strip())


class BuildTests(unittest.TestCase):
    def setUp(self) -> None:
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.root = Path(sandbox.name)
        self.skill = self.root / "fast-forward"
        shutil.copytree(SKILL, self.skill)
        shutil.copyfile(ROOT / "LICENSE", self.root / "LICENSE")
        self.script = self.root / "tools/build.py"
        self.script.parent.mkdir()
        shutil.copyfile(ROOT / "tools/build.py", self.script)
        self.output = self.root / "dist/fast-forward.zip"

    def build(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-I", str(self.script)],
            cwd=self.root,
            check=False,
            capture_output=True,
            text=True,
            timeout=15,
        )

    def test_reproducible_from_clean_tree(self) -> None:
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            self.output.read_bytes(), ZIP.read_bytes(), "Run python3 tools/build.py"
        )
        self.assertEqual(
            (self.root / "dist" / CLAUDE_ZIP.name).read_bytes(), CLAUDE_ZIP.read_bytes()
        )
        self.assertEqual(self.build().returncode, 0)
        self.assertEqual(self.output.read_bytes(), ZIP.read_bytes())

    def test_rejects_unexpected_file_and_preserves_last_build(self) -> None:
        self.assertEqual(self.build().returncode, 0)
        old = self.output.read_bytes()
        (self.skill / "references/private.md").write_text("fixture", encoding="utf-8")
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("private.md", result.stderr)
        self.assertEqual(self.output.read_bytes(), old)

    def test_rejects_missing_guide(self) -> None:
        (self.skill / "references/resume-work.md").unlink()
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("resume-work.md", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_output_directory_link(self) -> None:
        (self.root / "dist").symlink_to(self.skill, target_is_directory=True)
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("dist", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_empty_file(self) -> None:
        (self.skill / "SKILL.md").write_bytes(b"")
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SKILL.md", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_symlink(self) -> None:
        file = self.skill / "SKILL.md"
        file.unlink()
        file.symlink_to(self.root / "LICENSE")
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SKILL.md", result.stderr)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
