"""Fuse, relay and airbag flash-code sheets. Ratings were read from the pictures on the pages named (the text layer has none).
usage: build_electrical.py <knowledge/manual> <knowledge/quick-reference>"""
import re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import kblib
sys.stdout.reconfigure(encoding="utf-8")
manual, out = Path(sys.argv[1]), Path(sys.argv[2])
S = "— 2007 350Z"
B = kblib.Blocks()
JB = {1: 10, 5: 15, 6: 10, 7: 15, 8: 10, 9: 10, 10: 15, 11: 15, 12: 10, 13: 10, 14: 10, 15: 15, 17: 15, 18: 10, 19: 10, 20: 10, 21: 10, 22: 10}
BOX = {32: 10, 33: 10, 34: 15, 35: 15, 36: 10, 37: 15, 38: 10}
IPDM = {71: 10, 72: 10, 73: 30, 74: 10, 75: 20, 76: 15, 77: 15, 78: 15, 79: 10, 80: 20, 81: 15, 82: 10, 83: 10, 84: 10, 85: 15, 86: 15, 87: 15, 88: 15, 89: 10}
LINK = {"A": 140, "B": 100, "C": 80, "D": 60, "E": 80, "F": 40, "G": 40, "H": 40, "I": 40, "J": 50, "K": 30, "L": 30, "M": 40}
where = {**{n: ("inside fuse block (J/B)", "PG-85") for n in JB}, **{n: ("engine bay fuse, fusible link and relay box", "PG-86") for n in BOX},
         **{n: ("engine bay IPDM E/R", "PG-23") for n in IPDM}}
amps = {**JB, **BOX, **IPDM}
lst = lambda d: ", ".join(f"No. {n} = {a}A" for n, a in d.items())

# what each fuse feeds: only where the manual's text names the fuse
feeds, clash = defaultdict(dict), []
for f in sorted(manual.rglob("*.md")):
    ref = topic = None
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"# \[([^\]]+)\] (.*?) — 2007", line)
        if m:
            ref, topic = m[1], m[2].replace(" (continued)", "").split(" › ")[0].strip()
            continue
        for a, n in re.findall(r"(\d+) ?A? fuse ?[\[(]No\. ?(\d+)", line):
            n = int(n)
            if n in amps and int(a) != amps[n]:
                clash.append((ref, n, a, amps[n]))
            if topic and n in amps and ref and "-" in ref and " to " not in ref:
                feeds[n].setdefault(topic, ref)
print("fuses with a named use:", len(feeds), "| rating in text differs from the picture:", clash)

h = f"[PG-85] Fuse box inside the car: fuse block (J/B) fuse amps and relays {S} fuses and relays"
B.start(h)
B.add("Everyday words: interior fuse box, cabin fuse panel, fuse diagram, fuse amps, blower relay location, accessory relay location.")
B.add("Fuse ratings: " + lst(JB) + ". Positions 2, 3, 4 and 16 are empty. There are two spare fuses at the end [PG-85].")
B.add("Relays on the back of this block: blower relay and accessory relay [PG-85].")
h = f"[PG-86] Fuse box in the engine bay: fuse, fusible link and relay box near the battery {S} fuses and relays"
B.start(h)
B.add("Everyday words: under hood fuse box, horn relay location, where is the horn relay, shift lock relay, main fuse, battery fuse.")
B.add("Relays: the horn relay and the shift lock relay (A/T) are in this box, side by side at one end [PG-86] [PG-70]. Canada cars have a daytime light relay in a separate relay box [PG-86].")
B.add("Fuse ratings: " + lst(BOX) + ". Position 31 is empty [PG-86].")
B.add("Fusible links in this box: " + ", ".join(f"{k} = {LINK[k]}A" for k in "FGHIJKLM") + ". Fusible link holder on the battery (+) terminal: "
      + ", ".join(f"{k} = {LINK[k]}A" for k in "ABCDE") + " [PG-86].")
h = f"[PG-23] IPDM E/R fuse and relay box in the engine bay {S} fuses and relays"
B.start(h)
B.add("Everyday words: under hood relay box, fuel pump relay location, starter relay, cooling fan relay, headlight relay, ECM relay, engine fuses.")
B.add("Fuse ratings: " + lst(IPDM) + " [PG-23].")
B.add("Relays in the IPDM E/R: ECM relay, headlamp high relay, headlamp low relay, starter relay, ignition relay, throttle control motor relay, fuel pump relay, "
      "cooling fan relays 1, 2 and 3. One position (front fog lamp relay) is not used [PG-23]. Self test that runs lamps, wipers and fans: see Auto Active Test [PG-20].")
