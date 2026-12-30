"""Turn the two agreed torque reviews plus the recorded decisions into vision/<SEC>.json.

Usage (run with -I): python -I torque_finalize.py <build/fsm dir> [--open]

Reads   torque/reconcile.json   (run torque_reconcile.py first)
        torque/decisions.json   {figure key: {"title", "notes", "skip_values": reason,
                                 "values": {tag: {"part", "torque", "notes"} or {"drop": reason}},
                                 "add": [{"part", "torque", "notes"}], "replace": [...]}}
Writes  vision/<SEC>.json keyed by figure xref. Refuses (and lists) every value that is neither agreed by
both reviewers nor decided. --open also lists figures whose extra findings (untagged values,
always-replace parts) differ between the reviewers and are not decided.
"""
import collections
import json
import re
import sys
from pathlib import Path

NUM = re.compile(r"\d+(?:\.\d+)?")
TAGREF = re.compile(r"\s*\((?:see )?tags? [A-Z](?:(?:, | and |/)[A-Z])*(?:, [^()]*)?\)")
CALL = re.compile(r"\((\d{1,2}[A-Z]?)\)")


def full(printed: str) -> str:
    """'72.5 (7.4, 53)' -> '72.5 N·m (7.4 kg-m, 53 ft-lb)', unit worked out from the numbers. '' if they do not fit."""
    if "N·m" in printed and "kg-m" in printed:
        return printed
    m = re.fullmatch(r"\s*([\d.]+(?:\s*[-–]\s*[\d.]+)?)\s*\(\s*([\d.]+(?:\s*[-–]\s*[\d.]+)?)\s*[,\-–]\s*"
                     r"([\d.]+(?:\s*[-–]\s*[\d.]+)?)\s*\)\s*", printed.replace(" .", "."))
    if not m:
        return ""
    nm, kg, third = m.groups()
    a, k, t = (float(NUM.findall(x)[0]) for x in (nm, kg, third))
    if abs(a / 9.807 - k) > max(0.06 * k, 0.06):
        return ""
    for unit, factor in (("ft-lb", 0.7376), ("in-lb", 8.851)):
        if abs(a * factor - t) <= max(0.07 * t, 0.6):
            return f"{nm} N·m ({kg} kg-m, {third} {unit})"
    return ""


def key_of(part: str) -> str:
    calls = CALL.findall(part)
    return ",".join(sorted(calls)) if calls else re.sub(r"[^a-z]", "", part.lower())


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    build = Path(sys.argv[1])
    rec = json.loads((build / "torque" / "reconcile.json").read_text(encoding="utf-8"))
    dpath = build / "torque" / "decisions.json"
    dec = json.loads(dpath.read_text(encoding="utf-8")) if dpath.exists() else {}
    by_fig = collections.defaultdict(list)
    for v in rec["values"]:
        by_fig[v["key"]].append(v)
    out, open_items, extra = collections.defaultdict(dict), [], []
    n_rows = 0
    for fig in rec["figures"]:
        key = fig["key"]
        d = dec.get(key, {})
        rows = []
        if not d.get("skip_values"):
            for v in by_fig[key]:
                dv = d.get("values", {}).get(v["tag"])
                if dv and dv.get("drop"):
                    continue
                p1, p2 = v["p1"], v["p2"]
                if v["status"] != "agree" and not dv:
                    open_items.append(f"{key} {v['page']} tag {v['tag']}: {'; '.join(v['why'])}")
                    continue
                dv = dv or {}
                names = [p.get("applies_to") or "" for p in (p1, p2)]
                part = dv.get("part") or min((n for n in names if n), key=len, default="")
                seen = next((p.get("value_printed") for p in (p1, p2) if p.get("value_printed")), "")
                torque = dv.get("torque") or (full(seen) if v["flagged"] else full(v["ocr"]))
                if not part or not torque:
                    open_items.append(f"{key} {v['page']} tag {v['tag']}: no usable part or value "
                                      f"(ocr {v['ocr']!r}, seen {seen!r})")
                    continue
                note = dv.get("notes", "")
                if not dv and "medium" in (p1.get("confidence"), p2.get("confidence")):
                    note = "Which fastener this belongs to is not completely clear in the drawing; check the figure."
                    open_items.append(f"{key} {v['page']} tag {v['tag']}: medium confidence, needs a decision")
                part = TAGREF.sub("", part).strip()     # our own tag letters mean nothing to the reader
                rows.append({"part": part, "torque": torque, "notes": note})
            rows += [{"part": a["part"], "torque": full(a["torque"]) or a["torque"], "notes": a.get("notes", "")}
                     for a in d.get("add", [])]
        merged = []
        for r in rows:      # the same fastener and value printed twice in one drawing is one row
            if r not in merged:
                merged.append(r)
        n_rows += len(merged)
        untag = [u or [] for u in fig["untagged"]]
        if any(untag) and "add" not in d:
            extra.append(f"{key} {fig['page']} UNTAGGED p1={untag[0]} p2={untag[1]}")
        rep = [[str(x) for x in (r or [])] for r in fig["always_replace"]]
        keys = [{key_of(x): x for x in r} for r in rep]
        if "replace" in d:
            replace = d["replace"]
        else:
            replace = [x for k, x in keys[0].items() if k in keys[1]]
            if set(keys[0]) != set(keys[1]):
                extra.append(f"{key} {fig['page']} REPLACE only p1: {[keys[0][k] for k in keys[0] if k not in keys[1]]} "
                             f"only p2: {[keys[1][k] for k in keys[1] if k not in keys[0]]}")
        sec, xref = key.split(":")
        out[sec][xref] = {"title": d.get("title") or min(fig["title"], key=len), "kind": fig["kind"][0],
                          "rows": merged, "replace": replace,
                          "notes": " ".join(x for x in (d.get("skip_values", ""), d.get("notes", "")) if x)}
    vis = build / "vision"
    vis.mkdir(exist_ok=True)
    for sec, figs in out.items():
        (vis / f"{sec}.json").write_text(json.dumps(figs, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{sum(len(v) for v in out.values())} figures, {n_rows} torque rows written; {len(open_items)} values still open")
    for item in open_items:
        print("  OPEN", item)
    if "--open" in sys.argv:
        for item in extra:
            print("  EXTRA", item)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
