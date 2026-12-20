"""Build the offline examples, separately from installable skill files."""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "dist" / "examples.zip"
EXAMPLES = (
    "deadline",
    "compare",
    "practice",
    "measure",
    "retry",
    "branches",
    "coverage",
    "session",
)
# Audited, replies to synthetic prompts. Keep them out of the installed skill.
SNAPSHOTS = ("turnout", "facilitators", "handoff", "release", "spanish")


def build(output: Path) -> None:
    if output.is_symlink():
        raise ValueError("Refusing to replace a symlink")
    with TemporaryDirectory(dir=output.parent) as tmp:
        temp = Path(tmp)
        with ZipFile(temp / "bundle.zip", "w", compression=ZIP_STORED) as bundle:
            for kind in EXAMPLES:
                name = kind + ".html"
                sample = ROOT / "tests" / "examples" / f"{kind}.json"
                raw = sample.read_bytes()
                expected = "practice" if kind == "retry" else kind
                if json.loads(raw)["kind"] != expected:
                    raise ValueError(f"Check example type: {kind}")
                subprocess.run(
                    [
                        sys.executable,
                        "-I",
                        "-B",
                        str(ROOT / "skills/fast-forward/scripts/render.py"),
                        name,
                    ],
                    cwd=temp,
                    input=raw,
                    timeout=10,
                    check=True,
                )
            for kind in EXAMPLES + SNAPSHOTS:
                name = kind + ".html"
                source = (
                    temp if kind in EXAMPLES else ROOT / "tests" / "examples" / "v16"
                )
                entry = ZipInfo("Fast Forward/" + name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                bundle.writestr(entry, (source / name).read_bytes())
        (temp / "bundle.zip").replace(output)


if __name__ == "__main__":
    build(ARCHIVE)
