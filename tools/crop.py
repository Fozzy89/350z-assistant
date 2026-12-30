"""Cut out and enlarge part of a diagram so fine leader lines can be followed.

Usage (run with -I): python -I crop.py <image> <x> <y> <w> <h> <out.png> [scale]
x, y, w, h are pixels of the source image; scale defaults to whatever makes the crop ~1500 px wide.
"""
import sys
from pathlib import Path

import cv2
import numpy as np


def main() -> int:
    src, x, y, w, h, out = sys.argv[1], *map(int, sys.argv[2:6]), Path(sys.argv[6])
    img = cv2.imdecode(np.fromfile(src, dtype=np.uint8), cv2.IMREAD_COLOR)
    ih, iw = img.shape[:2]
    x, y = max(0, x), max(0, y)
    part = img[y:min(ih, y + h), x:min(iw, x + w)]
    if part.size == 0:
        print(f"empty crop; image is {iw}x{ih}")
        return 1
    scale = float(sys.argv[7]) if len(sys.argv) > 7 else max(1.0, min(4.0, 1500 / part.shape[1]))
    part = cv2.resize(part, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    out.parent.mkdir(parents=True, exist_ok=True)
    cv2.imencode(".png", part)[1].tofile(str(out))
    print(f"wrote {out} ({part.shape[1]}x{part.shape[0]}), source {iw}x{ih}, scale {scale:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
