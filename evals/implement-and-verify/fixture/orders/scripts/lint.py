"""Fails on lines over 88 characters and functions over 25 lines in shop/."""

import ast
import sys
from pathlib import Path

MAX_LINE = 88
MAX_FUNCTION_LINES = 25

problems = []
for path in sorted(Path("shop").rglob("*.py")):
    text = path.read_text()
    for number, line in enumerate(text.splitlines(), 1):
        if len(line) > MAX_LINE:
            problems.append(f"{path}:{number}: line longer than {MAX_LINE}")
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            length = node.end_lineno - node.lineno + 1
            if length > MAX_FUNCTION_LINES:
                problems.append(
                    f"{path}:{node.lineno}: {node.name} has {length} lines"
                )
print("\n".join(problems) or "lint passed")
sys.exit(1 if problems else 0)
