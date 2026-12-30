"""Last build step: takes out what cannot apply to the friend's car (2007 350Z, 5-speed AUTOMATIC, hard-top COUPE, standard brakes; user, Dec 28).
usage: his_car.py <knowledge>     Only touches the generated copy; build/ and tools/sheets keep everything. Leave this step out to get the full pack again."""
import re, shutil, sys
from collections import Counter
from pathlib import Path
kb = Path(sys.argv[1]); n = Counter(); log = []
sys.stdout.reconfigure(encoding="utf-8")
for d in (kb / "manual").iterdir():
    if d.name.split()[0] in ("CL", "MT", "RF"):
        n["section files"] += len(list(d.glob("*.md"))); shutil.rmtree(d)
SHEETS = ["Clutch", "Brembo brakes", "Manual gearbox oil", "Clutch bleeding and pedal", "Clutch master cylinder", "Shift lever manual", "Manual gearbox rebuild", "Trunk lid roadster",
          "Soft top stuck", "Soft top removal", "Clutch slips", "Clutch does not release", "Clutch noises", "Manual gearbox trouble", "Soft top stops at one step", "Clutch pedal on the floor", "Roadster top stuck halfway"]
COMMON = ["Manual transmission", "Brembo", "Clutch bolts", "Gearbox trouble"]
KNOWN = ["Click, pop or knock felt at the clutch pedal", "Clutch pedal sticks", "Does NOT apply to the 2007 350Z External clutch slave", "Does NOT apply to the 2007 350Z Weak synchros"]
q = kb / "quick-reference"
SUF = {"Job sheets": "job", "Fault finding": "fault finding", "When things go wrong": "what to do"}
for s in SHEETS:
    f = [x for d, e in SUF.items() for x in (q / d).glob("*.md") if x.stem.split(" ", 1)[1] == f"{s} {e}"]
    assert len(f) == 1, (s, f); f[0].unlink(); n["sheets"] += 1
for s in COMMON:
    f = [x for x in (q / "Common jobs").glob("*.md") if x.stem.split(" ", 1)[1] == s]; assert len(f) == 1, (s, f); f[0].unlink(); n["common"] += 1
for s in KNOWN:
    f = list((q / "Known issues").glob(s + "*.md")); assert len(f) == 1, (s, f); f[0].unlink(); n["known"] += 1
for f in list((q / "Torque index").glob("*.md")):
    if re.match(r"(CL|MT|RF)-", f.stem) or re.search(r"roadster|trunk lid|soft top|brembo|clutch pedal|M T model", f.stem, re.I) and not re.search(r"coupe|other than|without|standard", f.stem, re.I):
        log.append("TORQUE " + f.stem); f.unlink(); n["torque files"] += 1
# the squeak and rattle pages are printed five times (BL, EI, GW, IP, SE) and fill all five search results: only the GW copy stays
import difflib
_t = lambda f: re.sub(r"\s+", " ", re.sub(r"^#.*$", "", re.sub(r"[A-Z]{2}-\d+", "", f.read_text(encoding="utf-8")), flags=re.M))
_c = [f for f in (kb / "manual").rglob("*.md") if "Squeak And Rattle Trouble Diagnoses" in f.stem]
_k = {f.stem.split(" - ")[-1]: _t(f) for f in _c if f.stem.startswith("GW-")}; assert len(_k) == 2, _k.keys()
for f in _c:
    if f.stem.startswith("GW-"): continue
    r = difflib.SequenceMatcher(None, _k[f.stem.split(" - ")[-1]], _t(f), autojunk=False).ratio(); assert r > 0.9, (f, r); log.append(f"COPY {f.stem} {r:.3f}"); f.unlink(); n["squeak copies"] += 1
# headings that name only the other variant
OUT = re.compile(r"\((?:models )?with brembo|with brembo calipers|for roadster|\(roadst[ae]r|roadst[ae]r models|for roadst[ae]r models|soft top|\bM/T models?\b|\(M/T\)|TRUNK LID|manual transmission|TRUNK ROOM TRIM", re.I)
KEEP = re.compile(r"other than|without brembo|except|coupe|A/T", re.I)
for f in sorted((kb / "manual").rglob("*.md")) + sorted((q / "Torque index").glob("*.md")):
    t = f.read_text(encoding="utf-8"); parts = re.split(r"(?m)^(?=# )", t); keep = []
    for b in parts:
        h = b.split("\n", 1)[0]
        hh = re.sub(r"Torque: [^›]*›", "", h.split(" — 2007 350Z")[0])  # chapter names of the torque index name both variants
        if h.startswith("# ") and OUT.search(hh) and not KEEP.search(hh):
            n["blocks"] += 1; log.append(h[:170])
        else:
            keep.append(b)
    if "Torque index" in str(f):
        k2 = []
        for b in keep:
            L = b.split("\n"); M = [l for l in L if not (l.startswith("|") and OUT.search(l) and not KEEP.search(l))]
            n["torque rows"] += len(L) - len(M); k2.append("\n".join(M))
        keep = k2
    new = "".join(keep)
    if new != t:
        if re.search(r"(?m)^# ", new): f.write_text(new, encoding="utf-8")
        else: f.unlink(); n["files emptied"] += 1
