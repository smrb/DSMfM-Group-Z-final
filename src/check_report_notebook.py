"""Check that every Python chunk of the report also exists, with the same code, in the notebook.

Run from the root of the project:
    python src/check_report_notebook.py

The Quarto options of a chunk (lines starting with "#|") and empty lines at the start and
at the end of a chunk are not compared. Two chunks are not checked: the setup chunk of the
Quarto template and the chunk that reads the saved weather table (the notebook builds this
table itself before saving it).
(written with the help of AI)
"""

import difflib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "report" / "report.qmd"
NOTEBOOK = ROOT / "src" / "Final_Z.ipynb"
NOT_CHECKED = ["setup", "load-weather-table"]


def clean(code):
    lines = [line.rstrip() for line in code.splitlines() if not line.strip().startswith("#|")]
    while lines and lines[0] == "":
        lines.pop(0)
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def report_chunks():
    text = REPORT.read_text()
    # put the included sections in place, in the order of the report
    for name in re.findall(r"\{\{< include (\S+) >\}\}", text):
        text = text.replace("{{< include " + name + " >}}", (REPORT.parent / name).read_text())
    chunks = []
    for number, code in enumerate(re.findall(r"```\{python\}\n(.*?)```", text, flags=re.S), start=1):
        label = re.search(r"#\|\s*label:\s*(\S+)", code)
        label = label.group(1) if label else f"chunk {number} (no label)"
        chunks.append((label, clean(code)))
    return chunks


def notebook_cells():
    notebook = json.loads(NOTEBOOK.read_text())
    return [clean("".join(cell["source"])) for cell in notebook["cells"] if cell["cell_type"] == "code"]


cells = notebook_cells()
differences = 0
for label, code in report_chunks():
    if label in NOT_CHECKED:
        print(f"[not checked] {label}")
        continue
    if code in cells:
        print(f"[same]        {label} (notebook code cell {cells.index(code)})")
        continue
    differences += 1
    closest = difflib.get_close_matches(code, cells, n=1, cutoff=0)
    print(f"[DIFFERENT]   {label}")
    if closest:
        diff = difflib.unified_diff(closest[0].splitlines(), code.splitlines(), "notebook", "report", lineterm="")
        print("\n".join("      " + line for line in diff))

print()
print("Differences:", differences)
