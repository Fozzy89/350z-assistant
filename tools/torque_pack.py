"""Prepare the torque-bearing figures for visual matching of values to parts.

For every figure whose OCR shows tightening-torque values (or a torque legend):
  * OCR it a second time at a higher resolution and compare the readings,
  * render it, with a lettered tag drawn beside every torque value,
  * cut zoomed crops of readings that need a closer look,
  * bundle the page text (component lists) and write batches for the reviewers.

Usage (run with -I): python -I torque_pack.py <pdf dir> <build/fsm dir> [workers] [batch size]
"""
import json
import re
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import torque_lib  # noqa: E402

UNIT = re.compile(r"kg\s*-?\s*m\b|ft\s*-?\s*[lI]b|in\s*-?\s*[lI]b|N\s*[·.\-•*]\s*m\b", re.I)
DPI2 = 450
_engine = None
_docs = {}


def _init() -> None:
    global _engine
    import pymupdf
    from rapidocr import RapidOCR
    pymupdf.TOOLS.mupdf_display_errors(False)
    _engine = RapidOCR(params={
        "Global.log_level": "error", "Det.limit_side_len": 4500, "Det.limit_type": "max",
        "EngineConfig.onnxruntime.intra_op_num_threads": 2,
        "EngineConfig.onnxruntime.inter_op_num_threads": 1,
    })