# the written sheets: single lines and steps for the other gearbox, body or brakes
VAR = re.compile(r"^(\d+\. |- )?(manual gearbox\b(?!, differential)|manual:|6-speed\b|6MT\b|with manual\b|roadster\b|brembo\b|clutch pedal stays\b)", re.I)
DROP = re.compile(r"^brembo calipers, front and rear|manual gearbox: what to do|shift knob, manual gearbox|old flywheel be used|park/neutral switch, manual gearbox|^manual gearbox: switch and wires|third brake light, roadster|soft top leaks around the door|trunk and rear trims, roadster|^roadster: button dead", re.I)
TAIL = re.compile(r"(?<=[.\])]) (?:Manual gearbox|Manual|Brembo|Roadster): ")
SWAP = [("Clutch pedal fully down, or lever in P or N", "Lever in P or N"), ("MANUAL GEARBOX, DIFFERENTIAL:", "DIFFERENTIAL:"), ("manual gearbox 75W-85 or 75W-90 API GL-4; ", "")]
for d in ("Job sheets", "Fault finding", "When things go wrong", "Common jobs"):
    for f in sorted((q / d).glob("*.md")):
        t = f.read_text(encoding="utf-8"); blocks = re.split(r"(?m)^(?=# )", t); done = []; cutb = False
        PTR = re.compile(r"(?m)^NOT THE END.*\n?")
        for i in range(len(blocks) - 1, 0, -1):   # whole blocks for the manual gearbox: out, the stage before points to the one after
            h = blocks[i].split("\n", 1)[0]; part = h.split(" — ")[1] if h.count(" — ") else ""
            if DROP.search(part):
                m = PTR.search(blocks[i]); blocks[i-1] = PTR.sub(lambda _: m[0] if m else "", blocks[i-1]); log.append(f"BLOCK {f.stem}: {h[:230]}"); n["sheet blocks"] += 1
                del blocks[i]; cutb = True
        if cutb:
            K = [i for i, b in enumerate(blocks) if b.startswith("# ")]
            for k, i in enumerate(K): blocks[i] = re.sub(r"\b(stage|part) \d+ of \d+", lambda m: f"{m[1]} {k+1} of {len(K)}", blocks[i], count=1)
        for b in blocks:
            out, skip, cut = [], False, False
            for l in b.split("\n"):
                if skip and re.match(r"\d+\. ", l): cut = True; log.append(f"SUB {f.stem}: {l[:150]}"); continue
                skip = False
                for a, c in SWAP:
                    if a in l: l = l.replace(a, c); n["lines reworded"] += 1
                m = VAR.match(l)
                if m:
                    a = re.search(r"\bAutomatic: ", l)
                    if a: l = (m[1] or "") + l[a.start():]; n["lines reworded"] += 1; log.append(f"AUTO {f.stem}: {l[:150]}")
                    else: skip = l.rstrip().endswith(":"); cut = True; n["lines"] += 1; log.append(f"LINE {f.stem}: {l[:150]}"); continue
                for m in reversed(list(TAIL.finditer(l))):   # a last sentence only for the other variant
                    if not re.search(r"automatic|\bAll:|standard|coupe", l[m.end():], re.I): log.append(f"TAIL {f.stem}: {l[m.start():][:200]}"); l = l[:m.start()]; n["sentences"] += 1
                out.append(l)
            if cut and not re.search(r"\bsteps? \d", b):  # close the gaps in the numbering
                k = 0
                for i, l in enumerate(out):
                    m = re.match(r"(\d+)\. ", l)
                    if not m: k = 0 if l.startswith("- ") and l.rstrip().endswith(":") else k; continue
                    k = 1 if m[1] == "1" else k + 1; out[i] = f"{k}. " + l[m.end():]
            elif cut: log.append(f"NUMBERS KEPT {f.stem}: {b[:120]}")
            done.append("\n".join(out))
        if "".join(done) != t: f.write_text("".join(done), encoding="utf-8"); n["sheets trimmed"] += 1
# the fluid table of the manual: his gearbox takes only Matic J, so the manual gearbox oil line goes
for f in q.parent.glob("manual/MA*/MA-011*.md"):
    t = f.read_text(encoding="utf-8"); new = re.sub(r"(?m)^\| Manual transmission gear oil .*\n", "", t)
    if new != t: f.write_text(new, encoding="utf-8"); n["fluid table lines"] += 1
for f in list((q / "Part numbers").glob("*.md")):
    if re.search(r"non-brembo|A C compressor", f.stem, re.I): continue   # the STANDARD pad kits are called "standard (non-Brembo)"
    if re.search(r"brembo|clutch pedal|roadster|soft top|^clutch |, clutch |manual transmission|LSD, manual|control \(shift\) lever|shift control \(striking|^concentric slave", f.stem, re.I): log.append("PART " + f.stem); f.unlink(); n["part files"] += 1
Path(__file__).parent.parent.joinpath(".tmp/his_car.log").write_text("\n".join(log), encoding="utf-8")
print("his car:", dict(n))
