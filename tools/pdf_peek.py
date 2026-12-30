"""Look inside a PDF: print page text, search for a phrase, or render pages to PNG.

Usage (run with -I, the PDFs are downloaded data):
    python -I pdf_peek.py text   <pdf> <page> [<page> ...]        # 1-based pages
    python -I pdf_peek.py blocks <pdf> <page> [<page> ...]        # text blocks with positions
    python -I pdf_peek.py find   <pdf> <phrase> [max hits]        # pages containing phrase
    python -I pdf_peek.py png    <pdf> <out dir> <dpi> <page> [<page> ...]
    python -I pdf_peek.py toc    <pdf> [max entries]
"""
import sys
from pathlib import Path

import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def main() -> int:
    mode, pdf = sys.argv[1], Path(sys.argv[2])
    doc = pymupdf.open(pdf)
    if mode == "text":
        for n in map(int, sys.argv[3:]):
            print(f"===== {pdf.name} page {n} =====")
            print(doc[n - 1].get_text())
    elif mode == "blocks":
        for n in map(int, sys.argv[3:]):
            page = doc[n - 1]
            print(f"===== {pdf.name} page {n} size {page.rect.width:.0f}x{page.rect.height:.0f} =====")
            for x0, y0, x1, y1, text, _no, kind in page.get_text("blocks"):
                if kind == 0:
                    flat = " / ".join(t for t in text.split("\n") if t.strip())
                    print(f"[{x0:5.0f},{y0:5.0f} {x1:5.0f},{y1:5.0f}] {flat}")
                else:
                    print(f"[{x0:5.0f},{y0:5.0f} {x1:5.0f},{y1:5.0f}] <image>")
    elif mode == "spans":
        for n in map(int, sys.argv[3:]):
            page = doc[n - 1]
            print(f"===== {pdf.name} page {n} size {page.rect.width:.0f}x{page.rect.height:.0f} =====")
            for block in page.get_text("dict")["blocks"]:
                if block["type"] != 0:
                    x0, y0, x1, y1 = block["bbox"]
                    print(f"<image block {x0:.0f},{y0:.0f} {x1:.0f},{y1:.0f}>")
                    continue
                for line in block["lines"]:
                    parts = []
                    for span in line["spans"]:
                        if not span["text"].strip():
                            continue
                        parts.append(f"{span['font']}/{span['size']:.1f}/f{span['flags']}"
                                     f"/c{span['color']:06x}@{span['bbox'][0]:.0f}: {span['text']!r}")
                    if parts:
                        print(f"y{line['bbox'][1]:5.0f} " + "  |  ".join(parts))
    elif mode == "tables":
        for n in map(int, sys.argv[3:]):
            page = doc[n - 1]
            found = page.find_tables()
            print(f"===== {pdf.name} page {n}: {len(found.tables)} tables =====")
            for t in found.tables:
                print(f"--- table bbox {[round(v) for v in t.bbox]} rows={t.row_count} cols={t.col_count}")
                for row in t.extract():
                    print(" | ".join("" if c is None else " ".join(str(c).split()) for c in row))
    elif mode == "images":
        for n in map(int, sys.argv[3:]):
            page = doc[n - 1]
            print(f"===== {pdf.name} page {n} =====")
            for info in page.get_image_info(xrefs=True):
                x0, y0, x1, y1 = info["bbox"]
                print(f"xref {info['xref']} {info['width']}x{info['height']} bpc{info['bpc']} "
                      f"cs={info['colorspace']} at {x0:.0f},{y0:.0f} {x1:.0f},{y1:.0f}")
            print("drawings:", len(page.get_drawings()))
    elif mode == "find":
        phrase = sys.argv[3].lower()
        limit = int(sys.argv[4]) if len(sys.argv) > 4 else 40
        hits = [i + 1 for i, page in enumerate(doc) if phrase in page.get_text().lower()]
        print(f"{pdf.name}: '{phrase}' on {len(hits)} pages: {hits[:limit]}")
    elif mode == "png":
        out, dpi = Path(sys.argv[3]), int(sys.argv[4])
        out.mkdir(parents=True, exist_ok=True)
        for n in map(int, sys.argv[5:]):
            target = out / f"{pdf.stem}_p{n:04d}.png"
            doc[n - 1].get_pixmap(dpi=dpi).save(target)
            print(target)
    elif mode == "clip":  # clip <pdf> <out dir> <dpi> <page> x0 y0 x1 y1  (page points)
        out, dpi, n = Path(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        rect = pymupdf.Rect(*map(float, sys.argv[6:10]))
        out.mkdir(parents=True, exist_ok=True)
        target = out / f"{pdf.stem}_p{n:04d}_clip_{int(rect.x0)}_{int(rect.y0)}.png"
        doc[n - 1].get_pixmap(clip=rect, dpi=dpi).save(target)
        print(target)
    elif mode == "toc":
        limit = int(sys.argv[3]) if len(sys.argv) > 3 else 80
        toc = doc.get_toc(simple=True)
        print(f"{pdf.name}: {len(toc)} bookmarks")
        for lvl, title, page in toc[:limit]:
            print(f"{'  ' * (lvl - 1)}{title}  -> p{page}")
    else:
        raise SystemExit(f"unknown mode {mode}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
