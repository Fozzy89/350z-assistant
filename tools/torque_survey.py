"""Survey the OCR output: which figures carry torque values, and how many pass the unit check.

Usage (run with -I): python -I torque_survey.py <ocr jsonl> [out json]
"""
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import torque_lib  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
path = Path(sys.argv[1])
figs, per_sec = [], collections.Counter()
n_fig = n_val = n_bad = n_orphan = 0
bad_examples, orphan_examples = [], []
with path.open(encoding="utf-8") as fh:
    for line in fh:
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "items" not in rec:
            continue
        n_fig += 1
        found = torque_lib.find_torques(rec["items"])
        vals = [f for f in found if "nm" in f]
        orphans = [f["orphan_tail"] for f in found if "orphan_tail" in f]
        if not vals and not orphans:
            continue
        bad = [f for f in vals if f.get("needs_look")]
        n_val += len(vals)
        n_bad += len(bad)
        n_orphan += len(orphans)
        per_sec[rec["section"]] += 1
        for f in bad[:2]:
            if len(bad_examples) < 14:
                bad_examples.append(f"{rec['section']} p{rec['pdf_page']} {rec['fig_id']}: {f['raw']!r}")
        for o in orphans[:1]:
            if len(orphan_examples) < 8:
                orphan_examples.append(f"{rec['section']} p{rec['pdf_page']} {rec['fig_id']}: {o!r}")
        figs.append({"section": rec["section"], "xref": rec["xref"], "fig_id": rec["fig_id"],
                     "pdf_page": rec["pdf_page"], "values": [torque_lib.fmt(f) for f in vals],
                     "inconsistent": [f["raw"] for f in bad], "orphans": orphans,
                     "min_score": min([f["score"] for f in vals], default=1.0)})
print(f"OCR records read: {n_fig}; figures with torque values: {len(figs)}; values: {n_val}; "
      f"failing unit check: {n_bad}; unpaired halves: {n_orphan}")
print("figures with torque by section:", dict(per_sec.most_common()))
print("unit-check failures:")
for f in figs:
    for raw in f["inconsistent"]:
        print(f"   {f['section']} p{f['pdf_page']} {f['fig_id']}: {raw!r}")
print("unpaired fragments:")
for f in figs:
    for raw in f["orphans"]:
        print(f"   {f['section']} p{f['pdf_page']} {f['fig_id']}: {raw!r}")
if len(sys.argv) > 2:
    figs.sort(key=lambda f: (f["section"], f["pdf_page"]))
    Path(sys.argv[2]).write_text(json.dumps(figs, indent=1, ensure_ascii=False), encoding="utf-8")
