"""Find tightening-torque values in OCR output of manual figures and sanity-check them.

Nissan prints torque as  N·m (kg-m, ft-lb)  or  N·m (kg-m, in-lb): sometimes bare numbers
"34.3 (3.5, 25)", sometimes with the units spelled out "12.7 N·m (1.3 kg-m, 9 ft-lb)",
sometimes as a range, and often wrapped over two or three lines. The three numbers must
agree with each other within rounding, which gives an independent check on every reading.
"""
from __future__ import annotations

import re

VAL = r"\d+(?:\.\d+)?"
RNG = rf"{VAL}(?:\s*[-–—~]\s*{VAL})?"
SEP = r"\s*(?:[,;]|\.(?=\s))\s*"   # a comma; OCR sometimes reads it as ';' or '. '
# after clean(): units are the tokens Nm / kgm / ftlb / inlb, brackets are ( )
FULL_RE = re.compile(
    rf"^({RNG})\s*(Nm)?\s*\(\s*({RNG})\s*(?:(kgm)\s*(?:[,;.]\s*)?|{SEP})({RNG})\s*(ftlb|inlb)?\s*\)$")
# comma read as a dash: 19.6 (2.0 - 14)
DASH_RE = re.compile(rf"^({VAL})\s*(Nm)?\s*\(\s*({VAL})\s*(kgm)?\s*[-–—]\s*({VAL})\s*(ftlb|inlb)?\s*\)$")
STARTS_NUM = re.compile(rf"^{VAL}")
HALF_RE = re.compile(rf"^\(\s*{RNG}\s*(?:kgm)?{SEP}?(?:{RNG})?\s*(?:ftlb|inlb)?\s*\)?$|\d\s*(?:kgm|ftlb|inlb)\b|\d\s*Nm\b")


def clean(text: str) -> str:
    t = text.strip().replace("，", ",").replace("（", "(").replace("）", ")")
    t = t.replace("{", "(").replace("}", ")").replace("[", "(").replace("]", ")")
    t = re.sub(r"(?<=\d)\s*N\s*[·•.\-*:]?\s*m\b", " Nm", t)
    t = re.sub(r"\bkg\s*[-·•.]?\s*m\b", "kgm", t)
    t = re.sub(r"\bft\s*[-·•.]?\s*[lI1i]b\b", "ftlb", t)
    t = re.sub(r"\bin\s*[-·•.]?\s*[lI1i]b\b", "inlb", t)
    t = re.sub(r"(?<=[\d(.,\s])[Oo](?=[\d.,)\s])", "0", t)
    t = re.sub(r"(?<=\d)[lI](?=[\d.,)])|(?<=[\s(,.])[lI](?=\d)", "1", t)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(\d),(\d)", r"\1, \2", t)
    t = re.sub(r"\)\s*[.,;]$", ")", t)
    return t.strip()


def _ends(rng: str) -> list[str]:
    parts = [p for p in re.split(r"\s*[-–—~]\s*", rng) if p]
    return [parts[0], parts[-1]]


def _mid(rng: str) -> tuple[float, float]:
    lo, hi = _ends(rng)
    return (float(lo), float(hi))


def _tol(printed: str, expected: float) -> float:
    """Allowed gap: one unit of the last printed digit (the manual often truncates instead
    of rounding), plus 3% for its own conversion habits."""
    decimals = len(printed.split(".")[1]) if "." in printed else 0
    return 1.0 * 10 ** -decimals + 0.03 * expected + 1e-9


def check(nm: str, kgm: str, third: str, unit: str | None = None) -> dict:
    """Decide ft-lb vs in-lb and report whether the three figures are consistent.
    unit: 'ft-lb' / 'in-lb' when the figure itself prints the unit."""
    n_lo, n_hi = _mid(nm)
    k_lo, k_hi = _mid(kgm)
    t_lo, t_hi = _mid(third)
    k_txt, t_txt = _ends(kgm), _ends(third)

    def close(read: float, printed: str, expected: float) -> bool:
        return abs(read - expected) <= _tol(printed, expected)

    kg_ok = close(k_lo, k_txt[0], n_lo * 0.101972) and close(k_hi, k_txt[1], n_hi * 0.101972)
    ft_ok = close(t_lo, t_txt[0], n_lo * 0.737562) and close(t_hi, t_txt[1], n_hi * 0.737562)
    in_ok = close(t_lo, t_txt[0], n_lo * 8.85075) and close(t_hi, t_txt[1], n_hi * 8.85075)
    if ft_ok and not in_ok:
        calc = "ft-lb"
    elif in_ok and not ft_ok:
        calc = "in-lb"
    else:
        # undecided: pick whichever is nearer
        calc = "ft-lb" if abs(t_lo - n_lo * 0.737562) <= abs(t_lo - n_lo * 8.85075) else "in-lb"
    third_ok = ft_ok or in_ok
    # do the two bracketed numbers agree with each other, whatever the first number is?
    pair_ft = close(t_lo, t_txt[0], k_lo * 7.23301) and close(t_hi, t_txt[1], k_hi * 7.23301)
    pair_in = close(t_lo, t_txt[0], k_lo * 86.7962) and close(t_hi, t_txt[1], k_hi * 86.7962)
    out = {"unit3": unit or calc, "kgm_ok": kg_ok, "third_ok": third_ok, "pair_ok": pair_ft or pair_in,
           "consistent": kg_ok and third_ok and (unit is None or unit == calc)}
    if not third_ok and not kg_ok and (pair_ft or pair_in) and not unit:
        out["unit3"] = "ft-lb" if pair_ft else "in-lb"
    if unit and unit != calc and third_ok:
        out["unit_conflict"] = f"figure prints {unit}, numbers fit {calc}"
    return out


