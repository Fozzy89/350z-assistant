"""Write the manual's wide mark-in-a-grid charts (symptom matrices, noise/vibration charts, the maintenance
schedule) as plain sentences. Cut into search pieces, a 16-column grid loses its column names; a sentence does not."""
import re

MARK = re.compile(r"[×xX]")


def clean(s: str) -> str:
    return " ".join(s.split()).strip()


def _uniq(items):
    out = []
    for i in items:
        if i and i not in out:
            out.append(i)
    return out


def nvh(rows):
    """'Reference page' row, suspected-part row, then one row per symptom."""
    refs, names = rows[0], rows[1]
    first = next(i for i in range(1, len(names)) if names[i].strip() and names[i] != names[0])
    out = ["Chart written out as text. For each symptom: the suspected parts, with the page or section to go to."]
    for r in rows[2:]:
        lab = _uniq([clean(c) for c in r[:first] if clean(c).lower() != "symptom"])
        label = f"{lab[-1]} ({lab[0]})" if len(lab) > 1 else (lab[0] if lab else "")
        groups = {}
        for i in range(first, len(r)):
            v = clean(r[i])
            if not v:
                continue
            ref = clean(refs[i])
            part = clean(names[i]) + (f" ({ref})" if ref not in ("", "—", "-") else "")
            groups.setdefault("" if MARK.fullmatch(v) else v, []).append(part)
        if not label or not groups:
            continue
        txt = "; ".join((f"check order {k}: " if k else "") + "; ".join(v) for k, v in sorted(groups.items()))
        out.append(f"• **Symptom: {label}** — suspected parts: {txt}.")
    return out


def ec_matrix(rows):
    """Engine symptom matrix: one column per symptom, numbers give the order of inspection."""
    code_i = next(i for i, r in enumerate(rows[:5]) if "Warranty symptom code" in r[0] + r[1])
    codes = rows[code_i]
    names = rows[code_i - 1]
    cols = [i for i in range(len(codes)) if re.fullmatch(r"[A-Z]{2}", codes[i].strip())]
    last = len(codes) - 1
    parts, by_sym = [], {c: {} for c in cols}
    for r in rows[code_i + 1:]:
        lab = _uniq([clean(c) for c in r[:cols[0]]])
        if not lab:
            continue
        ref = clean(r[last]) if last not in cols else ""
        name = ": ".join(lab)
        marks = [(clean(names[c]), clean(r[c]), c) for c in cols if clean(r[c])]
        tail = f" ({ref})" if ref else ""
        if marks:
            parts.append(f"• {name}{tail}: " + "; ".join(f"{n} = {v}" for n, v, _ in marks) + ".")
        for _, v, c in marks:
            by_sym[c].setdefault(v, []).append(lab[-1] + tail)
    out = ["Chart written out as text. The numbers are the order of inspection: check 1 first.", "**By symptom:**"]
    for c in cols:
        if by_sym[c]:
            out.append(f"• **{clean(names[c])}** (code {clean(codes[c])}) — "
                       + "; ".join(f"check order {k}: {', '.join(v)}" for k, v in sorted(by_sym[c].items())) + ".")
    return out + ["**By system or part:**"] + parts


def schedule(rows):
    """Maintenance schedule: rows of work, columns of mileage."""
    hi = {}
    for i, r in enumerate(rows[:5]):
        t = clean(r[1]).lower()
        for k in ("miles", "km", "months"):
            if k in t:
                hi[k] = i
    if len(hi) < 3:
        return None
    mi, km, mo = rows[hi["miles"]], rows[hi["km"]], rows[hi["months"]]
    cols = [i for i in range(2, len(mi)) if re.fullmatch(r"[\d.]+", clean(mi[i]))]
    lo, up = clean(mi[cols[0]]), clean(mi[cols[-1]])
    out = [f"Chart written out as text, covering {lo},000 to {up},000 miles." .replace(".75,000", ",750").replace(".5,000", ",500")
           + " Each interval is miles (km, months), whichever comes first."]

    def th(s):
        return f"{int(round(float(clean(s).strip('()')) * 1000)):,}"
    for r in rows[max(hi.values()) + 1:]:
        name = clean(r[0])
        if not any(clean(c) for c in r[1:]):
            out.append(f"**{name}**")
            continue
        groups = {}
        whole = _uniq([clean(r[c]) for c in cols if len(clean(r[c])) > 6])     # a sentence across the whole row, not a mark
        for c in cols:
            if clean(r[c]) and not whole:
                groups.setdefault(clean(r[c]), []).append(f"{th(mi[c])} mi ({th(km[c])} km, {clean(mo[c])} months)")
        note, ref = clean(r[1]), clean(r[-1])
        what = " ".join(whole).rstrip(".") if whole else "; ".join(f"{k} at " + ", ".join(v) for k, v in groups.items()) or "no mark at these intervals"
        out.append(f"• {name}" + (f" [see {note}]" if note else "") + f": {what}."
                   + (f" Refer to {ref}." if ref not in ("", "-", "—") else ""))
    return out


def as_text(rows):
    """Paragraphs for a chart of one of these kinds, or None to keep it a table."""
    rows = [r for r in rows if any(c.strip() for c in r)]
    if len(rows) < 3 or len(rows[0]) < 8:
        return None
    if clean(rows[0][0]) == "Reference page":
        return nvh(rows)
    if any("Warranty symptom code" in r[0] + r[1] for r in rows[:5]):
        return ec_matrix(rows)
    if clean(rows[0][0]) == "MAINTENANCE OPERATION":
        return schedule(rows)
    return None
