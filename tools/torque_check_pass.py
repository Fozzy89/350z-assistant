"""Check that reviewer output files are complete. Usage: python -I torque_check_pass.py <torque dir>"""
import json, sys
from pathlib import Path
root = Path(sys.argv[1])
for b in sorted((root/"batches").glob("batch_*.json")):
    batch = json.loads(b.read_text(encoding="utf-8"))
    line = f"{b.stem}: {len(batch)} figs {sum(len(f['tags']) for f in batch)} tags"
    for p in ("pass1", "pass2"):
        f = root/p/b.name
        if not f.exists():
            line += f" | {p} MISSING"; continue
        try: d = {x["key"]: x for x in json.loads(f.read_text(encoding="utf-8"))}
        except Exception as e:
            line += f" | {p} BAD {e}"; continue
        bad = []
        for g in batch:
            x = d.get(g["key"])
            if x is None: bad.append(g["key"]+" absent"); continue
            want = sorted(t["tag"] for t in g["tags"]); got = sorted(str(v.get("tag")) for v in x.get("values") or [])
            if want != got: bad.append(f"{g['key']} tags {want} vs {got}")
        line += f" | {p} " + ("ok" if not bad else f"{len(bad)} PROBLEMS: " + "; ".join(bad[:4]))
    print(line)
