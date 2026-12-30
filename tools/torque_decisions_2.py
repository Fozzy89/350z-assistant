"""Decisions for the values left open in batch 4."""
import json, sys
from pathlib import Path
p = Path(sys.argv[1]) / "torque" / "decisions.json"
d = json.loads(p.read_text(encoding="utf-8"))
d.update({
 "MT:197": {"values": {"G": {"part": "Rear extension (10) mounting bolts", "notes": "Tighten in the order given in the assembly text."}},
    "notes": "Three different brackets share callout 3 and they do not all have the same torque."},
 "MT:209": {"add": [{"part": "Check ball plug (1) - on the side of the adapter plate, by the interlock balls and plunger (26)", "torque": "15 (1.5, 11)"}]},
 "MT:215": {"add": [{"part": "Check shift pin (2)", "torque": "24 (2.4, 18)"}]},
 "AT:3354": {"add": [{"part": "Self-sealing bolt (7) for the rear extension (2)", "torque": "61 (6.2, 45)", "notes": "Different from the plain rear extension bolts (52 N·m); do not mix them up."}]},
 "AT:3463": {"values": {"B": {"part": "A/T fluid charging pipe (10) bolts (lower and upper)", "notes": "The lower bolt clearly holds the pipe; the upper one may hold a connector bracket beside it. Both have the same torque."}},
    "replace_extra": True,
    "notes": "The transmission-to-engine bolt marked A has no value here; see the installation text (AT-244)."},
 "AT:3524": {"values": {
    "E": {"part": "Bolt with O-ring (19) at the detent spring (21)"},
    "H": {"part": "Two bolts with O-rings (19) in the underside of the transmission case (43)", "notes": "Not oil pan bolts; the manual does not name them."}}},
 "PR:21": {"replace": ["Propeller shaft fixing bolts and nuts (rear flange)"]},
})
f = json.loads((p.parent / "reconcile.json").read_text(encoding="utf-8"))
at = next(x for x in f["figures"] if x["key"] == "AT:3463")
print("AT:3463 replace:", at["always_replace"])
d["AT:3463"].pop("replace_extra")
d["AT:3463"]["replace"] = ["Copper washers (4)", "A/T fluid charging pipe (10) bolts"]
p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
