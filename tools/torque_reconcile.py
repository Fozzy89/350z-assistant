"""Compare the two independent reviews of the torque diagrams, tag by tag.

Usage (run with -I): python -I torque_reconcile.py <build/fsm/torque dir> [--list]

Reads   batches/batch_NN.json, pass1/batch_NN.json, pass2/batch_NN.json
Writes  reconcile.json   one record per tagged value with both reviewers' answers and a status:
            agree     both reviewers name the same callouts (or, with no callouts, clearly the same part)
            review    anything else: different callouts, low confidence, a value read differently,
                      a value needing a visual check that the two did not read the same, a tag missing
        and per figure the untagged values / always-replace parts / note torques each reviewer reported.
"""
import json
import re
import sys
from pathlib import Path

NUM_RE = re.compile(r"\d+(?:\.\d+)?")
WORD_RE = re.compile(r"[a-z]{3,}")
STOP = {"the", "and", "for", "with", "bolt", "bolts", "nut", "nuts", "mounting", "securing", "screw", "screws",
        "that", "this", "side", "assembly", "unnumbered", "fastening", "fastener", "holding"}


def nums(text) -> tuple:
    return tuple(NUM_RE.findall(str(text or "")))


def callouts(v) -> frozenset:
    out = set()
    for c in v.get("callouts") or []:
        c = str(c).strip().upper()
        if c:
            out.add(c)
    return frozenset(out)


def words(text: str) -> set:
    return {w for w in WORD_RE.findall((text or "").lower()) if w not in STOP}


def similar(a: str, b: str) -> float:
    wa, wb = words(a), words(b)
    if not wa or not wb:
        return 0.0
    return len(wa & wb) / min(len(wa), len(wb))


