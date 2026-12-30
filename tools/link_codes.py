"""link_codes.py KB : every trouble-code card names the fault finding sheet that covers the code, so the assistant searches for it next. Source of the names: tools/sheets/faults."""
import re, sys
from pathlib import Path
kb = Path(sys.argv[1]); C = {}; S = {}
for f in (kb / "quick-reference/Trouble codes").glob("*.md"):
    m = re.match(r"[PUBC][0-9A-F]{4}", f.name)
    if m: C.setdefault(m.group(0), []).append(f)
for f in Path("tools/sheets/faults").glob("*.txt"):
    t = f.read_text(encoding="utf-8"); h = t.split("\n")[0]; name = h.split("|")[0].replace("=", "").strip()
    if name == "Several codes at once": continue
    for c in C:
        k = t.count(c)
        if k: S.setdefault(c, []).append((0 if c in h else 1, -k, name))
FALL = [(r"B1", "Airbag codes"), (r"C11", "ABS unit codes"), (r"P030", "Misfire"), (r"P17", "Automatic gearbox codes")]
FIX = {c: "Throttle codes" for c in ("P0223", "P0227", "P0228", "P2123", "P2128", "P2132", "P2133")}
names = {f.read_text(encoding="utf-8").split("|")[0].replace("=", "").strip() for f in Path("tools/sheets/faults").glob("*.txt")}
for _, x in FALL: assert x in names, (x, sorted(names))
OILP = "Came right after a chain, front cover, head or gallery job: do NOT start it again, check the timing marks and tensioner pins first. Otherwise FIRST: engine oil level, then measure the oil PRESSURE, before any solenoid or sensor. Do not drive it until the pressure is known: blown oil gallery gaskets are the known cause of this code on this engine."
MISF = "FIRST: engine light FLASHING means engine off, do not drive on. Test without a meter, but the engine cover, air cleaner cases and throttle bodies come off first [EM-31], sheet Spark plugs: swap this cylinder's coil with one of the other bank, put all back, CLEAR the code, start it. The code moves with the coil: coil bad. It stays: spark plug, then injector, then compression. Two codes side by side (such as 2 and 4) do NOT prove a head gasket: only if both have low COMPRESSION that stays low with a little oil in [EM-90]."
CAM = "Each rocker cover has two sensors side by side: the cam sensor (PHASE) is the INNER one. No 5V at its plug does not mean only a wire: another sensor on the same supply may be shorted, unplug them one by one."
EVAP = "Cap already new or good? Next at home, before a smoke test: the hoses between purge valve, canister and tank (cracked, loose, kinked), the purge valve (unplugged, no air may pass), the vent valve and its O-ring, the fuel pump seal if the tank was open lately."
STOP = {"P0011": OILP, "P0021": OILP, "P0300": MISF, "P0340": CAM, "P0345": CAM, "P0442": EVAP, "P0455": EVAP, "P0456": EVAP,
        **{f"P030{n}": MISF for n in range(1, 7)},
        "P0717": "This is the INPUT (turbine) sensor: not sold alone, the valve body with computer is replaced. The rear extension stays on (that is only for P0720).",
        "P1610": "Lock mode, caused by five starts with a refused key: stop trying. Way out with no scan tool: sheet Security light, part lock mode."}
none = []; weak = []
for c, fs in sorted(C.items()):
    b = min(S[c]) if c in S else None
    s = FIX.get(c) or (b[2] if b else None) or next((x for p, x in FALL if c.startswith(p)), None)
    if not s: none.append(c); continue
    if not b or b[0]: weak.append(f"{c}={s}")
    for f in fs:
        t = f.read_text(encoding="utf-8").rstrip("\n")
        if "Next search:" in t: continue
        f.write_text(t + ("\n" + STOP[c] if c in STOP else "") + f'\nNext search: fault finding sheet "{s}". It has the plain steps, what is safe to drive with and what to test first.\n', encoding="utf-8", newline="\n")
print("code cards linked", len(C) - len(none), "none", none, "| not in a title:", " ".join(weak))
