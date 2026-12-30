"""List the body pages where the second extractor saw numbers that our text lacks.

Usage (run with -I): python -I crosscheck_report.py <build/fsm dir>
"""
import collections
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NUM_RE = re.compile(r"(?<![A-Za-z0-9.])\d+(?:[.,]\d+)*(?![A-Za-z0-9])")
in_header = 0
build = Path(sys.argv[1])
report = json.loads((build / "extract_report.json").read_text(encoding="utf-8"))
rows = [dict(row, section=sec) for sec, sec_rows in report.items() if isinstance(sec_rows, list)
        for row in sec_rows if isinstance(row, dict)]
front, body = [], []
cache = {}
for row in rows:
    if not row.get("numbers_missing"):
        continue
    sec = row["section"]
    if sec not in cache:
        cache[sec] = {p["pdf_page"]: p for p in json.loads((build / "pages" / f"{sec}.json").read_text(encoding="utf-8"))}
    page = cache[sec][row["pdf_page"]]
    is_front = not page["running"] and not any(e["type"] == "h1" for e in page["elements"])
    # the running page title is kept separately (it goes into the page heading), so its numbers are not lost
    missing = collections.Counter(row["missing"])
    missing.subtract(collections.Counter(NUM_RE.findall(page["running"] or "")))
    missing = {k: v for k, v in missing.items() if v > 0}
    if not missing:
        in_header += 1
        continue
    (front if is_front else body).append((sec, row["pdf_page"], page["label"], sum(missing.values()), missing))
print(f"pages whose only difference was the running page title (kept separately): {in_header}")
print(f"contents pages with differences: {len(front)} pages, {sum(r[3] for r in front)} numbers")
print(f"body pages with differences: {len(body)} pages, {sum(r[3] for r in body)} numbers")
for sec, pno, label, n, missing in sorted(body, key=lambda r: -r[3]):
    sample = ", ".join(f"{k}×{v}" if v > 1 else k for k, v in list(missing.items())[:14])
    print(f"  {sec:<4} p{pno:<4} {label:<8} {n:>3}  {sample}")
