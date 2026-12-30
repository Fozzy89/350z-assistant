"""Shared page-extraction logic for the 2007 350Z factory service manual PDFs.

The manual pages are FrameMaker output with a fixed design, which this module
relies on (verified by inspecting sample pages):

* running header (bold 13.4pt, y < 40) and footer (y > 755) on every page
* grey / white index letters down the outer margin (x > 552)
* topic heading: bold 13.4pt with a "PFP:nnnnn" code on the same line
* sub heading: bold 13.4pt, followed by a tiny oblique ID code
* minor heading: bold 11.4pt
* bullets are ZapfDingbats glyphs, WARNING/CAUTION labels are red
* figures are 1-bit raster images with a tiny figure ID printed at the corner;
  any numbers drawn inside a figure are NOT in the text layer
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

import pymupdf

MARGIN_X = 552.0
HEADER_Y = 40.0
FOOTER_Y = 755.0
BASE_X = 44.0
FIGURE_ID_RE = re.compile(r"^[A-Z]{2,6}\d{3,5}[A-Z]{0,3}$")
PFP_RE = re.compile(r"^PFP:\s*([0-9A-Z]+)$")
MARKER_RE = re.compile(r"^(\d{1,2}\.|[a-z]\.|[ivx]{1,4}\.|[A-Z]\.|•|–|-)$")
NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)*")
SUPERSCRIPT = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")
DINGBATS = {"G": "•", "H": "•", "l": "•", "n": "■", "4": "✔", "8": "✘", "J": "◆", "u": "◆"}


@dataclass
class Span:
    x0: float
    y0: float
    x1: float
    y1: float
    text: str
    font: str
    size: float
    bold: bool
    color: int
    sup: bool


@dataclass
class Line:
    y: float
    y1: float
    x0: float
    x1: float
    text: str
    size: float
    bold: bool
    red: bool
    marker: str = ""
    text_x: float = 0.0
    symbol_lead: bool = False


@dataclass
class Figure:
    xref: int
    x0: float
    y0: float
    x1: float
    y1: float
    px_w: int
    px_h: int
    fig_id: str = ""
    labels: list = field(default_factory=list)


# The manual draws some characters as tiny pictures (the litre sign, arrows, legend marks). Keyed by the
# picture's digest. The CONSULT/GST/no-tools logos are left out: the words beside them say the same.
SYMBOLS = {
    "af4245c1097b1154b756662ea2a68e30": "▼",
    "7cedaac5f6f0ceacb3e4223ef67bc2f4": "[white arrow]",
    "019357eebfeaf7f8697dc0b73058a3dd": "★",
    "404914116029b3e021415a04a4ec5d1e": "[wrench symbol]",
    "aec1e8f85ccfd4d56a1e1a5d0c5ab7f1": "[dark wrench symbol]",
    "8e5c37e7463d1744bd5bd7636d3451cd": "L",
    "26b0fb139c44ec6120d4badbc1470c4c": "[black arrow]",
    "03358f9cb915f7d86f141ae88c70c48e": "[grease symbol]",
    "c50d5d133aebb34667f4cf5d183a0dee": "[sealant symbol]",
    "3acbdc646740f2d4f00e3411616decf9": "[oil can symbol]",
    "7b161bc7c24e6ac0207ec4a2af41e0e8": "λ",
    "533401bc08c287db576aced2dbb29379": "[phone symbol]",
    "12d64c7159bbfe97ef7b493f897df5f3": "[day/night symbol]",
    "0c03a01ce6d78693ffa574b5965be835": "[MODE dial symbol]",
    "0ba3d1d8a5fbff2a8ed7d9fced5f5ee4": "[dashed triangle]",
    "6b5163dcef7b661cba875c4260e48acd": "[dashed square]",
    "5a545463b230674072546f426328092b": "[X-in-circle symbol]",
    "d73a44662fbd44964823afcf1fc85903": "[dashed circle]",
    "f65db47d741faf59305cb82b340177e6": "[circled L]",
    "7694bed63e1ff687e4f7942770b87e2d": "⊗",
    "75f1b48c78de8840ba0f110c532ae6d4": "⊙",
    "c1804d8c3240473ccf8b44ae668bb74e": "△",
    "7b3283b6e64d753bf4014b10114af459": "✱",
    "1af131ce45040fc9682ad2d7957725fb": "[vent symbol]",
    "d8d5d483107f591a46f905ff805ef0b2": "[recirculation symbol]",
    "74f739d3ca53445e5c6b9a27cb7d5e66": "[fan symbol]",
    "eeec5c354ffd755cf6214e7ab34f86f9": "■",
    "61c14e1b24801cb527af54ffe2a11f69": "↔",
}


def symbol_spans(page: pymupdf.Page, spans: list[Span]) -> list[Span]:
    out = []
    for info in page.get_image_info(hashes=True):
        text = SYMBOLS.get(info["digest"].hex())
        if text:
            x0, y0, x1, y1 = info["bbox"]
            mid = (y0 + y1) / 2
            top, bottom = mid - 5, mid + 5
            beside = [s for s in spans if not s.sup and abs((s.y0 + s.y1) / 2 - mid) < 7
                      and -3 <= max(s.x0 - x1, x0 - s.x1) < 30]
            if beside:      # sit on the same line as the nearest text, not on the picture's own centre
                near = min(beside, key=lambda s: (max(s.x0 - x1, x0 - s.x1), abs((s.y0 + s.y1) / 2 - mid)))
                top, bottom = near.y0, near.y1
            out.append(Span(x0, top, x1, bottom, text, "SYMBOL", 9.0, False, 0, False))
    return out


def _span_text(span: dict) -> str:
    text = span["text"]
    font = span["font"]
    if "Dingbat" in font:
        return "".join(DINGBATS.get(ch, "•") if not ch.isspace() else ch for ch in text)
    return text


def read_spans(page: pymupdf.Page) -> list[Span]:
    spans = []
    for block in page.get_text("dict", flags=pymupdf.TEXT_PRESERVE_LIGATURES)["blocks"]:
        if block["type"] != 0:
            continue
        for line in block["lines"]:
            for raw in line["spans"]:
                text = _span_text(raw)
                if not text.strip():
                    continue
                x0, y0, x1, y1 = raw["bbox"]
                spans.append(Span(x0, y0, x1, y1, text, raw["font"], raw["size"],
                                  bool(raw["flags"] & 16) or "Bold" in raw["font"],
                                  raw["color"], bool(raw["flags"] & 1)))
    return spans


def read_figures(page: pymupdf.Page) -> tuple[list[Figure], list[tuple]]:
    """Return (figures, icons). Icons are tiny inline symbol images."""
    figures, icons = [], []
    for info in page.get_image_info(xrefs=True):
        x0, y0, x1, y1 = info["bbox"]
        if (x1 - x0) < 40 or (y1 - y0) < 30:
            icons.append((x0, y0, x1, y1, info["xref"]))
        else:
            figures.append(Figure(info["xref"], x0, y0, x1, y1, info["width"], info["height"]))
    figures.sort(key=lambda f: (f.y0, f.x0))
    return figures, icons


def _inside(span: Span, box: tuple, pad: float = 1.0) -> bool:
    cx, cy = (span.x0 + span.x1) / 2, (span.y0 + span.y1) / 2
    return box[0] - pad <= cx <= box[2] + pad and box[1] - pad <= cy <= box[3] + pad


def _cell_text(cell) -> str:
    return " ".join(str(cell).split()) if cell else ""


def find_table_grids(page: pymupdf.Page) -> list[dict]:
    """Ruled tables as cell geometry only: {'bbox', 'cells': [[box or None, ...], ...]}."""
    out = []
    try:
        found = page.find_tables()
    except Exception:
        return out
    for table in found.tables:
        if table.row_count < 2 or table.col_count < 2:
            continue
        try:
            cells = [[tuple(b) if b else None for b in r.cells] for r in table.rows]
        except Exception:
            continue
        out.append({"bbox": tuple(table.bbox), "cells": cells})
    return out


def _rules(page: pymupdf.Page) -> tuple[list, list]:
    """The straight rules drawn on the page body: (verticals [x, y0, y1], horizontals [y, x0, x1]).
    The section tab in the outer margin is left out; pieces of one rule are joined."""
    vert, horiz = [], []
    for drawing in page.get_cdrawings():
        for item in drawing["items"]:
            if item[0] == "re":
                x0, y0, x1, y1 = item[1][:4]
            elif item[0] == "l":
                (x0, y0), (x1, y1) = item[1], item[2]
            else:
                continue
            x0, x1, y0, y1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
            if x0 > MARGIN_X + 0.8 or y1 < HEADER_Y or y0 > FOOTER_Y:
                continue
            if x1 - x0 < 2 and y1 - y0 > 5:
                vert.append([(x0 + x1) / 2, y0, y1])
            elif y1 - y0 < 2 and x1 - x0 > 8:
                horiz.append([(y0 + y1) / 2, x0, min(x1, MARGIN_X + 1.0)])

    def join(items: list) -> list:
        out = []
        for pos, a, b in sorted(items):
            for it in reversed(out[-40:]):
                if abs(it[0] - pos) < 0.9 and a <= it[2] + 1.2 and b >= it[1] - 1.2:
                    it[1], it[2] = min(it[1], a), max(it[2], b)
                    break
            else:
                out.append([pos, a, b])
        return out
    return join(vert), join(horiz)


def vector_grids(page: pymupdf.Page, figures: list) -> list[dict]:
    """Table cells worked out from the rules the manual itself draws. The manual's tables are open at the
    left and right (no outer verticals); a missing piece of rule means a merged cell."""
    vert, horiz = _rules(page)

    def framed(x, y0, y1):      # the box around a picture is not a table
        return any((abs(x - f.x0) < 5 or abs(x - f.x1) < 5) and y0 <= f.y0 + 6 and y1 >= f.y1 - 6
                   and y1 - y0 < (f.y1 - f.y0) + 24 for f in figures)

    vert = [v for v in vert if not framed(*v)]
    parent = list(range(len(horiz)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    touching = {}
    for k, (x, y0, y1) in enumerate(vert):
        hits = [i for i, (y, a, b) in enumerate(horiz) if a - 1.5 <= x <= b + 1.5 and y0 - 2 <= y <= y1 + 2]
        if len(hits) >= 2:
            touching[k] = hits
            for i in hits[1:]:
                parent[find(i)] = find(hits[0])
    groups: dict[int, list] = {}
    for k, hits in touching.items():
        groups.setdefault(find(hits[0]), []).append(vert[k])
    out = []
    for root, cols in groups.items():
        rows = [horiz[i] for i in range(len(horiz)) if find(i) == root]
        left, right = min(h[1] for h in rows), max(h[2] for h in rows)
        top, bottom = min(h[0] for h in rows), max(h[0] for h in rows)
        rows += [h for h in horiz if top < h[0] < bottom and h not in rows and h[1] >= left - 2 and h[2] <= right + 2]

        def levels(values):
            lv = []
            for v in sorted(values):
                if not lv or v - lv[-1] > 2.0:
                    lv.append(v)
            return lv
        xs = levels([left, right] + [v[0] for v in cols if left + 3 < v[0] < right - 3])
        # a rule between rows starts or ends at a column edge; one floating inside a cell is a link underline
        rows = [h for h in rows if any(abs(h[1] - x) < 3 for x in xs) or any(abs(h[2] - x) < 3 for x in xs)]
        ys = levels(h[0] for h in rows)
        nr, nc = len(ys) - 1, len(xs) - 1
        if nr < 1 or nc < 2:
            continue

        def wall(c, r):         # is there a vertical rule between column c-1 and c in row r?
            mid = (ys[r] + ys[r + 1]) / 2
            return any(abs(v[0] - xs[c]) <= 2.0 and v[1] - 1 <= mid <= v[2] + 1 for v in cols)

        def floor(r, c):        # is there a horizontal rule between row r-1 and r in column c?
            mid = (xs[c] + xs[c + 1]) / 2
            return any(abs(h[0] - ys[r]) <= 2.0 and h[1] - 1 <= mid <= h[2] + 1 for h in rows)

        cells = [[None] * nc for _ in range(nr)]
        used = [[False] * nc for _ in range(nr)]
        for r in range(nr):
            for c in range(nc):
                if used[r][c]:
                    continue
                c2 = c
                while c2 + 1 < nc and not used[r][c2 + 1] and not wall(c2 + 1, r):
                    c2 += 1
                r2 = r
                while r2 + 1 < nr and all(not floor(r2 + 1, k) for k in range(c, c2 + 1)) and not any(
                        wall(k, r2 + 1) for k in range(c + 1, c2 + 1)) and (c == 0 or wall(c, r2 + 1)) and (
                        c2 + 1 == nc or wall(c2 + 1, r2 + 1)):
                    r2 += 1
                for i in range(r, r2 + 1):
                    for k in range(c, c2 + 1):
                        used[i][k] = True
                cells[r][c] = (xs[c], ys[r], xs[c2 + 1], ys[r2 + 1])
        out.append({"bbox": (left, ys[0], right, ys[-1]), "cells": cells})
    out.sort(key=lambda g: g["bbox"][1])
    return out


def _shape(text: str) -> str:
    """Word pattern of one line: N number, S short mark, W word. Stacked values share a pattern,
    wrapped sentences do not."""
    out = []
    for tok in text.split():
        core = tok.strip("()[],.;:*¹²³⁴⁵⁶⁷⁸⁹⁰")
        if len(core) <= 2 and not core.isdigit():
            out.append("S")
        elif re.fullmatch(r"[-+−–]?\d+(?:[.,]\d+)*", core):
            out.append("N" if len(core) > 1 or "." in core else "S")
        elif any(ch.isdigit() for ch in core):
            out.append("A")
        else:
            out.append("W")
    return " ".join(out)


def split_stacked_row(texts: list[str], lines: list[list[tuple[float, str]]]) -> list[list[str]] | None:
    """A ruled row whose cells hold parallel stacks of values ("Grade A / B / C" beside three sizes)
    becomes one row per value, so each value keeps its own partner. lines[c] = [(baseline, text)].
    Returns None when the row is not of that kind."""
    stacked = []
    for c, items in enumerate(lines):
        if len(items) < 3:
            continue
        shapes = [_shape(t) for _, t in items]
        common = max(set(shapes), key=shapes.count)
        if shapes.count(common) >= 0.8 * len(shapes) and all(len(t) <= 60 for _, t in items):
            stacked.append(c)
    if len(stacked) < 2 or not any(re.search(r"\d", t) for c in stacked for _, t in lines[c]):
        return None
    levels: list[float] = []
    for y in sorted(y for c in stacked for y, _ in lines[c]):
        if not levels or y - levels[-1] > 3.5:
            levels.append(y)
    placed: dict[int, dict[int, str]] = {}
    for c in stacked:
        placed[c] = {}
        for y, text in lines[c]:
            k = min(range(len(levels)), key=lambda i: abs(levels[i] - y))
            if abs(levels[k] - y) > 3.5 or k in placed[c]:
                return None
            placed[c][k] = text
    if sum(1 for k in range(len(levels)) if sum(k in placed[c] for c in stacked) >= 2) < 0.6 * len(levels):
        return None
    for c, items in enumerate(lines):
        if c in placed or len(items) != len(levels):
            continue
        if any(len(t) > 24 for _, t in items) or any(t[:1].islower() for _, t in items[1:]):
            continue            # wrapped wording, not a list of values
        near = [min(range(len(levels)), key=lambda i: abs(levels[i] - y)) for y, _ in items]
        if near == list(range(len(levels))) and all(abs(levels[k] - y) <= 3.5 for k, (y, _) in zip(near, items)):
            placed[c] = {k: t for k, (_, t) in zip(near, items)}
    others = [c for c, t in enumerate(texts) if t and c not in placed]
    if any(len(texts[c]) > 140 for c in others):
        return None
    return [[placed[c].get(k, "") if c in placed else texts[c] for c in range(len(texts))]
            for k in range(len(levels))]


def fill_table(grid: dict, spans: list[Span], icons: list[tuple], figures: list) -> dict | None:
    """Put every span that lies in the table into a cell (nearest cell if between
    rules), so no text is dropped. Returns None when the 'table' is really a frame."""
    cells = grid["cells"]
    bucket: dict[tuple[int, int], list[Span]] = {}
    boxes = [(r, c, box) for r, row in enumerate(cells) for c, box in enumerate(row) if box]
    # each row's own band: the part of the page height every cell of that row shares
    bands = {}
    for r, row in enumerate(cells):
        real = [b for b in row if b]
        if real:
            bands[r] = (max(b[1] for b in real), min(b[3] for b in real))
    for sp in spans:
        cx, cy = (sp.x0 + sp.x1) / 2, (sp.y0 + sp.y1) / 2
        best, best_d = None, 1e18
        for r, c, (x0, y0, x1, y1) in boxes:
            if x0 <= cx <= x1 and y0 <= cy <= y1:
                best, best_d = (r, c), 0.0
                break
        if best is None:
            # between rules: stay in the row the text sits in, take the nearest cell sideways
            rows_here = [r for r, (b0, b1) in bands.items() if b0 - 1 <= cy <= b1 + 1]
            for r, c, (x0, y0, x1, y1) in boxes:
                if rows_here and r not in rows_here:
                    continue
                dx = max(x0 - cx, 0, cx - x1)
                dy = max(y0 - cy, 0, cy - y1)
                d = dx * dx + (dy * dy if not rows_here else 0.0)
                if d < best_d:
                    best, best_d = (r, c), d
        if best is not None:
            bucket.setdefault(best, []).append(sp)

    rows = [["" for _ in row] for row in cells]
    raw_lines: dict[tuple[int, int], list[tuple[float, str]]] = {}
    for (r, c), cell_spans in bucket.items():
        parts: list[str] = []
        cell_lines = build_lines(cell_spans, icons)
        raw_lines[(r, c)] = [(ln.y1, ln.text) for ln in cell_lines]
        for ln in cell_lines:
            if parts and parts[-1].endswith("-") and ln.text[:1].islower():
                parts[-1] = parts[-1] + "\u00ad" + ln.text
            else:
                parts.append(ln.text)
        rows[r][c] = re.sub(r"\s{2,}", " ", " ".join(parts)).strip()
    for fig in figures:
        cx, cy = (fig.x0 + fig.x1) / 2, (fig.y0 + fig.y1) / 2
        for r, c, (x0, y0, x1, y1) in boxes:
            if x0 <= cx <= x1 and y0 <= cy <= y1:
                tag = f"[Figure {fig.fig_id or 'image ' + str(fig.xref)}]"
                rows[r][c] = (tag + " " + rows[r][c]).strip()
                break
    if sum(1 for row in rows for c in row if c) < 3:
        return None
    # fill vertically merged cells: a missing cell whose column neighbour above
    # physically extends over this row carries the same value
    merged_fill = 0
    for r in range(1, len(rows)):
        row_boxes = [b for b in cells[r] if b]
        if not row_boxes:
            continue
        y_mid = (min(b[1] for b in row_boxes) + max(b[3] for b in row_boxes)) / 2
        for c in range(len(rows[r])):
            if cells[r][c] is not None or rows[r][c]:
                continue
            for up in range(r - 1, -1, -1):
                box = cells[up][c] if c < len(cells[up]) else None
                if box is None:
                    continue
                if box[3] > y_mid and rows[up][c]:
                    rows[r][c] = rows[up][c]
                    merged_fill += 1
                break
    # cells whose lines each hold two text columns with no rule between them (read across, not down)
    gap_cells = [[r, c] for (r, c), items in raw_lines.items()
                 if sum("    " in t for _, t in items) >= 2]
    # one value under two or three merged columns belongs to each of them
    for r, row in enumerate(rows):
        real = [c for c, b in enumerate(cells[r]) if b]
        for c in real:
            text = row[c]
            if c == 0 or r == 0 or not text or len(text) > 60 or not (c == real[-1] or re.search(r"\d", text)):
                continue
            k = c + 1
            while k < len(row) and cells[r][k] is None and cells[r][c][2] > (
                    next((b[0] for q in cells if (b := q[k])), 1e9) + 2):
                k += 1
            if 1 < k - c <= 3:
                for j in range(c + 1, k):
                    if not row[j]:
                        row[j] = text
    out_rows, n_split = [], 0
    for r, row in enumerate(rows):
        lines = [raw_lines.get((r, c), []) if "[Figure" not in row[c] else [] for c in range(len(row))]
        parts = split_stacked_row(row, lines) if r > 0 or max(map(len, lines), default=0) >= 6 else None
        if parts:
            out_rows.extend(parts)
            n_split += 1
        else:
            out_rows.append(row)
    out_rows = [r for r in out_rows if any(r)]
    return {"bbox": grid["bbox"], "rows": out_rows, "merged_fill": merged_fill, "stacked_split": n_split,
            "gap_cells": gap_cells}


def read_tables(page: pymupdf.Page) -> list[dict]:
    """Stand-alone table reader for documents without the manual's page furniture."""
    spans = read_spans(page)
    out = []
    for grid in find_table_grids(page):
        inside = [sp for sp in spans if _inside(sp, grid["bbox"], pad=1.5)]
        table = fill_table(grid, inside, [], [])
        if table:
            out.append(table)
    return out


