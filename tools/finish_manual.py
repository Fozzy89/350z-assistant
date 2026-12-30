"""Last pass over the built manual (run after build_manual.py and build_torque_index.py). Never changes a value.
usage: finish_manual.py <knowledge> <everyday_words.txt>
- unreadable arrow characters (checked against the PDF pages: the printed sign is an arrow) become →
- notes next to misprints in the printed manual
- "Everyday words" line on passages, so plain questions find factory names"""
import re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import kblib
sys.stdout.reconfigure(encoding="utf-8")
kb = Path(sys.argv[1])
RULES = []
for line in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
    if line.strip() and not line.startswith("#"):
        s, t, u, w = line.split("|", 3)
        RULES.append((s, re.compile(t, 0 if t.isupper() else re.I), re.compile(u, re.I), [x.strip() for x in w.split(",")]))
used, stats = Counter(), Counter()

# (file part, page ref, exact printed text, note)
MISPRINTS = [
    ("EM-146", "EM-146", "2.132 - 2.140", "Note: 2.132 - 2.140 mm is the THICKNESS of the undersize bearing, never a size for the journal (the main journals are about 65 mm). The manual gives no journal size to grind to: grind so that the bearing clearance is right. EM-124 prints 2.633 - 2.641 mm for the same undersize bearing: the pages disagree, measure the new bearing."),
    ("EM-119", "EM-122", "Bearing housing grade No. 1", "Note: the letters A to D only show WHERE the four main journals are marked on the block. They are not grades. The grade of each journal is the letter or number stamped at that place; look each one up in the selection table."),
    ("MA-011", "MA-11", "DEXRON", "Note: the DEXRON / MERCON footnote (*3) belongs to the POWER STEERING fluid only. The automatic transmission takes Genuine NISSAN Matic J ATF and nothing else."),
    ("EM-107", "EM-112", "19.6 N·m (2.0 kg-m, 14 in-lb)", "Note: the manual prints “14 in-lb” for plug 1, but 19.6 N·m equals 14 ft-lb, so the unit is a misprint. Use 19.6 N·m."),
    ("BL-107", "BL-112", "23 ft-lb", "Note: 28 N·m equals about 21 ft-lb; the printed 23 ft-lb does not match. Use the N·m value."),
    ("BR-045", "BR-48", "0.020 mm (0.008 in)", "Note: 0.020 mm equals 0.0008 in; the printed 0.008 in is a misprint. Use the mm value."),
    ("BR-052", "BR-53", "0.020 mm (0.008 in)", "Note: 0.020 mm equals 0.0008 in; the printed 0.008 in is a misprint. Use the mm value."),
    ("RF-120", "RF-120", "2nd disconnect top of roof actuator harness connector right", "Note: in plain words, unplug the LEFT roof actuator connector first, then the RIGHT one."),
    ("EC-394", "EC-404", "ECM terminal 59 (bank 1) or 63 (bank 2) and CMP sensor (PHASE) terminal 2", "Note: “terminal 2” is a misprint here. The signal wire is sensor terminal 3 (wiring diagram EC-397 and EC-399); terminal 2 is the ground wire."),
    ("EM-044", "EM-51", "44.1 N·m (4.5 kg-m, 33 ft-lb)", "Note: ring gear stopper (flywheel lock) OUT before the crankshaft is turned clockwise again [EM-45]."),
    ("EM-070", "EM-70", "44.1 N·m (4.5 kg-m, 33 ft-lb)", "Note: ring gear stopper (flywheel lock) OUT before the crankshaft is turned clockwise again [EM-45]."),
    ("EM-044", "EM-45", "are located as shown in the figure", "Note, read from the picture: at the RIGHT top dead center the two cam noses of cylinder 1 point up and INWARD, toward each other, both valves closed. Noses outward or down on a lifter: one full turn more."),
    ("EM-053", "EM-55", "are located as shown in the figure", "Note, read from the picture: at the RIGHT top dead center the two cam noses of cylinder 1 point up and INWARD, toward each other, both valves closed. Noses outward or down on a lifter: one full turn more."),
    ("EM-107", "EM-115", "Position each ring with the gap as shown in the figure", "Note, read from the picture, as on a clock face from above with the piston front mark at twelve: top ring gap half past one, second ring gap and oil spacer gap half past seven, one oil rail gap half past ten, the other half past four."),
    ("CL-016", "CL-17", "0.3 mm (0.012 in)", "Note: this is the depth that is LEFT above the rivet heads. Less than 0.3 mm (0.012 in) left = worn out, replace. More than that = still good."),
    ("AT-012", "AT-12", "using “COLD” range", "Note: COLD is only the first check. The one that counts is HOT at about 65°C (149°F) after a 5 minute drive, and the gauge goes in REVERSED for reading [AT-13]."),
    ("AT-246", "AT-250", "Oil pan mounting bolts (34)", "Note: 34 is the number in the picture, not a count. The pan has 22 bolts; their tightening order is on AT-222."),
    ("FSU-021", "FSU-21", "683 mm (26.89 in)", "Note: wheelarch height is measured from the GROUND straight up to the edge of the wheel arch, not from the wheel center."),
    ("RSU-018", "RSU-18", "706 mm (27.80 in)", "Note: wheelarch height is measured from the GROUND straight up to the edge of the wheel arch, not from the wheel center."),
    ("WW-029", "WW-30", "18 ft-lb", "Note: 23.6 N·m equals about 17 ft-lb. Use the N·m value."),
]
noted = set()

