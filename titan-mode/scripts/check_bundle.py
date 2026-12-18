"""Check local Markdown dependencies and list the Titan skill directories."""

import re
from pathlib import Path


def collect(entry):
    root = entry.parent.parent
    pending = [entry]
    visited = set()
    while pending:
        path = pending.pop()
        if path in visited:
            continue
        if root not in path.parents or not path.is_file():
            raise ValueError(f"Missing or external dependency {path}")
        visited.add(path)
        text = path.read_text(encoding="utf-8")
        if path.name == "SKILL.md":
            frontmatter = text.split("---", 2)
            if (len(frontmatter) != 3 or frontmatter[0].strip()
                    or f"name: {path.parent.name}" not in frontmatter[1].splitlines()
                    or not re.search(r"^description:\s*\S", frontmatter[1], re.M)):
                raise ValueError(f"Invalid skill metadata in {path}")
        for target in re.findall(r"\]\(([^)]+\.md)(?:#[^)]*)?\)", text):
            if "://" not in target:
                pending.append((path.parent / target).resolve())
    return visited


if __name__ == "__main__":
    titan = Path(__file__).resolve().parents[1]
    files = collect(titan / "SKILL.md")
    unlinked = set(titan.rglob("*.md")) - files
    if unlinked:
        raise SystemExit(f"Unlinked Titan instructions: {sorted(unlinked)}")
    for path in sorted(files):
        if path.name == "SKILL.md":
            print(path.parent.name)