def build_lines(spans: list[Span], icons: list[tuple]) -> list[Line]:
    """Cluster spans into visual lines (same baseline), left to right."""
    normal = sorted((s for s in spans if not s.sup), key=lambda s: (s.y1, s.x0))
    groups: list[list[Span]] = []
    for sp in normal:
        for grp in reversed(groups[-10:]):
            ref = grp[0]
            if abs(sp.y1 - ref.y1) <= 2.6 or abs(sp.y0 - ref.y0) <= 1.5:
                grp.append(sp)
                break
        else:
            groups.append([sp])
    # superscripts (footnote marks, cm3) join the line they are raised from
    for sp in (s for s in spans if s.sup):
        cy = (sp.y0 + sp.y1) / 2
        best, best_gap = None, 1e9
        for grp in groups:
            if min(s.y0 for s in grp) - 3 <= cy <= max(s.y1 for s in grp):
                gap = min(min(abs(sp.x0 - s.x1), abs(s.x0 - sp.x1)) for s in grp)
                if gap < best_gap:
                    best, best_gap = grp, gap
        if best is not None and best_gap < 12:
            best.append(sp)
        else:
            groups.append([sp])

    lines = []
    for grp in groups:
        grp.sort(key=lambda s: s.x0)
        main = [s for s in grp if not s.sup] or grp
        size = max(s.size for s in main)
        parts, prev = [], None
        for sp in grp:
            text = sp.text.translate(SUPERSCRIPT) if sp.sup else sp.text
            if prev is not None:
                gap = sp.x0 - prev.x1
                if gap > 14 and MARKER_RE.match(prev.text.strip()) and gap < 40:
                    parts.append(" ")
                elif gap > 14:
                    parts.append("    ")
                elif gap > 1.2 and not parts[-1].endswith(" ") and not text.startswith(" "):
                    parts.append(" ")
            parts.append(text)
            prev = sp
        text = re.sub(r"[ \t]{5,}", "    ", "".join(parts)).strip()
        text = re.sub(r"(?<! ) (?! )", " ", text)
        if not text:
            continue
        first = grp[0]
        marker, text_x = "", first.x0
        first_txt = first.text.strip()
        if MARKER_RE.match(first_txt) and len(grp) > 1:
            marker, text_x = first_txt, grp[1].x0
        y0, y1 = min(s.y0 for s in main), max(s.y1 for s in main)
        symbol_lead = False
        lead = 0
        while lead < len(grp) - 1 and grp[lead].font == "SYMBOL":
            lead += 1
        if lead and grp[lead].text.strip().startswith((":", "–", "-", "1", "2", "3", "*")):
            first, symbol_lead = grp[lead], True     # legend line: laid out by its text, not by the picture
            marker, text_x = "", first.x0
        if text.startswith(":"):
            for ix0, iy0, ix1, iy1, _ in icons:
                if ix1 <= first.x0 + 2 and first.x0 - ix1 < 30 and iy0 - 4 <= (y0 + y1) / 2 <= iy1 + 4:
                    symbol_lead = True
                    break
        bold_chars = sum(len(s.text) for s in grp if s.bold)
        lines.append(Line(y0, y1, first.x0, max(s.x1 for s in grp), text, size,
                          bold_chars * 2 > sum(len(s.text) for s in grp),
                          any(s.color == 0xFF0000 for s in grp), marker, text_x, symbol_lead))
    lines.sort(key=lambda ln: (ln.y, ln.x0))
    return lines


