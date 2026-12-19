"""Build the two skill ZIPs and a self-contained chat version from one source."""

import re
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/fast-forward"
DIST = ROOT / "dist"
GUIDES = (
    "constraint-elimination",
    "dependency-elimination",
    "knowledge-compression",
    "outcome-substitution",
    "work-consolidation",
    "premature-optimisation",
    "stopping-criteria",
)
FILES = {"SKILL.md", "agents/openai.yaml"} | {f"references/{g}.md" for g in GUIDES}
MANUAL_FLAG = b"disable-model-invocation: true\n"


def read_sources() -> dict[str, bytes]:
    licence = ROOT / "LICENSE"
    for path in (SKILL.parent, SKILL, licence):
        if path.is_symlink():
            raise ValueError(f"Refusing link: {path.relative_to(ROOT)}")

    files = {}
    for path in SKILL.rglob("*"):
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise ValueError(f"Unexpected file type: {path.relative_to(ROOT)}")
        if path.is_file():
            files[path.relative_to(SKILL).as_posix()] = path
    if diff := FILES.symmetric_difference(files):
        raise ValueError(f"Missing or unexpected files: {', '.join(sorted(diff))}")

    files["LICENSE"] = licence
    content = {}
    for name, path in files.items():
        data = path.read_bytes()
        if not data.decode("utf-8").strip() or b"\x00" in data:
            raise ValueError(f"Expected nonempty UTF-8 text: {name}")
        content[name] = data
    return content


def upload_version(content: dict[str, bytes]) -> dict[str, bytes]:
    """Strict upload validators reject the Claude Code extension."""
    source = content["SKILL.md"]
    header, separator, _ = source.partition(b"\n---\n")
    if (
        not separator
        or MANUAL_FLAG.strip() not in header.splitlines()
        or source.count(b"disable-model-invocation:") != 1
    ):
        raise ValueError("SKILL.md must set disable-model-invocation: true")
    if b"\n  allow_implicit_invocation: false\n" not in content["agents/openai.yaml"]:
        raise ValueError("Set allow_implicit_invocation: false in agents/openai.yaml")
    return {**content, "SKILL.md": source.replace(MANUAL_FLAG, b"", 1)}


def single_file(content: dict[str, bytes]) -> bytes:
    """Inline the seven guides in the same order as their selection table."""
    body = content["SKILL.md"].decode("utf-8").split("\n---\n", 1)[1].strip()
    links = re.findall(r"\[([^\]]+)\]\((references/[^)]+)\)", body)
    if [target for _, target in links] != [f"references/{g}.md" for g in GUIDES]:
        raise ValueError("Check guide links and ordering in SKILL.md")
    sections = []
    for title, target in links:
        guide = content[target].decode("utf-8").strip()
        if not guide.startswith(f"# {title}\n"):
            raise ValueError(f"Title mismatch in {target}")
        body = body.replace(f"[{title}]({target})", title)
        sections.append(guide)
    body = body.replace(
        "Read only the relevant guide.", "Use the relevant guide below."
    )
    sections.append("# Licence\n\n" + content["LICENSE"].decode("utf-8").strip())
    return ("\n\n".join([body, *sections]) + "\n").encode("utf-8")


def archive(content: dict[str, bytes]) -> bytes:
    buffer = BytesIO()
    with ZipFile(buffer, "w", compression=ZIP_STORED) as package:
        for name in sorted(content):
            entry = ZipInfo(f"fast-forward/{name}", date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, content[name])
    return buffer.getvalue()


def main() -> None:
    try:
        content = read_sources()
        packages = {
            "fast-forward.zip": archive(upload_version(content)),
            "fast-forward-claude-code.zip": archive(content),
            "fast-forward.md": single_file(content),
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
