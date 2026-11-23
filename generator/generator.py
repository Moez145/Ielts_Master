from pathlib import Path
import re

# Get the current script directory
BASE_DIR = Path(__file__).parent

# Reference structure file
structure_file = BASE_DIR / "ielts_backend.txt"

with open(structure_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

stack = []

for line in lines:
    line = line.rstrip()

    if not line.strip():
        continue

    # Calculate indentation level
    prefix = line[:len(line) - len(line.lstrip())]
    depth = len(re.findall(r"│   |    ", prefix))

    # Remove tree characters
    name = re.sub(r"^[│ ]*(├──|└──)\s*", "", line).strip()

    if not name:
        continue

    # Handle root directory
    if not stack:
        root = Path(name.rstrip("/"))
        root.mkdir(parents=True, exist_ok=True)
        stack.append(root)
        continue

    parent = stack[depth - 1]
    path = parent / name.rstrip("/")

    if name.endswith("/"):
        path.mkdir(parents=True, exist_ok=True)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)

    if name.endswith("/"):
        if len(stack) > depth:
            stack = stack[:depth]
        stack.append(path)

print("Project structure created successfully!")