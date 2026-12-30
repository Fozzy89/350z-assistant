"""Every tightening torque in the manual, grouped by section and drawing/procedure, one line per fastener with its page.
Usage: python -I build_torque_index.py <build/fsm> <knowledge/quick-reference> <knowledge/manual>"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kblib
build, out = Path(sys.argv[1]), Path(sys.argv[2])
man = Path(sys.argv[3])
sys.stdout.reconfigure(encoding="utf-8")
NAMES = {"ACC": "Accelerator pedal", "AT": "Automatic transmission (5AT)", "ATC": "Air conditioning", "BL": "Doors, hood, trunk, soft top locks",
         "BR": "Brakes", "BRC": "ABS / VDC", "CL": "Clutch", "CO": "Engine cooling", "EC": "Engine control", "EI": "Exterior trim and bumpers",
         "EM": "Engine mechanical (VQ35HR)", "EX": "Exhaust", "FAX": "Front axle", "FL": "Fuel system", "FSU": "Front suspension",
         "GI": "General", "GW": "Glass", "IP": "Instrument panel", "LT": "Lights", "LU": "Engine lubrication", "MA": "Maintenance",
         "MT": "Manual transmission (6MT)", "PB": "Parking brake", "PR": "Propeller (drive) shaft", "PS": "Power steering", "RAX": "Rear axle",
         "RF": "Roof / soft top", "RFD": "Rear final drive (differential)", "RSU": "Rear suspension", "SB": "Seat belts", "SC": "Starting and charging",
         "SE": "Seats", "SRS": "Air bags", "WT": "Wheels and tires", "WW": "Wipers and washers"}


LAY = [   # what a home mechanic calls it, put next to Nissan's name; (sections, Nissan's name, everyday name)
    ("BR", r"torque members?(?: mounting)?(?: fixing)? bolts?", "caliper bracket bolts"), ("BR", r"sliding pin bolts?", "caliper slide pin bolts"), ("BR", r"union bolts?", "banjo bolt"),
    ("BR CL", r"(?:air )?bleed(?:er)? valves?", "bleeder screw"), ("CL", r"clutch cover", "pressure plate"), ("CL MT", r"\bCSC\b", "clutch slave cylinder"),
    ("EM", r"rocker covers?", "valve cover"), ("EM", r"intake manifold collector", "plenum"), ("EM EC FL", r"fuel tubes?", "fuel rail"), ("EM", r"front timing chain case", "timing cover"),
    ("EM", r"crankshaft pulley", "harmonic balancer, crank pulley"), ("EM", r"camshaft sprockets?", "cam gear"), ("EM EX", r"three way catalysts?", "catalytic converter"),
    ("EM EC EX", r"heated oxygen sensors?", "O2 sensor"), ("EM EC EX", r"air fuel ratio (?:\(A/F\) )?sensors?", "front O2 sensor"), ("CO", r"water inlet(?: and thermostat assembly)?", "thermostat housing"),
    ("FSU FAX", r"transverse link", "lower control arm"), ("FSU FAX", r"upper link", "upper control arm"), ("FSU FAX", r"compression rod", "tension rod"),
    ("FSU RSU", r"stabilizer connecting rod", "sway bar end link"), ("FSU RSU", r"stabilizer (?:bar|clamp)", "sway bar"), ("FAX PS", r"steering outer socket|outer socket", "tie rod end"), ("PS", r"inner socket", "inner tie rod"),
    ("PR RFD MT AT", r"propeller shaft", "driveshaft"), ("RAX RFD", r"drive shaft", "axle shaft"), ("RFD RAX RSU PR", r"final drive", "differential")]


def lay(sec, s):
    for secs, pat, word in LAY:
        if sec in secs.split() and word.lower() not in s.lower():
            s = re.sub(r"\b(?:" + pat + r")(?![\w-])", lambda m: f"{m[0]} ({word})", s, count=1, flags=re.I)
    return s


def clean(s):
    s = re.sub(r"\[(?:dark )?wrench symbol\]", "", s).replace("**", "")
    return re.sub(r"\s+", " ", s).strip(" :•|")


# torques printed in the written steps, read from the finished manual files so that headings match them
textrows = {}
for f in sorted(man.rglob("*.md")):
    raw = f.read_text(encoding="utf-8")
    prev = []
    for b in re.split(r"(?m)^(?=# \[)", raw):
        m = re.match(r"# \[([A-Z]+)-(\d+)\] ([^\n]*)", b)
        if not m:
            continue
        heading = re.sub(r" \(continued\)| — .*$", "", m[3])
        for l in b.split("\n")[1:]:
            if not l.strip() or l.lstrip().startswith(("|", "[Figure", "(table", "- ", "Torque", "In this file", "Marked in the figure", "    [white", "[white")) or "white arrow" in l or "test load" in l or "Rotate crankshaft" in l or m[1] == "GI" or (m[1], m[2]) == ("EM", "134"):
                continue
            c = clean(l)
            c = re.sub(r"^•\s*", "", c)
            if (re.search(r"\d\s*N·m", c) or re.search(r"\d+ degrees clockwise|\d+ degrees \(", c)) and "kg-m, ft-lb), Unit" not in c:
                p = prev[-1] if prev else ""
                if prev[-2:-1] and len(p) < 45 and not re.search(r"N·m", prev[-2]) and re.match(r"(1st|2nd|M\d|\d+ mm)", p):
                    p = prev[-2] + " " + p
                textrows.setdefault(m[1], []).append((f"{m[1]}-{m[2]}", heading, "" if re.search(r"degrees", c) else p, c))
            prev.append(c)
for L in textrows.values():
    L.sort(key=lambda r: int(r[0].split("-")[1]))
figs = json.loads((build / "figures.json").read_text(encoding="utf-8"))
B = kblib.Blocks()
B.start("[quick reference] Torque index — every tightening torque in the 2007 350Z manual, by section")
B.add("Each line: fastener, torque, page in brackets. Numbers in round brackets after a part are its number in that page's drawing. "
      "Where a job has steps, an order or an angle (cylinder head, main and rod bolts, crankshaft pulley, intake manifold, rocker covers, "
      "timing cases), open the page itself: a single line here is not the whole procedure.")
nfig = nrow = ntext = 0
for sec in sorted(NAMES):
    name = NAMES[sec]
    pages = json.loads((build / "pages" / f"{sec}.json").read_text(encoding="utf-8")) if (build / "pages" / f"{sec}.json").exists() else []
    h1 = {p["label"]: next((clean(e["text"]) for e in p["elements"] if e["type"] == "h1"), "") for p in pages}
    vp = build / "vision" / f"{sec}.json"
    if vp.exists():
        vis = json.loads(vp.read_text(encoding="utf-8"))
        where = {str(f["xref"]): [u["label"] for u in f["uses"]] for f in figs.get(sec, [])}
        byid = {f["fig_id"]: [u["label"] for u in f["uses"]] for f in figs.get(sec, []) if f["fig_id"]}
        order = sorted(vis.items(), key=lambda kv: int(re.sub(r"\D", "", (where.get(kv[0]) or byid.get(kv[0]) or ["0"])[0]) or 0))
        for key, d in order:
            labs = where.get(key) or byid.get(key) or []
            if not d["rows"]:
                continue
            if not labs:
                print("no page for figure", sec, key)
                continue
            lab = labs[0]
            nfig += 1
            head = f"[{lab}] Torque: {name} › {lay(sec, d['title'])} — 2007 350Z torque index"
            B.start(head)
            if len(labs) > 1:
                B.add("Same drawing also on " + ", ".join(labs[1:]) + ".")
            for r in d["rows"]:
                nrow += 1
                B.add(f"{lay(sec, r['part'])}: {r['torque']}" + (f" — {r['notes']}" if r["notes"] else "") + f" [{lab}]", head + " (continued)")
            if d["notes"]:
                B.add(f"Note [{lab}]: {d['notes']}", head + " (continued)")
            if d["replace"]:
                B.add(f"Always replace with new after disassembly [{lab}]: " + "; ".join(d["replace"]) + ".", head + " (continued)")
    seen, last = set(), None
    for lab, heading, prev, t in textrows.get(sec, []):
        k = (lab, prev, t)
        if k in seen:
            continue
        seen.add(k)
        ntext += 1
        head = f"[{lab}] Torque in the written steps: {name} › {heading} — 2007 350Z torque index"
        if head != last:
            B.start(head)
            last = head
        B.add((f"{prev} → " if prev else "") + f"{t} [{lab}]", head + " (continued)")
out.mkdir(parents=True, exist_ok=True)
nf = kblib.write_items(B.render(), out / "Torque index", lambda h: "00 How to use" if "how to use" in h.lower() else re.sub(r"^\[(.+?)\] Torque( in the written steps)?: .*? › ", lambda m: m[1] + (" steps " if m[2] else " "), h).split(" — ")[0])
(out / "Torque index by section.md").unlink(missing_ok=True)
print(nf, "torque files")
print(nfig, "drawings", nrow, "rows", ntext, "text torques; blocks/max", B.stats())
