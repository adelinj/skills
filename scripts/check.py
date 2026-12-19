#!/usr/bin/env python3
"""Checks that every skill is complete and listed where AGENTS.md says."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_LINES = 100
MAX_DESCRIPTION = 300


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
    if not skills:
        problems.append("no skills found")
    print("\n".join(problems) or f"{len(skills)} skill(s) checked")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
