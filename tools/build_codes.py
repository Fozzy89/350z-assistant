"""Trouble-code sheet: one short entry per code, taken from the manual's own detail tables.
Usage: python -I build_codes.py <build/fsm> <knowledge/quick-reference>"""
import collections, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kblib
build, out = Path(sys.argv[1]), Path(sys.argv[2])
sys.stdout.reconfigure(encoding="utf-8")
CODE = re.compile(r"(?<![\w-])([PUCB]\d[0-9A-F]{3})(?![0-9A-F])")
SYSTEM = {"EC": "engine (ECM)", "AT": "automatic transmission (TCM)", "BRC": "brakes: ABS / TCS / VDC",
          "SRS": "air bags (SRS)", "WT": "tire pressure monitoring", "BL": "immobilizer / keys (NATS)"}


def clean(s):
    s = re.sub(r"[-‐]\u00ad", "", s).replace("\u00ad", "")
    s = re.sub(r"(?<=[a-z])- (?=[a-z])", "", s)
    s = re.sub(r"(?<=[A-Z]{2})- (?=[A-Z]{2})", "", s)
    s = re.sub(r"\*[⁰¹²³⁴-⁹]+", "", s)
    return re.sub(r"\s+", " ", s).strip(" •").replace("emissionrelated", "emission-related")


def lst(s):
    return "; ".join(x.strip(" .") for x in re.split(r"\s*•\s*", clean(s)) if x.strip(" ."))


pages = {s: json.loads((build / "pages" / f"{s}.json").read_text(encoding="utf-8")) for s in SYSTEM}
idx = {}            # engine: code -> (CONSULT name, trips, MIL, reference page)
for pg in pages["EC"]:
    for e in pg["elements"]:
        if e["type"] == "table" and len(e["rows"][0]) == 8 and "DTC" in e["rows"][0][1]:
            for r in e["rows"]:
                m = CODE.search(r[1])
                if m:
                    idx[m[1]] = (clean(r[0]), clean(r[5]), clean(r[6]), clean(r[7]))
entries = collections.OrderedDict()     # (sec, code) -> list of dict


def add(sec, code, page, name, cond, cause, extra=""):
    e = {"page": page, "name": clean(name), "cond": lst(cond), "cause": lst(cause), "extra": extra}
    L = entries.setdefault((sec, code), [])
    for x in L:
        if x["cond"] == e["cond"] and x["name"] == e["name"]:
            return
    L.append(e)


for sec, pgs in pages.items():
    for pg in pgs:
        lab = pg["label"]
        for e in pg["elements"]:
            if e["type"] != "table":
                continue
            h = [clean(c).lower() for c in e["rows"][0]]
            for r in e["rows"][1:]:
                if sec == "EC" and h[0] == "dtc no." and "diagnosis name" in h[1]:
                    cs = CODE.findall(r[0])
                    bank = re.search(r"\(Bank \d\)", clean(r[0]))
                    cond = " ".join(x for x in r[2:-1])
                    if len(set(cs)) > 1:        # several codes share the cell: keep each with its own bank
                        cell = clean(r[0])
                        for c in dict.fromkeys(cs):
                            b = re.search(c + r"(?:(?!P\d).)*?\((Bank \d)\)", cell)
                            add(sec, c, lab, r[1] + (f" ({b[1]})" if b else ""), cond, r[-1])
                    elif cs:
                        add(sec, cs[0], lab, r[1] + (f" {bank[0]}" if bank else ""), cond, r[-1])
                elif sec == "AT" and "items (consult-iii" in h[0] and len(r) == 5 and "malfunction" in h[1]:
                    for c in dict.fromkeys(CODE.findall(r[2] + " " + r[3])):
                        add(sec, c, lab, r[0], r[1], "", f"Go to {clean(r[4])}.")
                elif sec == "BRC" and h[0] == "display item":
                    for c in CODE.findall(r[0]):
                        add(sec, c, lab, re.sub(r"\[.*?\]", "", r[0]), r[1], "", "Go to " + " or ".join(dict.fromkeys(re.findall(r"BRC-\d+", r[2]))) + ".")
                elif sec == "SRS" and h[0] == "diagnostic item":
                    for c in CODE.findall(r[0]):
                        add(sec, c, lab, re.sub(r"\[[A-Z]\d{4}\]", "", r[0]), r[1], "", f"Repair order: {clean(r[-1])}")
                elif sec == "WT" and h[0] == "dtc":
                    for c in CODE.findall(r[0]):
                        add(sec, c, lab, r[1], r[2], "", f"Go to {clean(r[3])}." if clean(r[3]) not in ("—", "-", "") else "")
                elif sec == "BL" and h[0].startswith("detected items"):
                    for c in CODE.findall(r[0] + r[1]):
                        add(sec, c, lab, re.sub(r"\[.*?\]", "", r[0]), r[2], "", clean(r[3]).rstrip(".") + ".")
