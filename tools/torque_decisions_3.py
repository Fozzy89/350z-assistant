"""Decisions for the last open values. Both reviewers agree in substance on all of these."""
import json, sys
from pathlib import Path
p = Path(sys.argv[1]) / "torque" / "decisions.json"
d = json.loads(p.read_text(encoding="utf-8"))
NM = "The mating part is not drawn in this figure; it is named from the page text and the matching nut on FSU-8."
UNK = "The manual does not name this fastener; it is described from the drawing."
new = {
 "FAX:22": {"values": {
   "C": {"part": "Steering outer socket (tie-rod end) nut at the arm of steering knuckle (1)", "notes": NM},
   "D": {"part": "Transverse link ball joint nut at steering knuckle (1)", "notes": NM},
   "E": {"part": "Compression rod ball joint nut under steering knuckle (1)", "notes": NM}}},
 "FSU:126": {"values": {"B": {"part": "Tower bar: nuts on both sides of the center bolt (1)",
   "notes": "Set the center bolt by angle first, then tighten both nuts. The manual gives the angle as 660 degrees (or 1.7 turns), but 660 degrees is 1.83 turns, so the two do not match."}}},
 "RSU:32": {"values": {"U": {"part": "Nuts on the two studs of the small plate at the front end of member stay (27)", "notes": UNK}},
   "replace": ["Shock absorber top center nut (on top of bushing (1))"]},
 "BR:208": {"values": {"D": {"part": "Connector in each of the two actuator-to-rear brake lines", "notes": UNK}}},
 "BRC:1135": {"values": {"B": {"part": "Rear wheel sensor mounting bolts"}}},
 "BRC:1099": {"values": {
   "A": {"part": "Ground cable terminal bolt beside the VDC/TCS/ABS actuator", "notes": "Not labelled in the figure; named from the page text about the ground cable."},
   "B": {"part": "Nuts holding the VDC/TCS/ABS actuator to its bracket", "notes": "The drawing does not show clearly which studs these go on."}}},
 "PS:9": {"skip_values": "The 2.9 N·m (30 kg-cm, 26 in-lb) printed here is the range of the special torque wrench (preload gauge), not a torque for any fastener."},
 "PS:78": {"values": {
   "C": {"part": "Steering column assembly (7) bolts at the steering-wheel-end bracket"},
   "H": {"part": "Bolt in the side of the steering wheel (13) hub, behind left lid (15)", "notes": "The matching bolt behind right lid (11) has no printed value."}},
   "replace": ["Lock nut of the yoke clamp bolt at the lower end of steering column assembly (7)"]},
 "PS:206": {"values": {
   "A": {"part": "Power steering pump mounting bolt, short upper one", "notes": UNK},
   "C": {"part": "Power steering pump to bracket long bolt, the one that is not the common bolt", "notes": UNK}},
   "add": [{"part": "Eye bolt (high pressure piping to power steering pump)", "torque": "50-69 (5.1-7.0, 37-50)"}],
   "replace": ["Copper washers (two, above and below the high pressure piping eye joint)"]},
 "PS:228": {"values": {
   "A": {"part": "Reservoir tank bracket (2) bolt, upper left one", "notes": UNK},
   "B": {"part": "Two bracket bolts of the hose and tube piping: one beside the clips (13), one above the pump", "notes": UNK},
   "D": {"part": "Reservoir tank bracket (2) rear bolts, and the two tube bracket bolts behind the pump", "notes": UNK},
   "H": {"part": "Power steering oil pump (9) mounting bolt, short upper one", "notes": UNK},
   "K": {"part": "Power steering oil pump (9) to oil pump bracket (12) long bolt, the one that is not the common bolt (11)", "notes": UNK}},
   "replace": ["O-ring on the piping connection at the steering gear (Detail A)"]},
 "BL:665": {"values": {
   "F": {"part": "Horn (High) (6) bolt, horn (Low) (9) bolt, and the bolt at the upper RH tab of the radiator/condenser", "notes": "The two horn bolts are certain; the manual does not name the third one."},
   "L": {"part": "Bumper fascia stay core support (LH) (8) bolt, and the bolt at the upper LH tab of the radiator/condenser", "notes": "The bolt at (8) is certain; the manual does not name the other one."}}},
 "EI:168": {"values": {"C": {"part": "Bumper stay (1) bolt shown in detail A", "notes": UNK}}},
 "IP:36": {"values": {"B": {"part": "Bolt fitted from below at instrument passenger panel upper (29)", "notes": UNK + " It is marked always replace."}}},
 "RFD:178": {"add": [{"part": "Drive pinion lock nut (1)", "torque": "147 - 323 (15 - 32, 109 - 238)", "notes": "Wide range because the nut is tightened until the pinion bearing preload is right; follow the assembly text."}]},
 "RFD:303": {"add": [{"part": "Drive gear bolts at differential case A (23)", "torque": "78.5 (8.0, 58)", "notes": "Then turn a further 31 - 36 degrees (note C)."}]},
 "RFD:158": {"replace": ["Propeller shaft to companion flange bolts and nuts", "Drive shaft to side flange bolts, washers and nuts"]},
 "RAX:61": {"replace": ["Side flange (1) to drive shaft bolts, washers and nuts"]},
 "FSU:41": {"replace": ["Shock absorber top center nut (at mounting insulator (1))", "Shock absorber (5) lower end nut at transverse link (13)"]},
 "SRS:287": {"replace": ["Hexagon bolt at the front passenger air bag module"]},
}
for k, v in new.items():
    old = d.setdefault(k, {})
    for f, x in v.items():
        if f == "values": old.setdefault("values", {}).update(x)
        else: old[f] = x
p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
