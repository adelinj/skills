#!/usr/bin/env python3
"""Checks that every skill is complete and listed where AGENTS.md says, and
that the working rules stay short."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_LINES = 100
MAX_DESCRIPTION = 300
MAX_RULES_TO_COPY = 4 * 1024
WORKING_RULES = ROOT / "docs/working-rules.md"


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    lines = match.group(1).splitlines() if match else []
    return dict(line.split(": ", 1) for line in lines if ": " in line)


def skill_problems(skill_file, listed, readme, version):
    folder = skill_file.parent
    path = folder.relative_to(ROOT).as_posix()
    text = skill_file.read_text()
    facts = frontmatter(text)
    description = facts.get("description", "")
    guide = ROOT / "docs" / f"{folder.relative_to(ROOT / 'skills')}.md"
    checks = {
        "its name differs from its folder": facts.get("name") == folder.name,
        "it has no description": bool(description),
        "its description holds ': ', which breaks YAML": ": " not in description,
        f"its description is over {MAX_DESCRIPTION} characters": len(description)
        <= MAX_DESCRIPTION,
        f"it is over {MAX_LINES} lines": len(text.splitlines()) <= MAX_LINES,
        "agents/openai.yaml is missing": (folder / "agents/openai.yaml").is_file(),
        "its guide in docs/ is missing": guide.is_file(),
        "README.md does not link it": f"({path}/SKILL.md)" in readme,
        "plugin.json does not list it": f"./{path}" in listed,
        f"its metadata version is not plugin.json's {version}":
            re.fullmatch(r'\{version: "' + re.escape(version) + r'"\}', facts.get("metadata", ""))
            is not None,
    }
    return [f"{path}: {problem}" for problem, passed in checks.items() if not passed]


FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")


def fenced_blocks(text):
    """The fenced blocks of a Markdown page, whatever their language, and
    whether the last one is left open."""
    blocks, lines, opening = [], None, ""
    for line in text.splitlines(keepends=True):
        fence = FENCE.match(line)
        if lines is None:
            if fence:
                lines, opening = [], fence.group(1)
        elif (fence and fence.group(1)[0] == opening[0]
              and len(fence.group(1)) >= len(opening) and not line[fence.end():].strip()):
            blocks.append("".join(lines))
            lines = None
        else:
            lines.append(line)
    return blocks, lines is not None


def rules_to_copy_size(path=WORKING_RULES):
    return sum(len(block.encode()) for block in fenced_blocks(path.read_text(encoding="utf-8"))[0])


def working_rules_problems(path=WORKING_RULES, limit=MAX_RULES_TO_COPY):
    """Every block on the page is text to copy: it must exist, close, and stay
    within the limit."""
    name = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
    if not path.is_file():
        return [f"{name} is missing"]
    blocks, left_open = fenced_blocks(path.read_text(encoding="utf-8"))
    size = sum(len(block.encode()) for block in blocks)
    problems = []
    if left_open:
        problems.append(f"{name}: a fenced block is never closed")
    if not blocks:
        problems.append(f"{name}: it has no fenced blocks of text to copy")
    if size > limit:
        problems.append(f"{name}: its text to copy is {size} bytes, over {limit}")
    return problems


def main():
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    listed, version = plugin["skills"], plugin["version"]
    readme = (ROOT / "README.md").read_text()
    skills = sorted((ROOT / "skills").glob("*/*/SKILL.md"))
    problems = [p for skill in skills for p in skill_problems(skill, listed, readme, version)]
    problems += [
        f"plugin.json lists {path}, which has no SKILL.md"
        for path in listed
        if not (ROOT / path / "SKILL.md").is_file()
    ]
    problems += working_rules_problems()
    if not skills:
        problems.append("no skills found")
    print("\n".join(problems) or (
        f"{len(skills)} skill(s) checked; working rules to copy: "
        f"{rules_to_copy_size()} of {MAX_RULES_TO_COPY} bytes"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