def load(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"  cannot read {path.name}: {exc}")
        return {}
    return {f.get("key"): f for f in data if isinstance(f, dict)}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    root = Path(sys.argv[1])
    show = "--list" in sys.argv
    records, figures = [], []
    counts = {"agree": 0, "review": 0}
    pending = []
    for bpath in sorted((root / "batches").glob("batch_*.json")):
        p1p, p2p = root / "pass1" / bpath.name, root / "pass2" / bpath.name
        if not (p1p.exists() and p2p.exists()):
            pending.append(bpath.stem + (" (pass1 missing)" if not p1p.exists() else "")
                           + (" (pass2 missing)" if not p2p.exists() else ""))
            continue
        batch = json.loads(bpath.read_text(encoding="utf-8"))
        p1, p2 = load(p1p), load(p2p)
        short = [name for name, p in (("pass1", p1), ("pass2", p2)) if len(p) < len(batch)]
        if short:
            pending.append(f"{bpath.stem} ({' and '.join(short)} still being written)")
            continue
        for fig in batch:
            key = fig["key"]
            a, b = p1.get(key), p2.get(key)
            figrec = {"key": key, "batch": bpath.stem, "page": fig["page"], "fig_id": fig["fig_id"],
                      "topic": fig["topic"], "image_tagged": fig["image_tagged"], "image_clean": fig["image_clean"],
                      "also_used_on": fig.get("also_used_on") or [],
                      "title": [x.get("title", "") if x else "" for x in (a, b)],
                      "kind": [x.get("kind", "") if x else "" for x in (a, b)],
                      "untagged": [x.get("untagged_values") or [] if x else None for x in (a, b)],
                      "always_replace": [x.get("always_replace") or [] if x else None for x in (a, b)],
                      "noted_torques": [x.get("noted_torques") or [] if x else None for x in (a, b)],
                      "problems": [x.get("problems", "") if x else "" for x in (a, b)]}
            figures.append(figrec)
            va = {str(v.get("tag")): v for v in (a or {}).get("values") or []}
            vb = {str(v.get("tag")): v for v in (b or {}).get("values") or []}
            for tag in fig["tags"]:
                t = tag["tag"]
                x, y = va.get(t), vb.get(t)
                why = []
                if x is None or y is None:
                    why.append("missing in " + ("pass1" if x is None else "") + ("pass2" if y is None else ""))
                    x, y = x or {}, y or {}
                ca, cb = callouts(x), callouts(y)
                sim = similar(x.get("applies_to", ""), y.get("applies_to", ""))
                if ca != cb and (not ca or not cb) and sim >= 0.5:
                    pass    # an unnumbered fastener: one reviewer listed the part it secures, the other nothing
                elif ca != cb and (ca < cb or cb < ca) and sim >= 0.5:
                    pass    # same fastener; one reviewer also listed the part it threads into
                elif ca != cb:
                    why.append(f"callouts differ: {sorted(ca)} vs {sorted(cb)} (name similarity {sim:.2f})")
                elif not ca and sim < 0.5:
                    why.append(f"no callouts and names differ (similarity {sim:.2f})")
                elif ca and sim < 0.2:
                    why.append(f"same callouts but names differ (similarity {sim:.2f})")
                conf = [x.get("confidence", ""), y.get("confidence", "")]
                if "low" in conf:
                    why.append("low confidence")
                tag.setdefault("ocr_reading", tag.get("ocr_text") or ""); tag.setdefault("needs_visual_check", True)
                ocr = nums(tag["ocr_reading"])
                seen = [nums(v.get("value_printed")) for v in (x, y)]
                flagged = tag["needs_visual_check"] or tag["kind"] != "torque value"
                if flagged:
                    if not seen[0] or not seen[1]:
                        why.append("value needed a visual check but a reviewer gave no reading")
                    elif seen[0] != seen[1]:
                        why.append(f"reviewers read the value differently: {x.get('value_printed')} vs "
                                   f"{y.get('value_printed')}")
                else:
                    for s, v in zip(seen, (x, y)):
                        if s and s != ocr:
                            why.append(f"a reviewer read {v.get('value_printed')} where OCR read {tag['ocr_reading']}")
                if tag.get("second_ocr_reading") and nums(tag["second_ocr_reading"]) != ocr and not flagged:
                    why.append("the two OCR passes differ")
                status = "review" if why else "agree"
                counts[status] += 1
                records.append({"key": key, "page": fig["page"], "fig_id": fig["fig_id"], "tag": t,
                                "kind": tag["kind"], "ocr": tag["ocr_reading"], "ocr2": tag.get("second_ocr_reading"),
                                "flagged": flagged, "zoom": tag.get("zoom_image"), "status": status, "why": why,
                                "p1": {k: x.get(k) for k in ("applies_to", "callouts", "value_printed",
                                                             "confidence", "comment")},
                                "p2": {k: y.get(k) for k in ("applies_to", "callouts", "value_printed",
                                                             "confidence", "comment")}})
            extra = (set(va) | set(vb)) - {t["tag"] for t in fig["tags"]}
            if extra:
                print(f"  {key}: reviewers used tags that do not exist: {sorted(extra)}")
    (root / "reconcile.json").write_text(json.dumps({"values": records, "figures": figures}, indent=1,
                                                    ensure_ascii=False), encoding="utf-8")
    n_fig = len(figures)
    untag = sum(1 for f in figures if any(u for u in f["untagged"] if u))
    print(f"{n_fig} figures compared, {len(records)} tagged values: {counts['agree']} agree, "
          f"{counts['review']} to review; {untag} figures where a reviewer reported untagged values")
    if pending:
        print("not yet comparable:", ", ".join(pending))
    if show:
        for r in records:
            if r["status"] == "review":
                print(f"\n{r['key']} {r['page']} {r['fig_id']} tag {r['tag']}  OCR: {r['ocr']}")
                for w in r["why"]:
                    print(f"   - {w}")
                for p in ("p1", "p2"):
                    v = r[p]
                    print(f"   {p}: {v['applies_to']} {v['callouts']} [{v['confidence']}] "
                          f"value={v['value_printed']} :: {(v['comment'] or '')[:260]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