def extract_page(page: pymupdf.Page, section: str) -> dict:
    """Turn one manual page into an ordered list of elements."""
    spans = read_spans(page)
    spans += symbol_spans(page, spans)
    figures, icons = read_figures(page)
    grids = vector_grids(page, figures)

    label, running, revision = "", "", ""
    body: list[Span] = []
    label_re = re.compile(rf"^{re.escape(section)}-\d+$", re.IGNORECASE)
    for sp in spans:
        txt = sp.text.strip()
        if sp.x0 > MARGIN_X and (sp.color in (0xB3B3B3, 0xFFFFFF) or len(txt) <= 3):
            continue
        if sp.y0 > FOOTER_Y:
            if label_re.match(txt):
                label = txt.upper()
            elif txt.startswith("Revision"):
                revision = txt
            continue
        if sp.y1 < HEADER_Y and sp.bold and sp.size > 12:
            running = (running + " " + txt).strip()
            continue
        body.append(sp)

    # figure IDs and overlay labels
    rest: list[Span] = []
    for sp in body:
        txt = sp.text.strip()
        target = None
        for fig in figures:
            if _inside(sp, (fig.x0, fig.y0, fig.x1, fig.y1), pad=3.0):
                target = fig
                break
        if sp.size < 6.2 and "Oblique" in sp.font and re.match(r"^[A-Z]{2,4}\d{3,6}[0-9A-Z]*$", txt):
            continue  # internal paragraph ID code
        if sp.size < 6.2 and FIGURE_ID_RE.match(txt):
            if target is None:
                near = [f for f in figures if f.y0 - 4 <= sp.y0 <= f.y1 + 14 and f.x0 - 4 <= sp.x0 <= f.x1 + 14]
                target = near[0] if near else None
            if target is not None and not target.fig_id:
                target.fig_id = txt
            elif target is None:
                rest.append(sp)
            continue
        if sp.size < 6.2 and sp.font.endswith("Oblique") and re.match(r"^[A-Z]{2,4}\d{3,6}[0-9A-Z]*$", txt):
            continue  # internal paragraph ID code
        if target is not None:
            target.labels.append(txt)
            continue
        rest.append(sp)

    in_table: dict[int, list[Span]] = {}
    flow: list[Span] = []
    for sp in rest:
        for i, grid in enumerate(grids):
            if _inside(sp, grid["bbox"], pad=1.5):
                in_table.setdefault(i, []).append(sp)
                break
        else:
            flow.append(sp)
    tables = []
    for i, grid in enumerate(grids):
        table = fill_table(grid, in_table.get(i, []), icons, figures)
        if table is None:
            flow.extend(in_table.get(i, []))  # a frame, not a table: keep its text in the flow
        else:
            tables.append(table)

    lines = build_lines(flow, icons)
    elements: list[dict] = []

    # headings and paragraphs
    para: dict | None = None

    def flush():
        nonlocal para
        if para:
            elements.append(para)
            para = None

    i = 0
    while i < len(lines):
        ln = lines[i]
        pfp = None
        heading_level = 0
        text = ln.text
        if ln.bold and ln.size > 12.5 and ln.x0 < BASE_X + 20:
            heading_level = 2
            m = re.search(r"\s+PFP:\s*([0-9A-Z]+)\s*$", text)
            if m:
                pfp, text, heading_level = m.group(1), text[:m.start()].strip(), 1
            j = i + 1
            while j < len(lines) and lines[j].bold and lines[j].size > 12.5 and lines[j].y - lines[j - 1].y < 16.5:
                nxt = lines[j].text
                m2 = re.search(r"\s+PFP:\s*([0-9A-Z]+)\s*$", nxt)
                if m2:
                    pfp, nxt, heading_level = m2.group(1), nxt[:m2.start()].strip(), 1
                text = (text + " " + nxt).strip()
                j += 1
            # the PFP code may sit on its own short line beside the heading
            if pfp is None:
                for k in range(max(0, i - 2), min(len(lines), j + 2)):
                    mk = PFP_RE.match(lines[k].text.strip())
                    if mk and abs(lines[k].y - ln.y) < 14:
                        pfp, heading_level = mk.group(1), 1
            i = j
        elif PFP_RE.match(text.strip()):
            i += 1
            continue
        elif ln.bold and 11.0 < ln.size <= 12.5 and not ln.marker:
            heading_level = 3
            i += 1
        else:
            i += 1

        if heading_level:
            flush()
            el = {"type": f"h{heading_level}", "text": text, "y": ln.y}
            if pfp:
                el["pfp"] = pfp
            elements.append(el)
            continue

        indent = max(0, min(5, round((ln.x0 - BASE_X) / 9.5)))
        if ln.x0 > 380 and len(text) < 32:
            indent = 0
        if ln.symbol_lead:
            text = "[symbol] " + text if text.startswith(":") else text
        is_label = bool(re.match(r"^(NOTE|CAUTION|WARNING|DANGER)\s*:\s*$", text.strip()))
        starts_new = (
            para is None
            or bool(ln.marker)
            or ln.symbol_lead
            or ln.red
            or is_label
            or para.get("label")
            or abs(ln.size - para["size"]) > 0.6
            or ln.bold != para["bold"]
            or abs(ln.x0 - para["text_x"]) > 3.0
            or (ln.y - para["last_y"]) > ln.size * 1.55
            or "    " in ln.text
            or para.get("columns")
        )
        if starts_new:
            flush()
            para = {"type": "p", "text": text, "y": ln.y, "indent": indent, "size": ln.size,
                    "bold": ln.bold, "red": ln.red, "text_x": ln.text_x if ln.marker else ln.x0,
                    "last_y": ln.y, "marker": ln.marker, "columns": "    " in ln.text,
                    "label": is_label or (ln.red and ln.text.rstrip().endswith(":"))}
            if is_label:
                para["red"] = True
        else:
            prev = para["text"]
            if prev.endswith("-") and text[:1].islower():
                para["text"] = prev + "\u00ad" + text  # soft hyphen: resolved later with vocabulary
            else:
                para["text"] = prev + " " + text
            para["last_y"] = ln.y
    flush()

    for i, tb in enumerate(tables):
        elements.append({"type": "table", "rows": tb["rows"], "y": tb["bbox"][1],
                         "merged_fill": tb["merged_fill"], "stacked_split": tb.get("stacked_split", 0),
                         "gap_cells": tb.get("gap_cells", []), "bbox": [round(v, 1) for v in tb["bbox"]]})
    for fig in figures:
        elements.append({"type": "figure", "y": fig.y0, "fig_id": fig.fig_id, "xref": fig.xref,
                         "bbox": [round(v, 1) for v in (fig.x0, fig.y0, fig.x1, fig.y1)],
                         "px": [fig.px_w, fig.px_h], "labels": fig.labels})
    order = {"h1": 0, "h2": 1, "h3": 2}
    elements.sort(key=lambda e: (round(e["y"] / 3), order.get(e["type"], 5)))

    for el in elements:
        for key in ("size", "text_x", "last_y", "columns", "label"):
            el.pop(key, None)
        el["y"] = round(el["y"], 1)

    return {"section": section, "label": label, "running": running, "revision": revision,
            "elements": elements, "n_figures": len(figures), "n_tables": len(tables)}


