"""Extract every page of every service-manual PDF into a structured page model.

Usage (run with -I, the PDFs are downloaded data):
    python -I fsm_extract.py <pdf dir> <out dir> [pdftotext exe] [--only EM,LU]
(--only re-reads just those sections and merges them into the existing figures/report files)

Writes  <out dir>/pages/<SECTION>.json   one list of page models per section
        <out dir>/figures.json           every distinct figure and where it appears
        <out dir>/extract_report.json    per-page cross-check against a second extractor

Cross-check: the numbers on each page are compared with the numbers poppler's
pdftotext (an independent PDF engine) reads from the same page. Numbers that
pdftotext sees and this extractor does not are reported as "missing".
"""
import collections
import json
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")   # one thread per worker; the work is split by page instead
import re
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pymupdf  # noqa: E402

import fsmlib  # noqa: E402

OVERRIDES = json.loads(Path(__file__).with_name("table_overrides.json").read_text(encoding="utf-8"))
NUM_RE = re.compile(r"(?<![A-Za-z0-9.])\d+(?:[.,]\d+)*(?![A-Za-z0-9])")
UNSUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")


def page_numbers(text: str) -> collections.Counter:
    return collections.Counter(n.rstrip(".,") for n in NUM_RE.findall(text.translate(UNSUP)))


def merge(parts: list[dict]) -> dict:
    """Join the page ranges of one section again (parts come in page order)."""
    out = parts[0]
    for part in parts[1:]:
        for key in ("models", "report", "errors"):
            out[key] = out[key] + part[key]
        out["pages"] += part["pages"]
        out["glyphs"] = dict(collections.Counter(out["glyphs"]) + collections.Counter(part["glyphs"]))
        for xref, fig in part["figures"].items():
            have = out["figures"].setdefault(xref, fig)
            if have is not fig:
                have["fig_id"] = have["fig_id"] or fig["fig_id"]
                have["uses"] += fig["uses"]
    return out


def poppler_pages(exe: str, pdf: Path, lo: int, hi: int) -> list[str]:
    if not exe:
        return []
    proc = subprocess.run([exe, "-layout", "-enc", "UTF-8", "-f", str(lo + 1), "-l", str(hi), str(pdf), "-"],
                          capture_output=True, timeout=900)
    return proc.stdout.decode("utf-8", errors="replace").split("\f")[:hi - lo]


