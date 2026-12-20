"""Build the two skill ZIPs and a self-contained chat version from one source."""

import re
from io import BytesIO
from pathlib import Path
from shutil import copyfile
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
    "critical-path-analysis",
    "change-impact-analysis",
    "weighted-set-cover",
    "worked-example-fading",
    "task-resumption",
    "standard-work",
    "sensitivity-analysis",
    "root-cause-analysis",
    "performance-measurement",
    "implementation-intentions",
)
WORKSHEETS = {
    "references/worksheets.md",
    "references/solve.md",
    "scripts/render.py",
    "scripts/solve.py",
    "assets/sheet.html",
    "assets/style.css",
    "assets/common.js",
    "assets/copy.js",
    "assets/practice.js",
    "assets/deadline.js",
    "assets/compare.js",
    "assets/measure.js",
    "assets/measure.css",
    "assets/branches.js",
    "assets/coverage.js",
    "assets/session.js",
    "assets/session.css",
    "assets/branches.css",
}
FILES = (
    WORKSHEETS
    | {"SKILL.md", "agents/openai.yaml"}
    | {f"references/{g}.md" for g in GUIDES}
)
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
    config = content["agents/openai.yaml"]
    if (
        config.count(b"policy:") != 1
        or config.count(b"allow_implicit_invocation") != 1
        or not config.endswith(b"\npolicy:\n  allow_implicit_invocation: false\n")
    ):
        raise ValueError("Set allow_implicit_invocation: false in agents/openai.yaml")
    return {**content, "SKILL.md": source.replace(MANUAL_FLAG, b"", 1)}


def single_file(content: dict[str, bytes]) -> bytes:
    """Inline the guides in the same order as their selection table."""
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
    if body.count("`references/solve.md`") != 1:
        raise ValueError("Missing route calculator guide")
    first = body.index("For tight schedules, overlapping choices")
    body = (
        body[:first]
        + (
            "For competing plans, compare complete combinations including shared setup, "
            "required repetitions, scarce resources, changing quantities and availability. Use calculation tools "
            "if available. Check the plan against the brief before claiming a minimum.\n\n"
        )
        + body[body.index("## Get the person", first) :]
    )
    section = "## When the work will change again"
    if body.count(section) != 1 or body.count("`references/worksheets.md`") != 1:
        raise ValueError("Missing worksheet routing or its portable fallback")
    start = body.index(section)
    end = body.index("Keep drafts clean.", start)
    body = (
        body[:start]
        + section
        + """

For repeated manual work with a stable rule, return the current result first and leave a formula or tool that accepts the next batch without another chat when worthwhile. For observations, provide a ready table or sheet that calculates the result. Separate blanks and real zeros. When each ID should appear once, report missing, unexpected and repeated IDs separately. For variable lists test a different length and an input where matching counts hide an error. Test a changed input. For an uncertain schedule give the latest safe handoff, available delay and fallback or a recalculating plan. For recurring costs give an editable formula with totals and the first strict win. For offline practice give questions and a separate answer key only when permitted. When speed and understanding are both in doubt, preserve the first answer and retry unaided before feedback. Pair each step with a new example for a separate check at the original pace. Review unresolved steps first, then recoveries. Keep both results separate. After a break, check confirmed progress, use time remaining and give a handoff that preserves any missed cutoff. Let the user keep revised estimates or just the questions still to practise. For decisions made away from chat, give the checks in order. Match each observable result to the next action, including what to do if it is unknown. Keep typed responses private. Do not assume persistent storage. If your assistant can deliver files and one would save a repeated effort, create and check it. Prefer the reader's existing tool. Skip extras on one-off requests.

"""
        + body[end:]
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


def publish_local(packages: dict[str, bytes]) -> None:
    """Stage all three files and restore prior outputs on a failed replacement."""
    if DIST.is_symlink():
        raise ValueError("Refusing to write through a dist symlink")
    DIST.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=DIST) as tmp:
        stage = Path(tmp)
        saved = stage / "previous"
        saved.mkdir()
        for name, data in packages.items():
            target = DIST / name
            if target.is_symlink() or (target.exists() and not target.is_file()):
                raise ValueError(f"Unexpected output type: dist/{name}")
            if target.exists():
                copyfile(target, saved / name)
            (stage / name).write_bytes(data)

        written: list[str] = []
        try:
            for name in packages:
                (stage / name).replace(DIST / name)
                written.append(name)
        except OSError:
            for name in reversed(written):
                if (saved / name).exists():
                    (saved / name).replace(DIST / name)
                else:
                    (DIST / name).unlink()
            raise


def main() -> None:
    try:
        content = read_sources()
        packages = {
            "fast-forward.zip": archive(upload_version(content)),
            "fast-forward-claude-code.zip": archive(content),
            "fast-forward.md": single_file(content),
        }
        publish_local(packages)
        for name, data in packages.items():
            print(f"Wrote dist/{name} ({len(data)} bytes)")
    except (OSError, ValueError) as error:
        raise SystemExit(f"Build stopped. {error}") from error


if __name__ == "__main__":
    main()
