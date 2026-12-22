"""Build both editions from an explicit list of published resources."""
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
GUIDES = [
    "references/" + name + ".md" for name in (
        "field-guide", "judgment", "design-moves", "diagnostic-patterns",
        "structural-patterns", "show-the-work", "executive-argument",
        "company-model", "database", "project",
    )
]
FILES = [
    "SKILL.md", *GUIDES, "references/writing-index.md",
    "scripts/compare.py", "scripts/fieldwork.py",
    "examples/returns/evidence.md", "examples/returns/model.json",
    "examples/returns/recommendation.md",
    "examples/field-service/brief.md", "examples/field-service/recommendation.md",
    "examples/field-service/replay.md",
    *["examples/field-service/options/" + n + ".json"
      for n in ("hire", "rule", "split", "unit", "written")],
    *["examples/field-service/raw/" + n
      for n in ("aliases.csv", "jobs.csv", "rights.csv", "rules.json", "staff.csv", "work.csv")],
]


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    sources = {}
    for name in FILES:
        path = ROOT / name
        if path.resolve() != path:
            raise ValueError(f"Unexpected link in {name}")
        sources[name] = path.read_bytes()
    with ZipFile(out / "org-design.zip", "w", ZIP_DEFLATED) as archive:
        for name, data in sources.items():
            archive.writestr("org-design/" + name, data)

    sections = ["# Org design for chat\n\nUse this guide when asked for help organizing work. "
                "The scripts and example files mentioned below are optional and available "
                "in the [full repository](https://github.com/cpj-fyi/Org-Design)."]
    for name in ["SKILL.md", *GUIDES]:
        text = sources[name].decode("utf-8")
        if name == "SKILL.md":
            text = text.split("---\n", 2)[2]
        def link(match):
            label, target = match.groups()
            local = (ROOT / name).parent / target.split("#")[0]
            rel = local.resolve().relative_to(ROOT).as_posix()
            if rel in GUIDES:
                return f"{label} ({rel})"
            return f"[{label}](https://github.com/cpj-fyi/Org-Design/blob/main/{rel})"
        text = re.sub(r"\[([^\]]+)\]\((?!https?://)([^)]+)\)", link, text)
        sections.append("## " + name + "\n\n" + text.strip())
    (out / "org-design-chat.md").write_text("\n\n---\n\n".join(sections) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build(ROOT / "dist")
