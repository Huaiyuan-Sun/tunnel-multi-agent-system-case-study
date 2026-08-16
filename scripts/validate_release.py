from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
patterns = {
    "API key": re.compile(r"sk-[A-Za-z0-9_-]{12,}"),
    "Windows user path": re.compile(r"[A-Za-z]:\\Users\\"),
    "license endpoint": re.compile(r"\b\d{4,5}@(?:127\.0\.0\.1|localhost)\b"),
}
failures = []
for path in root.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    if path.suffix.lower() not in {".md", ".json", ".txt", ".cff", ".py", ".inp"} and path.name != "LICENSE":
        continue
    text = path.read_text(encoding="utf-8", errors="ignore")
    for label, pattern in patterns.items():
        if pattern.search(text):
            failures.append(f"{label}: {path.relative_to(root)}")
if failures:
    print("Sensitive-pattern check failed:")
    print("\n".join(failures))
    sys.exit(1)
print("Release validation passed.")
