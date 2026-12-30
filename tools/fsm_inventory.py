"""Inventory the service-manual PDFs: integrity, size, text layer, bookmarks.

Usage (run with -I, the PDFs are downloaded data):
    python -I fsm_inventory.py <main pdf dir> <alt pdf dir> <output json>
"""
import hashlib
import json
import re
import sys
from pathlib import Path

import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def inspect(path: Path) -> dict:
    info = {"file": path.name, "bytes": path.stat().st_size, "sha256": sha256(path)}
    with path.open("rb") as fh:
        info["pdf_header"] = fh.read(5) == b"%PDF-"
    try:
        doc = pymupdf.open(path)
    except Exception as exc:
        info["error"] = str(exc)
        return info
    info["pages"] = doc.page_count
    info["encrypted"] = bool(doc.is_encrypted)
    info["metadata"] = {k: v for k, v in (doc.metadata or {}).items() if v}
    toc = doc.get_toc(simple=True)
    info["bookmarks"] = len(toc)
    info["bookmark_sample"] = [f"{lvl}|{title}|p{page}" for lvl, title, page in toc[:6]]

    chars = images = drawings = empty_pages = 0
    labels = []
    code = path.stem.upper()
    label_re = re.compile(rf"\b{re.escape(code)}-\d+\b")
    for page in doc:
        text = page.get_text()
        n = len(text.strip())
        chars += n
        if n < 20:
            empty_pages += 1
        images += len(page.get_images(full=False))
        found = label_re.findall(text)
        labels.append(found[-1] if found else None)
    info["chars"] = chars
    info["chars_per_page"] = round(chars / max(1, doc.page_count))
    info["pages_without_text"] = empty_pages
    info["raster_images"] = images
    info["pages_with_label"] = sum(1 for x in labels if x)
    info["first_labels"] = labels[:4]
    info["last_label"] = labels[-1] if labels else None
    rect = doc[0].rect
    info["page_size_pt"] = [round(rect.width), round(rect.height)]
    doc.close()
    return info


def main() -> int:
    main_dir, alt_dir, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    rows = [inspect(p) for p in sorted(main_dir.glob("*.pdf"), key=lambda p: p.name.lower())]
    alt = [inspect(p) for p in sorted(alt_dir.glob("*.pdf"), key=lambda p: p.name.lower())]

    print(f"{'file':<9}{'MB':>6}{'pages':>7}{'chars/pg':>10}{'no-text':>9}{'imgs':>7}"
          f"{'bkmk':>6}{'labelled':>10}  last-label")
    for r in rows:
        if "error" in r:
            print(f"{r['file']:<9} ERROR {r['error']}")
            continue
        print(f"{r['file']:<9}{r['bytes'] / 1048576:>6.1f}{r['pages']:>7}{r['chars_per_page']:>10}"
              f"{r['pages_without_text']:>9}{r['raster_images']:>7}{r['bookmarks']:>6}"
              f"{r['pages_with_label']:>10}  {r['last_label']}")
    ok = [r for r in rows if "error" not in r]
    print(f"\n{len(ok)}/{len(rows)} readable, {sum(r['pages'] for r in ok)} pages, "
          f"{sum(r['chars'] for r in ok):,} characters of text, "
          f"{sum(r['pages_without_text'] for r in ok)} pages without text")
    print("not PDFs / errors:", [r["file"] for r in rows if "error" in r or not r["pdf_header"]] or "none")
    print("encrypted:", [r["file"] for r in ok if r["encrypted"]] or "none")

    by_hash = {r["sha256"]: r["file"] for r in rows}
    print("\nalt set comparison:")
    for a in alt:
        twin = by_hash.get(a["sha256"])
        print(f"  {a['file']}: {a.get('pages')} pages, "
              f"{'IDENTICAL to main ' + twin if twin else 'DIFFERENT from every main file'}")

    sample = next((r for r in ok if r["file"].lower() == "fwd.pdf"), None)
    if sample:
        print("\nfwd.pdf metadata:", sample["metadata"])
    em = next((r for r in ok if r["file"].lower() == "em.pdf"), None)
    if em:
        print("EM.pdf metadata:", em["metadata"])
        print("EM.pdf bookmarks:", em["bookmark_sample"])

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"main": rows, "alt": alt}, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