def numbers_in(text: str) -> list[str]:
    return NUMBER_RE.findall(text)


def table_to_markdown(rows: list[list[str]]) -> str:
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    keep = [c for c in range(width) if any(r[c] for r in rows)]
    rows = [[r[c].replace("|", "/") for c in keep] for r in rows]
    if not rows or not keep:
        return ""
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * len(keep)]
    out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(out)


def page_to_markdown(page_model: dict, resolve_hyphen=None) -> str:
    """Readable text for one page (used for review and as the base of the pack)."""
    out = []
    for el in page_model["elements"]:
        kind = el["type"]
        if kind in ("h1", "h2", "h3"):
            hashes = "#" * (int(kind[1]) + 1)
            suffix = f"  (parts group {el['pfp']})" if el.get("pfp") else ""
            out.append(f"\n{hashes} {el['text']}{suffix}\n")
        elif kind == "p":
            text = el["text"]
            if resolve_hyphen:
                text = resolve_hyphen(text)
            else:
                text = text.replace("\u00ad", "")
            pad = "  " * el.get("indent", 0)
            if el.get("red") or (el.get("bold") and not el.get("marker")):
                text = f"**{text}**"
            out.append(pad + text)
        elif kind == "table":
            out.append("\n" + table_to_markdown(el["rows"]) + "\n")
        elif kind == "figure":
            name = el["fig_id"] or f"image {el['xref']}"
            extra = f" labels: {'; '.join(el['labels'])}" if el.get("labels") else ""
            out.append(f"[Figure {name}{extra}]")
    return "\n".join(out).strip() + "\n"
