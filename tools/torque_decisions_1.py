"""Decisions made by looking at the drawings/text for the values the two reviews left open (batches 1-3, 11, 12)."""
import json, sys
from pathlib import Path
p = Path(sys.argv[1]) / "torque" / "decisions.json"
d = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
NN = "The drawing shows where this fastener goes but does not name the part it clamps."
d.update({
 "GI:60": {"skip_values": "This is only the manual's example of how to read its diagrams. Do not use the brake values in it; see section BR.", "replace": []},
 "EM:342": {"values": {"C": {"part": "EVAP tube assembly (19) mounting bolt (to intake manifold collector)", "notes": "The part it holds is read from where the bolt line crosses the tube; no bracket hole is drawn."}}},
 "EM:401": {"values": {
    "B": {"part": "Rear plate cover (17) bolt", "torque": "5.1 N·m (0.52 kg-m, 42 in-lb)", "notes": "Printed this way in the manual, but 5.1 N·m and 0.52 kg-m both convert to about 45 in-lb, so the 42 looks like a misprint. Use the N·m value."},
    "D": {"part": "Horizontal bolt through the rear flange of the oil pan (upper) (12) - not one of the vertical oil-pan-to-block bolts", "notes": "The page does not say what this bolt joins the pan to."}}},
 "EM:377": {"replace": ["Gasket (6)", "Ring gasket (7)", "Gasket (9)", "Gasket (11)", "Ring gasket (13)", "Gasket (16)", "Exhaust manifold mounting nuts, both banks", "Exhaust manifold to three way catalyst bolts and nuts, both banks"],
    "notes": "The left-bank stud that matches the 25.5 N·m right-bank stud is drawn without a torque value."},
 "EM:1241": {"add": [{"part": "Spark plug (2)", "torque": "19.6 (2.0, 14)"}]},
 "EM:579": {"values": {"K": {"part": "Rear timing chain case (15) mounting bolt (lower area)", "notes": "EM-63 gives 12.7 N·m for all rear timing chain case bolts."}},
    "add": [{"part": "Timing chain tensioner (secondary) (right bank) (3) mounting bolt", "torque": "8.5 (0.87, 75)"},
            {"part": "Drive belt auto-tensioner (31) mounting bolt", "torque": "56.0 (5.7, 41)"}],
    "notes": "Crankshaft pulley bolt (25) has no value here (note A): it is tightened in steps, see the installation text. Case bolts and camshaft sprocket bolts also have a tightening order in the text."},
 "EM:1175": {"skip_values": "The 9.8 N·m (1.0 kg-m, 87 in-lb) in this figure is a test load used while measuring flywheel movement. It is not a tightening torque."},
 "CO:70": {"values": {"B": {"part": "Bolt at the upper part of the radiator (8), next to cover (7) - by the removal text probably an A/C condenser mounting bolt", "notes": "The drawing does not name this bolt."}}},
 "CO:138": {"values": {"A": {"part": "Timing chain tensioner (primary) (1) mounting bolts (upper and lower)", "notes": "Only one of the two bolts is drawn. EM-53 gives the same value."}}},
 "FL:68": {"values": {"C": {"part": "Nut holding the slotted bracket at the lower (tank) end of the fuel filler tube (13)", "notes": "The manual does not name this bracket."}}},
 "MT:141": {"values": {
    "D": {"part": "Long through-bolt joining the rear engine mounting insulator (5) to the rear engine mounting member (4)"},
    "F": {"part": "Harness bracket (1) mounting bolts - the three small brackets on the underside of the bell housing"},
    "A": {"part": "Harness bracket (1) mounting bolts - the tall bracket at the upper left of the bell housing"}},
    "notes": "The transmission-to-engine bolts carry only a triangle symbol here; their torques and positions are in the installation text (MT-20)."},
 "MT:190": {"values": {"G": {"part": "Baffle plate (10) nut - on the stud at the front end of the baffle plate, reached from inside the bell housing"}},
    "notes": "The baffle plate has three fasteners with three different torques."},
 "SE:394": {"values": {
    "C": {"part": "Bolt at the end tab of the rear gusset (15)"},
    "D": {"part": "Seat belt buckle (25) anchor bolt, and the bolt into the upper arm of the sliding and reclining device inner (24)"},
    "E": {"part": "SEAT TO FLOOR bolt at the front leg of the sliding and reclining device inner (24)", "notes": NN},
    "F": {"part": "Bolt fitted from below into the bracket on the sliding and reclining device inner (24)", "notes": NN},
    "G": {"part": "Bolt fitted from below at the mechanism end of the seat thigh support adjuster (22)", "notes": NN}},
    "replace": ["Side air bag module bracket (9) stud nut", "Inner cloth stay (10) nut", "Side air bag module (8) nut"]},
 "SE:401": {"values": {
    "C": {"part": "Seat belt buckle (24) anchor bolt, and the bolt through the seat belt buckle bracket (25)"},
    "D": {"part": "Nut at the rear inner corner of the seat thigh support adjuster assembly (15)", "notes": NN},
    "F": {"part": "Bolt fitted from below into the hooked bracket at the rear inner part of the seat thigh support adjuster assembly (15)", "notes": NN},
    "G": {"part": "Nut at the front inner side of the seat thigh support adjuster assembly (15)", "notes": NN},
    "H": {"part": "SEAT TO FLOOR bolt at the front leg of the sliding inner assembly (22)", "notes": NN}},
    "replace": ["Side air bag module bracket (9) stud nut", "Inner cloth stay (10) nut", "Side air bag module (8) nut"]},
 "SE:408": {"values": {
    "B": {"part": "Bolts through the upper side members of the seatback frame (10), one drawn each side", "notes": "Probably the 'seatback upper mounting bolts' of the text; the drawing does not say."},
    "E": {"part": "Nut at the rear inner corner of the seat thigh support adjuster assembly (26)", "notes": NN},
    "F": {"part": "Bolt fitted from below into the hooked bracket at the rear inner part of the seat thigh support adjuster assembly (26)", "notes": NN},
    "G": {"part": "Nut at the front inner side of the seat thigh support adjuster assembly (26)", "notes": NN},
    "H": {"part": "SEAT TO FLOOR bolt at the front leg of the sliding inner assembly (24)", "notes": NN}},
    "replace": ["Side air bag module (3) nuts", "Inner cloth stay (2) nut"]},
 "SE:417": {"replace": ["Nut securing the stay (inner cloth)"]},
 "MA:263": {"values": {"A": {"part": "Seat belt upper (shoulder) anchor bolt", "notes": "The figure has no part list; the name describes what is drawn."}}},
 "EC:1822": {"replace": ["O-ring of EVAP control system pressure sensor", "O-ring of EVAP canister vent control valve"]},
 "ATC:1190": {"replace": ["O-rings (21): both pairs, evaporator to expansion valve and pipes to expansion valve"]},
 "ATC:1261": {"add": [
    {"part": "Low-pressure and high-pressure flexible hose connections at the A/C compressor (boxed letter A)", "torque": "13.7 (1.4, 10)"},
    {"part": "Refrigerant pressure sensor (boxed letter B)", "torque": "10.8 (1.1, 8.0)"},
    {"part": "Connection at the bottom of the liquid tank / condenser (boxed letter C)", "torque": "5.7 (0.58, 50)"},
    {"part": "Bolt holding the pipe joint to the expansion valve (boxed letter D)", "torque": "4.4 (0.45, 39)"}]},
 "SC:144": {"add": [
    {"part": "\"B\" terminal mounting nut (1)", "torque": "10.1 (1.0, 7)"},
    {"part": "Alternator mounting bolt (4), the short one: through the upper hole of the alternator stay (6) into the lower ear of the alternator (7)", "torque": "28.0 (2.9, 21)"},
    {"part": "Alternator stay mounting bolt (5), lower hole of the stay (6)", "torque": "28.0 (2.9, 21)"}]},
})
p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(d), "figures decided")
