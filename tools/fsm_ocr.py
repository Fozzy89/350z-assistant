"""OCR every distinct figure in the service manual (numbers inside figures are not text).

Usage (run with -I, the PDFs are downloaded data):
    python -I fsm_ocr.py <pdf dir> <figures.json> <out jsonl> [workers] [dpi]

Appends one JSON line per figure to <out jsonl>; figures already present are
skipped, so the run can be stopped and resumed.
"""
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

_engine = None
_docs = {}
_dpi = 300


def _init(dpi: int) -> None:
    global _engine, _dpi
    import pymupdf
    from rapidocr import RapidOCR
    pymupdf.TOOLS.mupdf_display_errors(False)
    _dpi = dpi
    _engine = RapidOCR(params={
        "Global.log_level": "error",
        "Det.limit_side_len": 3000,
        "Det.limit_type": "max",
        "EngineConfig.onnxruntime.intra_op_num_threads": 2,
        "EngineConfig.onnxruntime.inter_op_num_threads": 1,
    })


def _ocr_one(task: dict) -> dict:
    import numpy as np
    import pymupdf
    pdf = task["pdf"]
    doc = _docs.get(pdf)
    if doc is None:
        doc = _docs[pdf] = pymupdf.open(pdf)
    out = {"section": task["section"], "xref": task["xref"], "fig_id": task["fig_id"],
           "pdf_page": task["pdf_page"], "bbox": task["bbox"], "dpi": _dpi}
    try:
        page = doc[task["pdf_page"] - 1]
        rect = pymupdf.Rect(task["bbox"])
        pix = page.get_pixmap(clip=rect, dpi=_dpi, colorspace=pymupdf.csRGB, alpha=False)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
        t0 = time.time()
        res = _engine(img)
        items = []
        if res.boxes is not None:
            for box, txt, score in zip(res.boxes, res.txts, res.scores):
                xs = [float(p[0]) for p in box]
                ys = [float(p[1]) for p in box]
                items.append({"t": txt, "s": round(float(score), 3),
                              "x": round(min(xs)), "y": round(min(ys)),
                              "w": round(max(xs) - min(xs)), "h": round(max(ys) - min(ys))})
        out.update({"w": pix.width, "h": pix.height, "items": items,
                    "seconds": round(time.time() - t0, 2)})
    except Exception as exc:
        out["error"] = repr(exc)
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    pdf_dir, fig_path, out_path = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else max(1, (os.cpu_count() or 4) // 3)
    dpi = int(sys.argv[5]) if len(sys.argv) > 5 else 300

    pdf_by_section = {p.stem.upper(): str(p) for p in pdf_dir.glob("*.pdf")}
    figures = json.loads(fig_path.read_text(encoding="utf-8"))
    done = set()
    if out_path.exists():
        with out_path.open(encoding="utf-8") as fh:
            for line in fh:
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if "error" not in rec:
                    done.add((rec["section"], rec["xref"]))

    tasks = []
    for section, figs in figures.items():
        for fig in figs:
            if (section, fig["xref"]) in done:
                continue
            use = fig["uses"][0]
            tasks.append({"section": section, "xref": fig["xref"], "fig_id": fig["fig_id"],
                          "pdf": pdf_by_section[section], "pdf_page": use["pdf_page"],
                          "bbox": use["bbox"]})
    # big figures first so the long ones do not all land at the end
    tasks.sort(key=lambda t: -(t["bbox"][2] - t["bbox"][0]) * (t["bbox"][3] - t["bbox"][1]))
    print(f"{len(tasks)} figures to read ({len(done)} already done), {workers} workers, {dpi} dpi",
          flush=True)
    if not tasks:
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    t0, n, errors, boxes = time.time(), 0, 0, 0
    with out_path.open("a", encoding="utf-8") as fh, Pool(workers, initializer=_init, initargs=(dpi,)) as pool:
        for rec in pool.imap_unordered(_ocr_one, tasks, chunksize=4):
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
            errors += "error" in rec
            boxes += len(rec.get("items", []))
            if n % 200 == 0 or n == len(tasks):
                fh.flush()
                rate = n / (time.time() - t0)
                print(f"  {n}/{len(tasks)} figures, {boxes} text boxes, {errors} errors, "
                      f"{rate:.1f}/s, ~{(len(tasks) - n) / max(rate, 1e-6) / 60:.0f} min left", flush=True)
    print(f"done in {(time.time() - t0) / 60:.1f} min: {n} figures, {boxes} text boxes, {errors} errors")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