B = kblib.Blocks()
B.start("[quick reference] Trouble code lookup — 2007 350Z — how to use")
B.add("One entry per trouble code (DTC), taken from the factory service manual. A code names the circuit or test that failed, "
      "not a part to replace: follow the diagnostic steps at the page shown. If U1000, U1001 or U1010 (CAN communication) is "
      "stored with other codes, diagnose that one first [EC-8].")
missing = [c for c in idx if ("EC", c) not in entries]
titles = {}
for pg in pages["EC"]:
    for e in pg["elements"]:
        if e["type"] == "h1" and e["text"].startswith("DTC"):
            for c in CODE.findall(e["text"]):
                titles.setdefault(c, (pg["label"], clean(e["text"])))
attl = {}
for pg in pages["AT"]:
    for e in pg["elements"]:
        if e["type"] == "h1" and e["text"].startswith("DTC"):
            for c in CODE.findall(e["text"]):
                attl.setdefault(c, clean(re.sub(r"^DTC\s+[PU]\d{4}\s*", "", e["text"])))
for (sec, c), L in entries.items():
    if sec == "AT" and c in attl:
        for e in L:
            e["name"] = f"{attl[c].capitalize() if attl[c].isupper() and '/' not in attl[c] and 'CAN' not in attl[c] else attl[c]} (CONSULT-III: {e['name']})"
for c in missing:
    if c in titles:
        entries[("EC", c)] = [{"page": titles[c][0], "name": re.sub(r"^DTC[ PU\d A-F,-]*(?= )", "", titles[c][1]).strip() or titles[c][1], "cond": "", "cause": "", "extra": ""}]
codes_dir = out / "Trouble codes"
codes_dir.mkdir(parents=True, exist_ok=True)
for f in codes_dir.glob("*.md"):
    f.unlink()
(codes_dir / "00 How to use.md").write_text(B.render(), encoding="utf-8")
biggest = 0
for (sec, code), L in sorted(entries.items(), key=lambda kv: (list(SYSTEM).index(kv[0][0]), kv[0][1])):
    first = L[0]
    B = kblib.Blocks()
    B.start(f"[{first['page']}] Trouble code {code}: {first['name']} — {SYSTEM[sec]} — 2007 350Z code lookup")
    if sec == "EC" and code in idx:
        nm, trip, mil, ref = idx[code]
        B.add(f"{code} on CONSULT-III: {nm}. Diagnosis starts at {ref}."
              + (f" Engine light (MIL) comes on after {trip} trip(s) [EC-48 to EC-52]." if mil == "×" and re.fullmatch(r"\d( or \d)?", trip) else
                 " Does not light the engine light (MIL)." if mil in ("—", "-") else ""))
    for e in L:
        t = ""
        if len(L) > 1 and (e["name"] != first["name"] or e["page"] != first["page"]):
            t += f"({e['page']}) {e['name']}. "
        if e["cond"]:
            t += f"Set when: {re.sub(r'^When (?=[a-zA-Z])', '', e['cond'])}. "
        if e["cause"]:
            t += f"Possible causes: {e['cause']}. "
        t = (t + e["extra"]).strip().replace("..", ".")
        if t:
            B.add(t, f"[{e['page']}] Trouble code {code}: {first['name']} — {SYSTEM[sec]} — 2007 350Z code lookup (continued)")
    biggest = max(biggest, B.stats()[1])
    (codes_dir / f"{code} {sec}.md").write_text(B.render(), encoding="utf-8")
(out / "Trouble codes (DTC) lookup.md").unlink(missing_ok=True)
print(len(entries), "codes", dict(collections.Counter(k[0] for k in entries)), "largest block", biggest, "| engine codes in the index with no entry:", [c for c in idx if not any(k[1] == c for k in entries)])
