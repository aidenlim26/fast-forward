"""Build both manual-invocation packages from a fixed, audited set of text files."""

from io import BytesIO
from itertools import chain
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "fast-forward"
DIST = ROOT / "dist"
FILES = {
    "SKILL.md",
    "agents/openai.yaml",
    "references/dependency-elimination.md",
    "references/knowledge-compression.md",
    "references/premature-optimisation.md",
    "references/resume-work.md",
    "references/shorter-route.md",
    "references/stopping-criteria.md",
    "references/verify-claim.md",
    "references/work-consolidation.md",
}


def read_sources() -> dict[str, bytes]:
    licence = ROOT / "LICENSE"
    for path in chain((SKILL, licence), SKILL.rglob("*")):
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise ValueError(f"Unexpected file type: {path.relative_to(ROOT)}")

    files = {
        p.relative_to(SKILL).as_posix(): p for p in SKILL.rglob("*") if p.is_file()
    }
    if diff := FILES.symmetric_difference(files):
        raise ValueError(f"Missing or unexpected files: {', '.join(sorted(diff))}")

    files["LICENSE"] = licence
    contents = {}
    for name, path in files.items():
        data = path.read_bytes()
        if not data.decode("utf-8").strip() or b"\x00" in data:
            raise ValueError(f"Expected nonempty UTF-8 text: {name}")
        contents[f"fast-forward/{name}"] = data
    return contents


def claude_code(content: dict[str, bytes]) -> dict[str, bytes]:
    key = "fast-forward/SKILL.md"
    header, separator, body = content[key].partition(b"\n---\n")
    if not separator or b"disable-model-invocation:" in header:
        raise ValueError("Expected portable SKILL.md frontmatter")
    manual = header + b"\ndisable-model-invocation: true" + separator + body
    return {**content, key: manual}


def build(content: dict[str, bytes]) -> bytes:
    buffer = BytesIO()
    with ZipFile(buffer, "w", compression=ZIP_STORED) as archive:
        for name in sorted(content):
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, content[name])
    return buffer.getvalue()


def main() -> None:
    try:
        content = read_sources()
        packages = {
            "fast-forward.zip": build(content),
            "fast-forward-claude-code.zip": build(claude_code(content)),
        }
        if DIST.is_symlink():
            raise ValueError("Refusing to write through a dist symlink")
        DIST.mkdir(exist_ok=True)
        with TemporaryDirectory(dir=DIST) as tmp:
            for name, data in packages.items():
                (Path(tmp) / name).write_bytes(data)
            for name, data in packages.items():
                (Path(tmp) / name).replace(DIST / name)
                print(f"Wrote dist/{name} ({len(data)} bytes)")
    except (OSError, ValueError) as error:
        raise SystemExit(f"Build stopped. {error}") from error


if __name__ == "__main__":
    main()
