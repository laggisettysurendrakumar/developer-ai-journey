"""Check inline relative links in the RAG course and its project documentation."""

from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
project = root / "projects"
docs = sorted(project.rglob("*.md")) + sorted((root / "study-materials" / "rag").glob("*.md"))
failures = []
count = 0
for doc in docs:
    fenced = False
    for number, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        if fenced:
            continue
        for raw in re.findall(r"\]\(([^()\s]+)\)", line):
            target = urlsplit(raw)
            if target.scheme or target.netloc or not target.path:
                continue
            path = (doc.parent / unquote(target.path)).resolve()
            count += 1
            if not path.is_relative_to(root) or not path.exists():
                failures.append(f"{doc.relative_to(root)}:{number}: {raw}")
if failures:
    raise SystemExit("\n".join(failures))
if not count:
    raise SystemExit("No project links were checked.")
print(f"Checked {count} relative links in {len(docs)} RAG and project Markdown files.")