def process_pdf(args: tuple) -> dict:
    pdf_path, exe, lo, hi = args
    pdf = Path(pdf_path)
    pymupdf.TOOLS.mupdf_display_errors(False)
    section = pdf.stem.upper()
    doc = pymupdf.open(pdf)
    toc = doc.get_toc(simple=True)
    marks = collections.defaultdict(list)
    for lvl, title, pno in toc:
        if pno >= 1:
            marks[pno].append([lvl, " ".join(title.split())])

    second = poppler_pages(exe, pdf, lo, min(hi, doc.page_count))
    pages, figures, report = [], {}, []
    glyphs = collections.Counter()
    for index in range(lo, min(hi, doc.page_count)):
        page = doc[index]
        pno = index + 1
        for block in ():  # glyph survey already done on the first run; skipped (it decoded every image)
            if block["type"] == 0:
                for line in block["lines"]:
                    for sp in line["spans"]:
                        if "Dingbat" in sp["font"] or sp["font"] == "Symbol":
                            for ch in sp["text"]:
                                if not ch.isspace():
                                    glyphs[f"{sp['font']}:{ch}"] += 1
        try:
            model = fsmlib.extract_page(page, section)
        except Exception as exc:  # keep going, record the failure
            model = {"section": section, "label": "", "running": "", "revision": "",
                     "elements": [], "n_figures": 0, "n_tables": 0, "error": repr(exc)}
        model["pdf_page"] = pno
        for k, el in enumerate(e for e in model["elements"] if e["type"] == "table"):
            if f"{model['label']}#{k}" in OVERRIDES:
                el["rows"], el["override"] = OVERRIDES[f"{model['label']}#{k}"], True
        model["bookmarks"] = marks.get(pno, [])
        pages.append(model)

        for el in model["elements"]:
            if el["type"] != "figure":
                continue
            key = str(el["xref"])
            fig = figures.setdefault(key, {"section": section, "xref": el["xref"], "fig_id": el["fig_id"],
                                            "px": el["px"], "uses": []})
            if el["fig_id"] and not fig["fig_id"]:
                fig["fig_id"] = el["fig_id"]
            fig["uses"].append({"pdf_page": pno, "label": model["label"], "bbox": el["bbox"]})

        mine = page_numbers(fsmlib.page_to_markdown(model))
        entry = {"pdf_page": pno, "label": model["label"], "chars": sum(
            len(e.get("text", "")) for e in model["elements"]) + sum(
            len(c) for e in model["elements"] if e["type"] == "table" for r in e["rows"] for c in r)}
        if "error" in model:
            entry["error"] = model["error"]
        if index - lo < len(second):
            theirs = page_numbers(second[index - lo])
            # the footer carries the revision year, the model year and the page number
            for tok in ("2006", "2007", str(pno)):
                if theirs[tok] > mine[tok]:
                    theirs[tok] -= 1
            missing = theirs - mine
            entry["numbers_second"] = sum(theirs.values())
            entry["numbers_missing"] = sum(missing.values())
            if missing:
                entry["missing"] = dict(missing.most_common(25))
        report.append(entry)

    return {"section": section, "models": pages, "pages": len(pages), "figures": figures, "report": report,
            "glyphs": dict(glyphs), "bookmarks": len(toc),
            "errors": [p["pdf_page"] for p in pages if "error" in p]}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    only = set(sys.argv[sys.argv.index("--only") + 1].upper().split(",")) if "--only" in sys.argv else set()
    exe = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else ""
    pdfs = sorted(src.glob("*.pdf"), key=lambda p: -p.stat().st_size)
    pdfs = [p for p in pdfs if not only or p.stem.upper() in only]
    workers = max(1, min(24, (os.cpu_count() or 4) - 8))
    print(f"{len(pdfs)} PDFs, {workers} workers, second extractor: {exe or 'none'}")
    t0 = time.time()
    chunk = 12
    jobs = []
    for p in pdfs:
        with pymupdf.open(p) as d:
            jobs += [(str(p), exe, k, k + chunk) for k in range(0, d.page_count, chunk)]
    grouped = collections.OrderedDict()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for res in pool.map(process_pdf, jobs):
            grouped.setdefault(res["section"], []).append(res)
    (out / "pages").mkdir(parents=True, exist_ok=True)
    results = []
    for section, parts in grouped.items():
        res = merge(parts)
        (out / "pages" / f"{section}.json").write_text(
            json.dumps(res.pop("models"), ensure_ascii=False), encoding="utf-8")
        results.append(res)
        print(f"  {section:<4} {res['pages']:>4} pages  {len(res['figures']):>4} figures"
              f"  errors: {res['errors'] or 'none'}", flush=True)

    figures, report, glyphs = {}, {}, collections.Counter()
    if only:
        figures = json.loads((out / "figures.json").read_text(encoding="utf-8"))
        report = json.loads((out / "extract_report.json").read_text(encoding="utf-8"))
    for res in results:
        figures[res["section"]] = list(res["figures"].values())
        report[res["section"]] = res["report"]
        glyphs.update(res["glyphs"])
    (out / "figures.json").write_text(json.dumps(figures, ensure_ascii=False), encoding="utf-8")
    (out / "extract_report.json").write_text(json.dumps(report, ensure_ascii=False), encoding="utf-8")

    total_pages = sum(r["pages"] for r in results)
    total_figs = sum(len(v) for v in figures.values())
    no_id = sum(1 for v in figures.values() for f in v if not f["fig_id"])
    second_total = sum(e.get("numbers_second", 0) for v in report.values() for e in v)
    missing_total = sum(e.get("numbers_missing", 0) for v in report.values() for e in v)
    bad_pages = sorted(((e["numbers_missing"], sec, e["pdf_page"]) for sec, v in report.items()
                        for e in v if e.get("numbers_missing")), reverse=True)
    print(f"\n{total_pages} pages in {time.time() - t0:.0f}s; {total_figs} distinct figures "
          f"({no_id} without a figure ID)")
    print(f"numbers seen by second extractor: {second_total:,}; missing from ours: {missing_total:,} "
          f"({100 * missing_total / max(1, second_total):.2f}%) on {len(bad_pages)} pages")
    print("worst pages:", [(sec, p, n) for n, sec, p in bad_pages[:15]])
    print("special glyphs:", dict(glyphs.most_common(30)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