def words_for(ref, chain):
    sec = ref.split("-")[0].split(" ")[0]
    parts = [p.replace(" (continued)", "").strip() for p in chain.split(" › ")]
    out = []
    for i, (s, t, u, w) in enumerate(RULES):
        if s == sec and t.search(parts[0]) and u.search(" › ".join(parts[1:]) or "."):
            used[i] += 1
            out += [x for x in w if x not in out]
    return out

# EC-423: the P0443 topic is headed only "Description" in the manual
T = "DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE"
old = next((kb / "manual").rglob("EC-423 Description.md"), None)
if old:
    t = old.read_text(encoding="utf-8").replace("# [EC-423] Description ›", f"# [EC-423] {T} › Description ›").replace("# [EC-423] Description —", f"# [EC-423] {T} › Description —")
    new = "EC-423 Dtc P0443 Evap Canister Purge Volume Control Solenoid Valve - Description.md"
    (old.parent / new).write_text(t, encoding="utf-8")
    old.unlink()
    for c in old.parent.glob("EC-000*.md"):
        c.write_text(c.read_text(encoding="utf-8").replace("| Description | EC-423 | 14920 | EC-423 Description.md |", f"| {T} - Description | EC-423 | 14920 | {new} |"), encoding="utf-8")
page_words = {}
for f in sorted((kb / "manual").rglob("*.md")):
    text = f.read_text(encoding="utf-8")
    stats["arrows"] += text.count("\ufffd")
    text = text.replace("\ufffd", "→")
    if "Contents of section" in f.name:
        f.write_text(text, encoding="utf-8")
        continue
    blocks, seen = re.split(r"(?m)^(?=# )", text), set()
    for i, b in enumerate(blocks):
        m = re.match(r"# \[([^\]]+)\] (.*?) — 2007 350Z service manual", b)
        if not m:
            continue
        ref, chain = m[1], m[2]
        for part, page, printed, note in MISPRINTS:
            if f.name.startswith(part) and ref == page and printed in b and note not in b:
                b = b.rstrip() + "\n\n" + note + "\n\n"
                noted.add((page, printed))
        base = chain.replace(" (continued)", "")
        w = words_for(ref, chain)
        if w:
            page_words.setdefault(ref, [])
            page_words[ref] += [x for x in w if x not in page_words[ref]]
        if w and base not in seen and "overview of this file" not in b.split("\n", 1)[0]:
            line = "Everyday words: " + ", ".join(w[:9]) + "."
            if kblib.est_tokens(b) + kblib.est_tokens(line) <= 430 and "Everyday words:" not in b:
                b = b.rstrip() + "\n\n" + line + "\n\n"
                stats["passages"] += 1
                seen.add(base)
        blocks[i] = b
    f.write_text("".join(blocks).rstrip() + "\n", encoding="utf-8")
for f in sorted((kb / "quick-reference" / "Torque index").glob("*.md")):
    text = f.read_text(encoding="utf-8")
    m = re.match(r"# \[([^\]]+)\]", text)
    w = page_words.get(m[1]) if m else None
    if not w or "Everyday words:" in text:
        continue
    blocks = re.split(r"(?m)^(?=# )", text)
    for i, b in enumerate(blocks):
        line = "Everyday words: " + ", ".join(w[:9]) + "."
        if b.strip() and kblib.est_tokens(b) + kblib.est_tokens(line) <= 430:
            blocks[i] = b.rstrip() + "\n\n" + line + "\n\n"
            stats["torque passages"] += 1
    f.write_text("".join(blocks).rstrip() + "\n", encoding="utf-8")
om = kb / "owners-manual"
for f in om.glob("*.md"):
    t = f.read_text(encoding="utf-8")
    if "\ufffd" in t:
        f.write_text(t.replace("\ufffd", "•"), encoding="utf-8")
print(dict(stats))
print("rules that match nothing:", ["|".join((r[0], r[1].pattern, r[2].pattern)) for i, r in enumerate(RULES) if not used[i]])
print("misprint notes not placed:", [(m[1], m[2]) for m in MISPRINTS if (m[1], m[2]) not in noted])
