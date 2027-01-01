#!/usr/bin/env python3
"""Check every skill, then package each one as dist/<name>.zip.

    python3 scripts/build.py                          check and package
    python3 scripts/build.py --tools PATH/mcp-tools.ts  also check tool names

Standard library only. The Markdown-only zip holds one top-level folder named after the
skill, which is the layout Claude's upload expects.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Each zip must work alone, so every skill repeats shared/rules.md word for word.
# The company analysis has its own, longer version.
OWN_RULES = {"tradeidea"}


def check(skill: Path, tools: set) -> list:
    problems = []
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    if not match:
        return ["SKILL.md must start with name and description frontmatter"]
    name, description = match.groups()
    if name != skill.name:
        problems.append(f"name '{name}' does not match folder '{skill.name}'")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        problems.append("name must be 1-64 lowercase letters, digits or hyphens")
    if len(description) > 1024 or re.search(r"[<>]", description):
        problems.append("description must be at most 1,024 characters, without < or >")
    if re.search(r":\s", description) and description[0] not in "\"'":
        problems.append("description has ': ', which breaks YAML unless quoted")
    for link in re.findall(r"\]\((?!https?:)([^)#]+)\)", text):
        if not (skill / link).is_file():
            problems.append(f"broken link: {link}")
    rules = (ROOT / "shared" / "rules.md").read_text(encoding="utf-8")
    if skill.name not in OWN_RULES and rules not in text:
        problems.append("rules differ from shared/rules.md")
    if tools:
        everything = "\n".join(p.read_text(encoding="utf-8") for p in skill.rglob("*.md"))
        for used in sorted(set(re.findall(r"`((?:get|list|search|screen|compare)_[a-z_]+)`", everything))):
            if used not in tools:
                problems.append(f"unknown MCP tool: {used}")
    return problems


def package(skill: Path) -> Path:
    out = ROOT / "dist" / f"{skill.name}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(skill.rglob("*")):
            if path.is_file() and path.suffix == ".md" and not any(
                part.startswith(".") for part in path.relative_to(skill).parts
            ):
                archive.write(path, path.relative_to(skill.parent).as_posix())
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tools", type=Path, help="TradeIdea lib/mcp-tools.ts")
    args = parser.parse_args()
    tools = set()
    if args.tools:
        tools = set(re.findall(r"^\s*name: '([a-z_]+)'", args.tools.read_text(encoding="utf-8"), re.M))
        if not tools:
            print(f"no tool names found in {args.tools}")
            return 1
    failed = False
    for skill in sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md")):
        problems = check(skill, tools)
        if problems:
            failed = True
            print(f"FAIL {skill.name}")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"ok   {skill.name} -> {package(skill).relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