def _near(a: dict, b: dict) -> float | None:
    """Distance score if box b continues box a (same line to the right, or the next
    line(s) below and horizontally overlapping); None if it does not."""
    h = max(a["h"], 1)
    dy = b["y"] - a["y"]
    gap_right = b["x"] - (a["x"] + a["w"])
    if abs(dy) < 0.5 * h and -0.3 * h < gap_right < 3 * h:
        return abs(dy) + max(gap_right, 0)
    overlap = min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"])
    if 0.4 * h < dy < 2.6 * h and (overlap > 0 or abs(b["x"] - a["x"]) < 3 * h):
        return dy + 0.25 * abs(b["x"] - a["x"])
    return None


def _match(text: str):
    m = FULL_RE.match(text)
    if m:
        return m, False
    m = DASH_RE.match(text)
    if m:
        return m, True
    return None, False


def _box(parts: list[dict]) -> dict:
    x0 = min(p["x"] for p in parts)
    y0 = min(p["y"] for p in parts)
    x1 = max(p["x"] + p["w"] for p in parts)
    y1 = max(p["y"] + p["h"] for p in parts)
    return {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0}


def find_torques(items: list[dict]) -> list[dict]:
    """items: OCR boxes {t, s, x, y, w, h}. Returns torque readings with positions,
    followed by {"orphan_tail": text} entries for fragments that look like part of a
    torque value but could not be assembled (these need a human look)."""
    cleaned = [dict(it, c=clean(it["t"])) for it in items]
    n = len(cleaned)
    used: set[int] = set()
    found = []

    def candidate(idx: list[int], dist: float):
        text = " ".join(cleaned[i]["c"] for i in idx)
        m, dash = _match(text)
        if not m:
            return None
        nm, has_nm, kgm, has_kgm, third, unit = m.groups()
        unit = {"ftlb": "ft-lb", "inlb": "in-lb"}.get(unit or "")
        parts = [cleaned[i] for i in idx]
        entry = {"nm": nm, "kgm": kgm, "third": third, **_box(parts),
                 "score": min(p["s"] for p in parts), "raw": " ".join(p["t"] for p in parts),
                 "boxes": len(idx), "units_printed": bool(has_nm or has_kgm or unit)}
        entry.update(check(nm, kgm, third, unit))
        if dash:
            if not entry["consistent"]:
                return None        # only accept "comma read as dash" when the numbers prove it
            entry["note"] = "separator read as a dash by OCR"
        if not entry["consistent"] and entry["pair_ok"] and "-" not in nm and "." not in nm[:2]:
            # the two bracketed numbers agree with each other but not with the first: the torque
            # symbol or a callout number is often glued to the front of the value by OCR
            for cut in (1, 2):
                trial = nm[cut:]
                if len(trial) >= 1 and re.fullmatch(RNG, trial) and not trial.startswith("."):
                    again = check(trial, kgm, third, unit)
                    if again["consistent"]:
                        entry.update(again)
                        entry["nm_as_read"], entry["nm"] = nm, trial
                        entry["note"] = f"OCR read {nm!r}; leading character(s) dropped to fit the other two numbers"
                        entry["needs_look"] = True
                        break
        if not entry["consistent"]:
            if not (entry["pair_ok"] or entry["kgm_ok"] or entry["third_ok"] or entry["units_printed"]):
                return None        # three numbers in another unit system (pressures, lengths): not torque
            entry["needs_look"] = True
        # rank: consistent first, then fewer boxes, then nearer
        return ((0 if entry["consistent"] and "nm_as_read" not in entry else 1, len(idx), dist), idx, entry)

    cands = []
    heads = [i for i in range(n) if STARTS_NUM.match(cleaned[i]["c"])]
    for i in heads:
        c = candidate([i], 0.0)
        if c:
            cands.append(c)
        for j in range(n):
            if j == i:
                continue
            d1 = _near(cleaned[i], cleaned[j])
            if d1 is None:
                continue
            c = candidate([i, j], d1)
            if c:
                cands.append(c)
            for k in range(n):
                if k in (i, j):
                    continue
                d2 = _near(cleaned[j], cleaned[k])
                if d2 is None:
                    continue
                c = candidate([i, j, k], d1 + d2)
                if c:
                    cands.append(c)
    for _rank, idx, entry in sorted(cands, key=lambda c: c[0]):
        if used.isdisjoint(idx):
            used.update(idx)
            found.append(entry)
    orphans = []
    for i, it in enumerate(cleaned):
        if i in used or not re.search(r"\d", it["c"]):
            continue
        if re.search(r"kgm|ftlb|inlb|Nm", it["c"]):
            orphans.append(it)
            continue
        m = re.match(rf"^\(\s*({RNG}){SEP}({RNG})\s*\)$", it["c"])
        if m and check("1", m.group(1), m.group(2))["pair_ok"]:
            orphans.append(it)   # a (kg-m, ft-lb) pair whose N·m number was not read
    found.sort(key=lambda f: (f["y"], f["x"]))
    return found + [{"orphan_tail": o["t"], "x": o["x"], "y": o["y"], "w": o["w"], "h": o["h"]} for o in orphans]


def fmt(f: dict) -> str:
    return f"{f['nm']} N·m ({f['kgm']} kg-m, {f['third']} {f['unit3']})"
