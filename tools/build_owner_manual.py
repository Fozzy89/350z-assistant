"""Convert the owner's manual PDF into one knowledge file per chapter.

Usage (run with -I): python -I build_owner_manual.py <owner manual pdf> <out dir>
"""
import collections
import hashlib
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pymupdf  # noqa: E402

import doclib  # noqa: E402
import kblib  # noqa: E402

VEHICLE = "2007 Nissan 350Z"
SOURCE = "2007 350Z owner's manual"
CHAPTERS = {
    "0": "Illustrated table of contents", "1": "Safety - seats, seat belts and supplemental restraint system",
    "2": "Instruments and controls", "3": "Pre-driving checks and adjustments",
    "4": "Display screen, heater, air conditioner and audio systems", "5": "Starting and driving",
    "6": "In case of emergency", "7": "Appearance and care", "8": "Maintenance and do-it-yourself",
    "9": "Technical and consumer information", "10": "Index",
}
PREFIX = {"safety": "1", "instruments and controls": "2", "pre-driving": "3", "heater": "4",
          "display screen": "4",
          "starting and driving": "5", "in case of emergency": "6", "appearance and care": "7",
          "maintenance and do-it": "8", "technical and consumer": "9", "index": "10",
          "illustrated table": "0"}
FOOT_RE = re.compile(r"^(?:(\d{1,2})-(\d{1,3})\s+)?(.*?)(?:\s+(\d{1,2})-(\d{1,3}))?$")
SKIP = {"10"}   # the index only points at pages
LEADER_RE = re.compile(r"\s*\.(?:\s*\.){3,}\s*")
INDEX_ENTRY_RE = re.compile(r"(?:\.\s*){3,}\s*\d{1,2}-\d{1,3}")


def plain(payload):
    """Dot leaders ("Seats ........ 1-2") only cost search space."""
    if isinstance(payload, str):
        return LEADER_RE.sub(" … ", payload)
    return [[LEADER_RE.sub(" … ", c) for c in row] for row in payload]


def is_index_page(pieces) -> bool:
    """A page of the alphabetical index: many dotted page pointers (contents pages have fewer)."""
    text = " ".join(p if k == "p" else " ".join(" ".join(r) for r in p) for k, p in pieces)
    return len(INDEX_ENTRY_RE.findall(text)) >= 25


def read_chunk(args: tuple) -> list:
    """Worker: the raw pieces of a run of pages (0-based page numbers)."""
    path, numbers = args
    pymupdf.TOOLS.mupdf_display_errors(False)
    doc = pymupdf.open(path)
    return [(n, *doclib.page_pieces(doc[n])) for n in numbers]


def read_all(pdf: Path, count: int, cache: Path) -> dict:
    """Pieces of every page, read by several processes; kept in a cache file because reading is slow."""
    libs = [Path(__file__).with_name(n) for n in ("doclib.py", "fsmlib.py")]
    stamp = [pdf.stat().st_size] + [hashlib.sha1(x.read_bytes()).hexdigest() for x in libs]
    if cache.exists():
        data = json.loads(cache.read_text(encoding="utf-8"))
        if data["stamp"] == stamp:
            return {n: (pieces, how) for n, pieces, how in data["pages"]}
    workers = max(1, min(8, (os.cpu_count() or 4) - 2))
    jobs = [(str(pdf), list(range(k, min(k + 6, count)))) for k in range(0, count, 6)]
    pages = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for part in pool.map(read_chunk, jobs):
            pages += part
    cache.write_text(json.dumps({"stamp": stamp, "pages": pages}, ensure_ascii=False), encoding="utf-8")
    return {n: (pieces, how) for n, pieces, how in pages}


def find_label(texts: list[str]) -> tuple[str, str]:
    """Return (page label, footer line) from a line like 'Maintenance and do-it-yourself 8-15'."""
    for text in texts:
        for line in text.splitlines():
            line = line.strip()
            m = FOOT_RE.match(line)
            if not m or not (m.group(1) or m.group(4)):
                continue
            title = m.group(3).strip().lower()
            chapter, page = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(5))
            for prefix, number in PREFIX.items():
                if title.startswith(prefix) and number == chapter:
                    return f"{chapter}-{page}", line
    return "", ""


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    pymupdf.TOOLS.mupdf_display_errors(False)
    pdf, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.md"):
        old.unlink()
    doc = pymupdf.open(pdf)
    chapters = collections.OrderedDict()
    current, unlabeled, ocr_pages = "front", [], 0
    index_pages, last_pages = [], range(doc.page_count - 14, doc.page_count + 1)
    raw = read_all(pdf, doc.page_count, Path(__file__).resolve().parent.parent / "build" / "owners_manual_pieces.json")
    for i in range(1, doc.page_count + 1):
        pieces, method = raw[i - 1]
        ocr_pages += method == "ocr"
        label, footer = find_label([p for kind, p in pieces if kind == "p"])
        cleaned = []
        for kind, payload in pieces:
            if kind == "p":
                lines = [ln for ln in payload.splitlines()
                         if ln.strip() != footer and "Provided by:" not in ln and ln.strip() != "Informati"]
                payload = "\n".join(lines).strip()
                if not payload:
                    continue
            cleaned.append((kind, plain(payload)))
        if i in last_pages and is_index_page(pieces):
            index_pages.append(i)
            continue
        if label:
            current = label.split("-")[0]
        else:
            unlabeled.append(i)
        chapters.setdefault(current, []).append((i, label, cleaned, method))

    written = blocks_total = 0
    for key, pages in chapters.items():
        name = CHAPTERS.get(key, "Front matter")
        num = key if key != "front" else "00"
        if key in SKIP:
            print(f"  chapter {num:>5}: {len(pages):>3} pages left out (index)")
            continue
        blocks = kblib.Blocks()
        blocks.start(f"[Owner's manual chapter {num}] {name} — {SOURCE} — overview of this file")
        blocks.add(f"{VEHICLE} owner's manual (Nissan publication), chapter {num}: {name}. PDF pages "
                   f"{pages[0][0]}–{pages[-1][0]}. This is the owner's guide (operation, basic maintenance, "
                   "fluids, capacities, fuses, bulbs). Repair procedures and workshop specifications are in "
                   "the factory service manual, which takes priority where the two differ.")
        for pno, label, pieces, method in pages:
            where = f"Owner's manual page {label}" if label else f"Owner's manual PDF page {pno}"
            note = " (text read by OCR — check numbers against the PDF)" if method == "ocr" else ""
            head = f"[{where}] {name} — {SOURCE}{note}"
            blocks.start(head)
            for kind, payload in pieces:
                if kind == "table":
                    blocks.add_table(payload, head.replace("] ", "] (continued) ", 1))
                else:
                    blocks.add(payload, head.replace("] ", "] (continued) ", 1))
        fname = f"owners-manual-{int(num):02d} {name}.md" if num.isdigit() else f"owners-manual-00 {name}.md"
        (out / fname).write_text(blocks.render(), encoding="utf-8")
        n_blocks, biggest = blocks.stats()
        blocks_total += n_blocks
        written += 1
        print(f"  chapter {num:>5}: {len(pages):>3} pages, {n_blocks:>4} blocks (largest ~{biggest} tokens) -> {fname}")
    print(f"index pages left out: {index_pages}")
    print(f"{doc.page_count} pages, {written} files, {blocks_total} blocks, {ocr_pages} pages by OCR, "
          f"{len(unlabeled)} pages without a page label: {unlabeled[:40]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
