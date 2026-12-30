"""Trial: OCR the figures on one PDF page and print what was read.

Usage (run with -I): python -I ocr_try.py <pdf> <page 1-based> [dpi] [det_side_len]
"""
import sys
import time
from pathlib import Path

import numpy as np
import pymupdf
from rapidocr import RapidOCR

pymupdf.TOOLS.mupdf_display_errors(False)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

pdf, page_no = Path(sys.argv[1]), int(sys.argv[2])
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 300
side = int(sys.argv[4]) if len(sys.argv) > 4 else 0

params = {"Global.log_level": "error"}
if side:
    params.update({"Det.limit_side_len": side, "Det.limit_type": "max"})
engine = RapidOCR(params=params)

doc = pymupdf.open(pdf)
page = doc[page_no - 1]
for info in page.get_image_info(xrefs=True):
    rect = pymupdf.Rect(info["bbox"])
    if rect.width < 60 or rect.height < 40:
        continue
    pix = page.get_pixmap(clip=rect, dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
    t0 = time.time()
    result = engine(img)
    took = time.time() - t0
    boxes = result.boxes if result.boxes is not None else []
    print(f"--- figure xref {info['xref']} at {rect.x0:.0f},{rect.y0:.0f} "
          f"{pix.width}x{pix.height}px: {len(boxes)} text boxes in {took:.1f}s")
    rows = sorted(zip(boxes, result.txts or [], result.scores or []),
                  key=lambda r: (round(float(r[0][0][1]) / 25), float(r[0][0][0])))
    for box, txt, score in rows:
        x, y = float(box[0][0]), float(box[0][1])
        print(f"  ({x:6.0f},{y:6.0f}) {score:.2f}  {txt}")
