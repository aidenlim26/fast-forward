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
SKILL = ROOT / "skills/fast-forward"
ZIP = ROOT / "dist/fast-forward.zip"
CLAUDE_ZIP = ROOT / "dist/fast-forward-claude-code.zip"
PORTABLE = ROOT / "dist/fast-forward.md"
TECHNIQUES = (
    "Constraint elimination",
    "Dependency elimination",
    "Knowledge compression",
    "Outcome substitution",
    "Work consolidation",
    "Premature optimisation detection",
    "Stopping criteria",
    "Critical path analysis",
    "Change impact analysis",
    "Weighted set cover",
    "Worked-example fading",
    "Task resumption",
    "Standard work",
    "Sensitivity analysis",
    "Root cause analysis",
    "Performance measurement",
    "Implementation intentions",
    "Mistake proofing",
)
GUIDES = {
    p.name
    for p in (SKILL / "references").glob("*.md")
    if p.name not in {"worksheets.md", "solve.md"}
}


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

    def test_method_disclosure_survives_every_distribution(self) -> None:
        """The portable build rewrites some routing rules. Preserve the reply rule."""
        source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        heading = "## First line of the reply"
        self.assertIn(heading, source)
        rule = source.split(heading, 1)[1].split("\n## ", 1)[0].strip()
        self.assertIn("**Fast Forward · ", rule)
        outputs = {PORTABLE.name: PORTABLE.read_text(encoding="utf-8")}
        for archive in (ZIP, CLAUDE_ZIP):
            with ZipFile(archive) as bundle:
                outputs[archive.name] = bundle.read("fast-forward/SKILL.md").decode()
        for name, body in outputs.items():
            with self.subTest(name=name):
                self.assertEqual(body.count(rule), 1)
                self.assertNotIn("Skip labels and extras.", body)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        methods = re.findall(r"\*\*Fast Forward · (.+?)\*\*", readme)
        self.assertTrue(methods)
        for method in methods:
            self.assertIn(method, TECHNIQUES)

    def test_decision_rules_reach_chat_and_both_installers(self) -> None:
        """Packaging swaps tool advice, never the actual decision and handoff."""
        source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        chunks = [
            source.split(start, 1)[1].split(end, 1)[0].strip()
            for start, end in (
                ("## Work backwards", "## Let the technique"),
                ("## Get the person", "## When the work"),
            )
        ]
        self.assertTrue(all(chunks))
        for archive in (ZIP, CLAUDE_ZIP):
            with ZipFile(archive) as bundle:
                skill = bundle.read("fast-forward/SKILL.md").decode()
                for rule in chunks:
                    self.assertEqual(skill.count(rule), 1, archive.name)
        portable = PORTABLE.read_text(encoding="utf-8")
        for rule in chunks:
            self.assertEqual(portable.count(rule), 1, PORTABLE.name)

    def test_session_and_reuse_rules_reach_all_downloads(self) -> None:
        source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        section = source.split("## When the work will change again", 1)[1]
        rules = section.split("For offline sessions,", 1)[0].strip()
        self.assertIn("minute ranges", rules)
        self.assertIn("without another chat", rules)
        copies = [PORTABLE.read_text(encoding="utf-8")]
        for archive in (ZIP, CLAUDE_ZIP):
            with ZipFile(archive) as bundle:
                copies.append(bundle.read("fast-forward/SKILL.md").decode())
        for copy in copies:
            self.assertEqual(copy.count(rules), 1)

    def test_readiness_checks_survive_packaging(self) -> None:
        """A missing group and an unsupported input must block false approval."""
        copies = {PORTABLE.name: PORTABLE.read_text(encoding="utf-8")}
        for package in (ZIP, CLAUDE_ZIP):
            with ZipFile(package) as bundle:
                copies[package.name] = bundle.read("fast-forward/SKILL.md").decode()
        for name, text in copies.items():
            with self.subTest(name=name):
                self.assertIn("match required identities", text)
                self.assertIn("impossible input", text)
        standard = (SKILL / "references/standard-work.md").read_text(encoding="utf-8")
        self.assertIn("open roster", standard)
        self.assertIn("first value outside", standard)

    def test_technique_list_matches_readme(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        listed = re.findall(
            r"\[([^\]]+)\]\(skills/fast-forward/references/([a-z-]+)\.md\)",
            readme,
        )
        guides = {
            (SKILL / "references" / path)
            .read_text(encoding="utf-8")
            .splitlines()[0]
            .removeprefix("# "): Path(path).stem
            for path in GUIDES
        }
        self.assertEqual(set(TECHNIQUES), set(guides))
        for name, filename in guides.items():
            self.assertIn((name, filename), listed)
        self.assertIn(f"{len(TECHNIQUES)} techniques", readme)

    def test_router_links(self) -> None:
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text)
        self.assertEqual([name for name, _ in links], list(TECHNIQUES))
        self.assertEqual(len(GUIDES), len(TECHNIQUES))
        self.assertEqual(
            {target for _, target in links}, {"references/" + n for n in GUIDES}
        )
        for name, target in links:
            guide = (SKILL / target).read_text(encoding="utf-8")
            self.assertTrue(guide.startswith(f"# {name}\n"), target)
            for section in (
                "## When to use it",
                "## Method",
                "## When to stop",
                "## Example",
            ):
                self.assertIn(section, guide, target)

    def test_archive_matches_source_and_installs(self) -> None:
        expected = {
            "fast-forward/" + path.relative_to(SKILL).as_posix(): path
            for path in SKILL.rglob("*")
            if path.is_file()
        }
        expected["fast-forward/LICENSE"] = ROOT / "LICENSE"
        with ZipFile(CLAUDE_ZIP) as archive, tempfile.TemporaryDirectory() as install:
            self.assertIsNone(archive.testzip())
            self.assertEqual(archive.namelist(), sorted(expected))
            for entry in archive.infolist():
                self.assertRegex(
                    entry.filename,
                    r"^fast-forward/(SKILL\.md|LICENSE|agents/openai\.yaml|references/[a-z-]+\.md|assets/(?:(?:style|measure|branches|session)\.css|sheet\.html|(?:common|copy|practice|deadline|compare|measure|branches|coverage|session)\.js)|scripts/(?:render|solve|wording)\.py)$",
                )
                self.assertEqual(entry.external_attr >> 16, 0o100644)
                self.assertEqual(
                    archive.read(entry), expected[entry.filename].read_bytes()
                )
            archive.extractall(install)
            self.assertEqual(len(expected), 3 + len(TECHNIQUES) + 19)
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

    def test_single_entry_point_and_plugin_metadata(self) -> None:
        self.assertEqual(
            list((ROOT / "skills").rglob("SKILL.md")), [SKILL / "SKILL.md"]
        )
        plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads(
            (ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8")
        )
        self.assertEqual(plugin["name"], "fast-forward")
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual(len(market["plugins"]), 1)
        entry = market["plugins"][0]
        self.assertEqual(entry["name"], plugin["name"])
        self.assertEqual(entry["source"], "./")
        self.assertEqual(entry["version"], plugin["version"])
        self.assertEqual(entry["skills"], ["./skills/fast-forward"])
        self.assertTrue((ROOT / entry["skills"][0] / "SKILL.md").is_file())

    def test_readme_points_to_the_skill_without_a_trial(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        introduction = readme.split("\n## ", 1)[0].lower()
        self.assertIn("skill library", introduction)
        self.assertIn(f"{len(TECHNIQUES)} productivity techniques", introduction)
        for item in (
            "dist/fast-forward.md",
            "dist/fast-forward.zip",
            "docs/install.md",
            "`$fast-forward`",
            "`/fast-forward`",
            "Use Fast Forward",
        ):
            self.assertIn(item, readme)
        for demo in (
            "## Try it",
            "## More examples",
            "## How does it compare",
            "dist/examples.zip",
            "Example response",
            "Short preview",
        ):
            self.assertNotIn(demo, readme)

    def test_documentation_links(self) -> None:
        pages = [
            ROOT / "README.md",
            ROOT / "tests/README.md",
            ROOT / "CHANGELOG.md",
            ROOT / "CONTRIBUTING.md",
            *(ROOT / "docs").glob("*.md"),
        ]
        for page in pages:
            text = page.read_text(encoding="utf-8")
            for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                if link.startswith(
                    "https://raw.githubusercontent.com/aidenlim26/fast-forward/main/"
                ):
                    destination = ROOT / link.split("/main/", 1)[1]
                elif link.startswith("https://"):
                    continue
                else:
                    destination = page.parent / link
                self.assertTrue(destination.resolve().is_relative_to(ROOT), link)
                self.assertTrue(
                    destination.exists(), f"{page.name} has a broken link to {link}"
                )

    def test_single_file_is_complete_and_needs_no_other_files(self) -> None:
        text = PORTABLE.read_text(encoding="utf-8")
        self.assertNotIn("references/", text)
        self.assertNotIn("disable-model-invocation:", text)
        self.assertNotIn("SKILL.md", text)
        self.assertNotIn("render.py", text)
        self.assertNotIn("wording.py", text)
        self.assertIn(
            "Check restricted wording against original passages directly", text
        )
        self.assertIn("first strict win", text)
        installed = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/worksheets.md", installed)
        self.assertTrue((SKILL / "references" / "worksheets.md").is_file())
        self.assertIn((ROOT / "LICENSE").read_text(encoding="utf-8").strip(), text)
        for guide in GUIDES:
            expected = (
                (SKILL / "references" / guide).read_text(encoding="utf-8").strip()
            )
            self.assertEqual(text.count(expected), 1, guide)

    def test_no_mode_commands(self) -> None:
        for path in [
            SKILL / "SKILL.md",
            ROOT / "README.md",
            PORTABLE,
            ROOT / "tests/cases.json",
        ]:
            content = path.read_text(encoding="utf-8").casefold()
            for toggle in ("chat only", "show why", "select only", "use obsidian"):
                self.assertNotIn(toggle, content, path)

    def test_evaluation_fixtures(self) -> None:
        cases = json.loads((ROOT / "tests/cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        self.assertGreaterEqual(len(cases), 44)
        self.assertGreaterEqual(sum("exact" in c for c in cases), 6)
        for case in cases:
            self.assertTrue(case["prompt"].strip() and case["check"].strip())

    def test_productivity_fixtures(self) -> None:
        self.check_coverage("productivity.json", TECHNIQUES[:7], 11)
        self.check_coverage("v7/cases.json", TECHNIQUES[:9], 13)
        self.check_coverage("benchmarks/diagnosis.json", ("Root cause analysis",), 1)
        self.check_coverage("benchmarks/protection.json", ("Mistake proofing",), 1)

    def check_coverage(
        self, file: str, techniques: tuple[str, ...], count: int
    ) -> None:
        rows = json.loads((ROOT / "tests" / file).read_text(encoding="utf-8"))
        self.assertEqual(len({r["id"] for r in rows}), len(rows))
        self.assertEqual(len({r["prompt"] for r in rows}), len(rows))
        for row in rows:
            self.assertTrue(row["prompt"].strip() and row["check"].strip(), row["id"])
            self.assertIn(row["audience"], ("tech", "study", "decisions"))
            if "exact" in row:
                self.assertTrue(row["exact"].strip(), row["id"])
            self.assertIn(row["technique"], (*techniques, "control"))
        for audience in ("tech", "study", "decisions"):
            methods = [r["technique"] for r in rows if r["audience"] == audience]
            self.assertTrue(set(techniques).issubset(methods), audience)
            self.assertGreaterEqual(methods.count("control"), 2, audience)
            self.assertGreaterEqual(
                len(methods) - methods.count("control"), count, audience
            )


class BuildTests(unittest.TestCase):
    def setUp(self) -> None:
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.root = Path(sandbox.name)
        self.skill = self.root / "skills/fast-forward"
        shutil.copytree(SKILL, self.skill)
        shutil.copyfile(ROOT / "LICENSE", self.root / "LICENSE")
        self.script = self.root / "scripts/build.py"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / "scripts/build.py", self.script)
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
            self.output.read_bytes(), ZIP.read_bytes(), "Run python3 scripts/build.py"
        )
        self.assertEqual(
            (self.root / "dist" / CLAUDE_ZIP.name).read_bytes(), CLAUDE_ZIP.read_bytes()
        )
        self.assertEqual(
            (self.root / "dist" / PORTABLE.name).read_bytes(), PORTABLE.read_bytes()
        )
        self.assertEqual(self.build().returncode, 0)
        self.assertEqual(self.output.read_bytes(), ZIP.read_bytes())

    def test_preserve_new_rules_next_to_both_tool_routes(self) -> None:
        """Changing a tool pointer must not discard its neighbouring advice."""
        path = self.skill / "SKILL.md"
        source = path.read_text(encoding="utf-8")
        rules = {
            "## Get the person": "Check the new capacity before assigning a slot.",
            "For offline sessions,": "Keep the original next to the replacement.",
        }
        for marker, rule in rules.items():
            self.assertEqual(source.count(marker), 1)
            source = source.replace(marker, f"{rule}\n\n{marker}")
        path.write_text(source, encoding="utf-8")
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        portable = (self.root / "dist" / PORTABLE.name).read_text(encoding="utf-8")
        for rule in rules.values():
            self.assertEqual(portable.count(rule), 1, rule)

    def test_rejects_unexpected_file_and_preserves_last_build(self) -> None:
        self.assertEqual(self.build().returncode, 0)
        old = self.output.read_bytes()
        (self.skill / "references/private.md").write_text("fixture", encoding="utf-8")
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("private.md", result.stderr)
        self.assertEqual(self.output.read_bytes(), old)

    def test_rejects_conflicting_policy_before_export(self) -> None:
        path = self.skill / "agents/openai.yaml"
        with path.open("a", encoding="utf-8") as f:
            f.write("  allow_implicit_invocation: true\n")
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("allow_implicit_invocation", result.stderr)
        self.assertFalse(self.output.exists())

    def test_blocked_last_target_leaves_previous_build_intact(self) -> None:
        self.assertEqual(self.build().returncode, 0)
        old = self.output.read_bytes()
        guide = self.skill / "references/work-consolidation.md"
        with guide.open("a", encoding="utf-8") as f:
            f.write("\nExtra example for a test.\n")
        last = self.output.with_name("fast-forward.md")
        last.unlink()
        last.mkdir()
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("fast-forward.md", result.stderr)
        self.assertEqual(self.output.read_bytes(), old, "Mixed release versions")
        self.assertTrue(last.is_dir())

    def test_late_write_failure_restores_previous_and_absent_outputs(self) -> None:
        self.assertEqual(self.build().returncode, 0)
        files = [self.output, self.output.with_name(PORTABLE.name)]
        old = [file.read_bytes() for file in files]
        absent = self.output.with_name(CLAUDE_ZIP.name)
        absent.unlink()
        (self.root / "LICENSE").write_text("Test change", encoding="utf-8")
        fault = """
from pathlib import Path
from runpy import run_path
import sys
original = Path.replace
def fail_last(path, target):
    if path.name == 'fast-forward.md':
        raise OSError('simulated replacement failure')
    return original(path, target)
Path.replace = fail_last
run_path(sys.argv[1], run_name='__main__')
"""
        result = subprocess.run(
            [sys.executable, "-I", "-c", fault, str(self.script)],
            check=False,
            cwd=self.root,
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("simulated replacement failure", result.stderr)
        self.assertEqual([file.read_bytes() for file in files], old)
        self.assertFalse(absent.exists())

    def test_rejects_output_file_link(self) -> None:
        self.output.parent.mkdir()
        source = self.skill / "SKILL.md"
        before = source.read_bytes()
        self.output.symlink_to(source)
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(self.output.name, result.stderr)
        self.assertTrue(self.output.is_symlink())
        self.assertEqual(source.read_bytes(), before)

    def test_rejects_missing_guide(self) -> None:
        (self.skill / "references/outcome-substitution.md").unlink()
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("outcome-substitution.md", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_output_directory_link(self) -> None:
        (self.root / "dist").symlink_to(self.skill, target_is_directory=True)
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("dist", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_missing_manual_invocation_policy(self) -> None:
        path = self.skill / "SKILL.md"
        path.write_bytes(
            path.read_bytes().replace(
                b"disable-model-invocation: true", b"disable-model-invocation: false"
            )
        )
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("disable-model-invocation", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_implicit_codex_policy(self) -> None:
        path = self.skill / "agents/openai.yaml"
        path.write_bytes(
            path.read_bytes().replace(
                b"allow_implicit_invocation: false", b"allow_implicit_invocation: true"
            )
        )
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("allow_implicit_invocation", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_broken_router_before_export(self) -> None:
        path = self.skill / "SKILL.md"
        path.write_bytes(
            path.read_bytes().replace(b"outcome-substitution.md", b"gone.md")
        )
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("guide links", result.stderr)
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