def tag_name(i: int) -> str:
    letters = "ABCDEFGHJKLMNPQRSTUVWXYZ"   # no I or O: too easy to confuse with digits
    return letters[i] if i < len(letters) else letters[i // len(letters) - 1] + letters[i % len(letters)]


def _work(task: dict) -> dict:
    import cv2
    import numpy as np
    import pymupdf
    doc = _docs.get(task["pdf"])
    if doc is None:
        doc = _docs[task["pdf"]] = pymupdf.open(task["pdf"])
    page = doc[task["pdf_page"] - 1]
    rect = pymupdf.Rect(task["bbox"])
    out = {"key": task["key"]}

    # ---- second OCR pass at a different resolution -----------------------------------
    pix = page.get_pixmap(clip=rect, dpi=DPI2, colorspace=pymupdf.csRGB, alpha=False)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    res = _engine(img)
    items2 = []
    if res.boxes is not None:
        k = 300 / DPI2   # express positions in the 300-dpi frame of the first pass
        for box, txt, score in zip(res.boxes, res.txts, res.scores):
            xs = [float(p[0]) * k for p in box]
            ys = [float(p[1]) * k for p in box]
            items2.append({"t": txt, "s": round(float(score), 3), "x": round(min(xs)), "y": round(min(ys)),
                           "w": round(max(xs) - min(xs)), "h": round(max(ys) - min(ys))})
    second = torque_lib.find_torques(items2)
    out["second"] = second

    # ---- merge the two passes into one tagged list --------------------------------------
    first = task["first"]
    entries = []
    vals2 = [f for f in second if "nm" in f]
    used2 = set()

    def centre(f):
        return (f["x"] + f["w"] / 2, f["y"] + f["h"] / 2)

    for f in first:
        if "nm" not in f:
            entries.append({"kind": "fragment", "text": f["orphan_tail"], "box": [f["x"], f["y"], f["w"], f["h"]]})
            continue
        cx, cy = centre(f)
        best, best_d = None, 1e9
        for j, g in enumerate(vals2):
            if j in used2:
                continue
            gx, gy = centre(g)
            d = abs(gx - cx) + abs(gy - cy)
            if d < best_d and d < 1.5 * max(f["w"], 60):
                best, best_d = j, d
        e = {"kind": "value", "reading": torque_lib.fmt(f), "nm": f["nm"], "kgm": f["kgm"], "third": f["third"],
             "unit": f["unit3"], "box": [f["x"], f["y"], f["w"], f["h"]], "score": f["score"],
             "consistent": f["consistent"], "note": f.get("note", ""), "raw": f["raw"]}
        if best is None:
            e["second_reading"] = None
        else:
            used2.add(best)
            e["second_reading"] = torque_lib.fmt(vals2[best])
        e["agree"] = e["second_reading"] == e["reading"]
        e["check"] = bool(f.get("needs_look") or not f["consistent"] or not e["agree"] or f["score"] < 0.85)
        entries.append(e)
    for j, g in enumerate(vals2):
        if j not in used2:   # seen only by the second pass
            entries.append({"kind": "value", "reading": torque_lib.fmt(g), "nm": g["nm"], "kgm": g["kgm"],
                            "third": g["third"], "unit": g["unit3"], "box": [g["x"], g["y"], g["w"], g["h"]],
                            "score": g["score"], "consistent": g["consistent"], "note": "read only by the second OCR pass",
                            "raw": g["raw"], "second_reading": torque_lib.fmt(g), "agree": False, "check": True})
    frag_boxes = [e["box"] for e in entries if e["kind"] == "fragment"]
    for g in second:
        if "nm" in g:
            continue
        box = [g["x"], g["y"], g["w"], g["h"]]
        if not any(abs(box[0] - b[0]) < 40 and abs(box[1] - b[1]) < 40 for b in frag_boxes):
            entries.append({"kind": "fragment", "text": g["orphan_tail"], "box": box})
    entries.sort(key=lambda e: (round(e["box"][1] / 40), e["box"][0]))
    for i, e in enumerate(entries):
        e["tag"] = tag_name(i)
    out["entries"] = entries

    # ---- render: clean + tagged + crops -----------------------------------------------
    long_pt = max(rect.width, rect.height)
    dpi = int(min(300, max(150, 2400 / long_pt * 72)))
    scale = dpi / 300
    pix = page.get_pixmap(clip=rect, dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    base = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)[:, :, ::-1].copy()
    stem = Path(task["out_dir"]) / task["stem"]
    cv2.imwrite(str(stem) + ".png", base)
    tagged = base.copy()
    font = cv2.FONT_HERSHEY_SIMPLEX
    for e in entries:
        x, y, w, h = [v * scale for v in e["box"]]
        fs = 0.9
        (tw, th), _ = cv2.getTextSize(e["tag"], font, fs, 2)
        bw, bh = tw + 12, th + 14
        tx = x - bw - 5
        if tx < 0:
            tx = min(x + w + 5, tagged.shape[1] - bw)
        ty = max(0, min(y + h / 2 - bh / 2, tagged.shape[0] - bh))
        colour = (0, 0, 215) if e["kind"] == "value" else (200, 90, 0)
        cv2.rectangle(tagged, (int(tx), int(ty)), (int(tx + bw), int(ty + bh)), colour, -1)
        cv2.putText(tagged, e["tag"], (int(tx + 6), int(ty + bh - 7)), font, fs, (255, 255, 255), 2, cv2.LINE_AA)
        cv2.rectangle(tagged, (int(x - 3), int(y - 3)), (int(x + w + 3), int(y + h + 3)), colour, 2)
        e["tag_box_px"] = [int(x), int(y), int(w), int(h)]
    cv2.imwrite(str(stem) + "_tagged.png", tagged)
    out.update({"image": str(stem) + ".png", "image_tagged": str(stem) + "_tagged.png",
                "image_px": [tagged.shape[1], tagged.shape[0]], "render_dpi": dpi})
    crops = []
    for e in entries:
        if e["kind"] == "value" and not e["check"]:
            continue
        x, y, w, h = e["box"]
        k = 72 / 300
        pad = 46
        clip = pymupdf.Rect(rect.x0 + x * k - pad, rect.y0 + y * k - pad * 0.7,
                            rect.x0 + (x + w) * k + pad, rect.y0 + (y + h) * k + pad * 0.7) & rect
        cp = page.get_pixmap(clip=clip, dpi=500, colorspace=pymupdf.csRGB, alpha=False)
        path = f"{stem}_zoom_{e['tag']}.png"
        cp.save(path)
        e["zoom"] = path
        crops.append(path)
    out["crops"] = crops
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    import fsmlib
    from build_manual import SECTIONS
    pdf_dir, build = Path(sys.argv[1]), Path(sys.argv[2])
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    batch_size = int(sys.argv[4]) if len(sys.argv) > 4 else 13
    out_dir = build / "torque"
    (out_dir / "figs").mkdir(parents=True, exist_ok=True)
    (out_dir / "batches").mkdir(parents=True, exist_ok=True)
    pdfs = {p.stem.upper(): str(p) for p in pdf_dir.glob("*.pdf")}
    figures = json.loads((build / "figures.json").read_text(encoding="utf-8"))
    uses = {(sec, f["xref"]): f["uses"] for sec, figs in figures.items() for f in figs}

    # pages whose own text carries a torque legend (": N·m (kg-m, ft-lb)")
    pages, legend_pages = {}, set()
    for f in sorted((build / "pages").glob("*.json")):
        for page in json.loads(f.read_text(encoding="utf-8")):
            pages[(f.stem, page["pdf_page"])] = page
            for el in page["elements"]:
                if el["type"] == "p" and "N·m (kg-m" in el.get("text", "") and not re.search(r"\d\s*N·m", el["text"]):
                    legend_pages.add((f.stem, page["pdf_page"]))

    tasks, why = [], {"values": 0, "legend in figure": 0, "legend beside figure": 0}
    for line in (build / "ocr" / "figures.jsonl").open(encoding="utf-8"):
        rec = json.loads(line)
        if "items" not in rec:
            continue
        first = torque_lib.find_torques(rec["items"])
        has_unit = any(UNIT.search(it["t"]) for it in rec["items"])
        big = (rec["bbox"][2] - rec["bbox"][0]) >= 150 and len(rec["items"]) >= 3
        reason = ("values" if first else "legend in figure" if has_unit else
                  "legend beside figure" if (rec["section"], rec["pdf_page"]) in legend_pages and big else None)
        if not reason:
            continue
        why[reason] += 1
        key = f"{rec['section']}:{rec['xref']}"
        stem = f"{rec['section']}_p{rec['pdf_page']:03d}_{rec['fig_id'] or 'x' + str(rec['xref'])}"
        tasks.append({"key": key, "section": rec["section"], "xref": rec["xref"], "fig_id": rec["fig_id"],
                      "pdf": pdfs[rec["section"]], "pdf_page": rec["pdf_page"], "bbox": rec["bbox"],
                      "first": first, "reason": reason, "stem": stem, "out_dir": str(out_dir / "figs")})
    print(f"{len(tasks)} figures selected: {why}; pages with a torque legend in their own text: "
          f"{len(legend_pages)}", flush=True)

    cache = out_dir / "detail_cache.json"
    results = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else {}
    todo = [t for t in tasks if t["key"] not in results]
    if todo:
        with Pool(workers, initializer=_init) as pool:
            for n, res in enumerate(pool.imap_unordered(_work, todo, chunksize=2), 1):
                results[res["key"]] = res
                if n % 40 == 0 or n == len(todo):
                    print(f"  {n}/{len(todo)} figures prepared", flush=True)
        cache.write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")

    order = list(SECTIONS)
    tasks.sort(key=lambda t: (order.index(t["section"]) if t["section"] in order else 99, t["pdf_page"], t["xref"]))
    figs_out = []
    n_val = n_check = n_frag = n_disagree = 0
    for t in tasks:
        res = results[t["key"]]
        page = pages[(t["section"], t["pdf_page"])]
        text = fsmlib.page_to_markdown(page)
        nxt = pages.get((t["section"], t["pdf_page"] + 1))
        entries = res["entries"]
        n_val += sum(e["kind"] == "value" for e in entries)
        n_check += sum(e["kind"] == "value" and e["check"] for e in entries)
        n_disagree += sum(e["kind"] == "value" and not e["agree"] for e in entries)
        n_frag += sum(e["kind"] == "fragment" for e in entries)
        figs_out.append({
            "key": t["key"], "section": t["section"], "section_name": SECTIONS.get(t["section"], t["section"]),
            "page": page["label"] or f"{t['section']} p.{t['pdf_page']}", "pdf_page": t["pdf_page"],
            "fig_id": t["fig_id"], "topic": page["running"], "selected_because": t["reason"],
            "also_used_on": [u["label"] for u in uses.get((t["section"], t["xref"]), [])[1:]],
            "image_tagged": res["image_tagged"], "image_clean": res["image"], "image_px": res["image_px"],
            "tags": [({"tag": e["tag"], "kind": "torque value", "ocr_reading": e["reading"],
                       "second_ocr_reading": e["second_reading"], "needs_visual_check": e["check"],
                       "note": e["note"], "zoom_image": e.get("zoom")} if e["kind"] == "value" else
                      {"tag": e["tag"], "kind": "unread fragment", "ocr_text": e["text"],
                       "needs_visual_check": True, "zoom_image": e.get("zoom")}) for e in entries],
            "page_text": text[:6000],
            "next_page_text_start": fsmlib.page_to_markdown(nxt)[:1500] if nxt else "",
        })
    (out_dir / "figures_packed.json").write_text(json.dumps(
        {"figures": figs_out, "detail": results}, ensure_ascii=False, indent=1), encoding="utf-8")
    for old in (out_dir / "batches").glob("batch_*.json"):
        old.unlink()
    batches = [figs_out[i:i + batch_size] for i in range(0, len(figs_out), batch_size)]
    for i, batch in enumerate(batches, 1):
        (out_dir / "batches" / f"batch_{i:02d}.json").write_text(
            json.dumps(batch, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(figs_out)} figures, {n_val} torque values ({n_check} marked for a visual check, "
          f"{n_disagree} where the two OCR passes differ), {n_frag} unread fragments; {len(batches)} batches")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
