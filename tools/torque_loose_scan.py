"""Loose scan: which figures might carry torque values the strict detector did not catch?"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
build = Path(sys.argv[1])
strict = {(f["section"], f["xref"]) for f in json.loads((build / "torque_figures.json").read_text(encoding="utf-8"))}
UNIT = re.compile(r"kg\s*-?\s*m\b|ft\s*-?\s*lb|in\s*-?\s*lb|N\s*[·.\-•*]\s*m\b", re.I)
PAIR = re.compile(r"\(\s*\d+(?:\.\d+)?(?:\s*[-–~]\s*\d+(?:\.\d+)?)?\s*[,;.]\s*\d+(?:\s*[-–~]\s*\d+)?\s*\)")
loose = {}
for line in (build / "ocr" / "figures.jsonl").open(encoding="utf-8"):
    rec = json.loads(line)
    if "items" not in rec:
        continue
    texts = [it["t"] for it in rec["items"]]
    unit = [t for t in texts if UNIT.search(t)]
    pair = [t for t in texts if PAIR.search(t)]
    if unit or pair:
        loose[(rec["section"], rec["xref"])] = (rec["pdf_page"], rec["fig_id"], unit[:3], pair[:4], len(texts))
extra = {k: v for k, v in loose.items() if k not in strict}
print(f"strict detector: {len(strict)} figures; loose scan: {len(loose)}; only in loose scan: {len(extra)}; strict but not loose: {len(strict - set(loose))}")
for (sec, xref), (pno, fid, unit, pair, n) in sorted(extra.items(), key=lambda kv: (kv[0][0], kv[1][0])):
    print(f"  {sec:<4} p{pno:<4} {fid or '-':<11} boxes={n:<4} unit={unit} pair={pair}")
# pages whose text layer has a torque legend or torque values
legend = collections.Counter()
inline = collections.Counter()
TQ = re.compile(r"\d+(?:\.\d+)?(?:\s*[-–]\s*\d+(?:\.\d+)?)?\s*N[·.]m\s*\(")
for f in sorted((build / "pages").glob("*.json")):
    for page in json.loads(f.read_text(encoding="utf-8")):
        for el in page["elements"]:
            txt = el.get("text", "") if el["type"] != "table" else " ".join(" ".join(r) for r in el["rows"])
            if "N·m (kg-m" in txt and not TQ.search(txt):
                legend[f.stem] += 1
            inline[f.stem] += len(TQ.findall(txt))
print("text-layer torque values (in the manual's own text) by section:", dict(inline.most_common()))
print("total text-layer torque values:", sum(inline.values()))