for n in sorted(feeds):
    box, pg = where[n]
    h = f"[{pg}] Fuse No. {n} ({amps[n]}A), {box}: what it feeds {S} fuses and relays"
    B.start(h)
    B.add("Systems whose description in the manual names this fuse: " + "; ".join(f"{t} [{r}]" for t, r in list(feeds[n].items())[:14]) + ".")
    B.add("The list comes from the written descriptions only, so the fuse may feed other circuits too; the wiring diagrams show all of them.")
nf = kblib.write_items(B.render(), out / "Fuses and relays", lambda h: re.sub(r"^\[[^\]]+\] ", "", h).split(" — ")[0])

F = kblib.Blocks()
h = f"[SRS-33] Airbag light flash codes: how to read them without a scan tool {S} airbag flash codes"
F.start(h)
F.add("Everyday words: airbag light blinking, count the blinks, read airbag codes with the key, SRS light flashing.")
F.add("Diagnosis mode [SRS-33]: 1. Ignition ON. 2. After the AIR BAG lamp has been lit for 7 seconds, turn the ignition OFF within 1 second. 3. Wait more than 3 seconds. "
      "4. Repeat steps 1 to 3 two times. 5. Ignition ON. It will not enter this mode if no fault is found in User mode.")
F.add("Reading it: after the first 7 seconds the lamp repeats a long flash and then short 0.5-second flashes. Count the short flashes. One long flash of 3 seconds is list A; two long flashes of 1.5 seconds each is list B [SRS-33] [SRS-34] [SRS-35].")
A = [(1, "front RH (passenger side) seat belt pre-tensioner circuit", "SRS-34", ""), (2, "driver air bag module circuit", "SRS-33", "replace the spiral cable, then "),
     (3, "front LH (driver side) seat belt pre-tensioner circuit", "SRS-34", ""), (5, "OCS control unit (occupant classification, passenger seat sensor)", "SRS-36", "replace the front passenger seat cushion with the OCS control unit as an assembly, then the diagnosis sensor unit."), (6, "crash zone sensor circuit", "SRS-34", "replace the crash zone sensor, then the diagnosis sensor unit, then "),
     (7, "diagnosis sensor unit (airbag control unit) circuit", "SRS-33", "replace the diagnosis sensor unit, then "), (8, "front passenger air bag module circuit", "SRS-34", ""),
     (11, "front passenger air bag OFF indicator lamp", "SRS-36", "replace the front passenger air bag off indicator unit, then the diagnosis sensor unit, then ")]
L = [(1, "front RH side air bag module circuit", "SRS-35", ""), (2, "front LH side air bag module circuit", "SRS-35", ""),
     (3, "RH side air bag (satellite) sensor circuit", "SRS-35", "replace the RH satellite sensor, then the diagnosis sensor unit, then "),
     (4, "LH side air bag (satellite) sensor circuit", "SRS-35", "replace the LH satellite sensor, then the diagnosis sensor unit, then "),
     (5, "RH side curtain air bag module circuit", "SRS-36", ""), (6, "LH side curtain air bag module circuit", "SRS-36", "")]
for name, rows, pat in (("A", A, "one 3-second flash, then"), ("B", L, "two 1.5-second flashes, then")):
    h = f"[{rows[0][2]}] Airbag light flash codes, list {name}: {pat} short blinks {S} airbag flash codes"
    F.start(h)
    F.add("Everyday words: airbag light blinks, how many flashes, blink code meaning.")
    for n, what, pg, extra in rows:
        F.add(f"{n} flash{'es' if n > 1 else ''} ({n} blink{'s' if n > 1 else ''}) after {pat.split(',')[0]}: {what}. Repair order: check the harness connections, replace the harness if it has visible damage, {extra}{'' if extra.endswith(".") else 'replace the related harness'} [{pg}].", h + " (continued)")
    if name == "A":
        F.add("Only the 3-second flash repeating, with no short flashes: an old fault is still stored; erase the memory [SRS-33].", h + " (continued)")
nf2 = kblib.write_items(F.render(), out / "Airbag flash codes", lambda h: re.sub(r"^\[[^\]]+\] ", "", h).split(" — ")[0])
print(nf, "fuse files", nf2, "airbag files", B.stats(), F.stats())
