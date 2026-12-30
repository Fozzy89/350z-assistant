"""Generic PDF page -> text helpers for the non-manual documents (bulletins, owner's manual)."""
from __future__ import annotations

import re

import pymupdf

from fsmlib import read_tables, table_to_markdown

_ocr_engine = None
LIST_START = re.compile(r"^(?:[•●■□▪◆\-–]|\(?\d{1,2}[.)]|\(?[a-zA-Z][.)]|NOTE|CAUTION|WARNING)[\s:]")


def _ocr(page: pymupdf.Page, dpi: int = 220) -> str:
    """Full-page OCR for scanned pages; returns lines in reading order."""
    global _ocr_engine
    import numpy as np
    if _ocr_engine is None:
        from rapidocr import RapidOCR
        _ocr_engine = RapidOCR(params={"Global.log_level": "error",
                                       "Det.limit_side_len": 3000, "Det.limit_type": "max"})
    pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    res = _ocr_engine(img)
    if res.boxes is None:
        return ""
    items = []
    for box, txt in zip(res.boxes, res.txts):
        ys = [float(p[1]) for p in box]
        xs = [float(p[0]) for p in box]
        items.append((min(ys), max(ys), min(xs), txt))
    items.sort(key=lambda it: ((it[0] + it[1]) / 2, it[2]))
    lines, current, cur_c, cur_h = [], [], 0.0, 0.0
    for y0, y1, x0, txt in items:
        centre, height = (y0 + y1) / 2, y1 - y0
        if current and abs(centre - cur_c) > 0.6 * max(height, cur_h):
            lines.append(" ".join(t for _, t in sorted(current)))
            current = []
        if not current:
            cur_c, cur_h = centre, height
        current.append((x0, txt))
    if current:
        lines.append(" ".join(t for _, t in sorted(current)))
    return "\n".join(lines)


def _paragraph(block_text: str) -> str:
    """One PDF text block -> text. Wrapped prose lines are joined (undoing line-break
    hyphens); short lines (lists, label columns) keep their line breaks."""
    lines = [" ".join(ln.split()) for ln in block_text.splitlines() if ln.strip()]
    lines = [ln.replace("\x02", "•").replace("\ufffd", "•") for ln in lines]
    lines = [re.sub(r"[\x00-\x08\x0b-\x1f]", "", ln) for ln in lines]
    lines = [ln for ln in lines if ln]
    if not lines:
        return ""
    longest = max(len(ln) for ln in lines)
    out = lines[0]
    prev = lines[0]
    for ln in lines[1:]:
        wrapped = len(prev) >= 0.6 * longest and longest >= 28 and not LIST_START.match(ln)
        if wrapped and out.endswith("-") and len(out) > 2 and out[-2].isalpha() and ln[:1].islower():
            out = out[:-1] + ln          # "bat-" + "tery"
        elif wrapped:
            out += " " + ln
        else:
            out += "\n" + ln
        prev = ln
    return out


def upright(page: pymupdf.Page) -> None:
    """Turn a rotated page upright, in memory only, keeping just its visible (cropped) area."""
    if page.rotation:
        page.set_mediabox(page.cropbox)
        page.remove_rotation()


def page_pieces(page: pymupdf.Page, allow_ocr: bool = True) -> tuple[list[tuple[str, object]], str]:
    """Return ([("p", text) | ("table", rows)], method) for one page; method is 'text' or 'ocr'."""
    upright(page)
    raw = page.get_text().strip()
    if len(raw) < 200 and allow_ocr and page.get_images():
        text = _ocr(page)
        if len(text) > len(raw):
            return [("p", text)], "ocr"
    tables = read_tables(page)
    pieces, emitted = [], set()
    # blocks are taken in the document's own order, which follows columns correctly;
    # a table is written where its first block appears
    for x0, y0, x1, y1, text, _no, kind in page.get_text("blocks", sort=False):
        if kind != 0 or not text.strip():
            continue
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        hit = next((i for i, tb in enumerate(tables)
                    if tb["bbox"][0] - 2 <= cx <= tb["bbox"][2] + 2
                    and tb["bbox"][1] - 2 <= cy <= tb["bbox"][3] + 2), None)
        if hit is not None:
            if hit not in emitted:
                emitted.add(hit)
                pieces.append(("table", tables[hit]["rows"]))
            continue
        para = _paragraph(text)
        if para:
            pieces.append(("p", para))
    for i, tb in enumerate(tables):
        if i not in emitted:
            pieces.append(("table", tb["rows"]))
    return pieces, "text"


def page_text(page: pymupdf.Page, allow_ocr: bool = True) -> tuple[str, str]:
    """Return (markdown-ish text, method) for one page."""
    pieces, method = page_pieces(page, allow_ocr)
    parts = [("\n" + table_to_markdown(p) + "\n") if kind == "table" else p for kind, p in pieces]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(parts)).strip(), method
