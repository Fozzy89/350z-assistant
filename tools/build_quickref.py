"""Everyday-name quick sheets. Every number in every line is checked against the manual page(s) that line cites.
Usage: python -I build_quickref.py <knowledge/manual> <knowledge/quick-reference>"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kblib
man, out = Path(sys.argv[1]), Path(sys.argv[2])
sys.stdout.reconfigure(encoding="utf-8")
ASK = {   # how people ask for it
"Oil change": "how much oil, what weight or viscosity oil should I use, oil capacity, oil change spec, drain plug torque, oil filter torque",
"Coolant": "how much coolant does the cooling system hold, antifreeze type, thermostat opening temperature, radiator drain plug torque, bleeding air",
"Spark plugs": "spark plug torque and gap, plug type, coil pack bolt, valve cover bolt torque, rocker cover torque",
"Plenum": "plenum bolts torque, upper intake, intake manifold torque, throttle body bolts, MAF sensor",
"Fuel injectors": "fuel rail bolts, injector resistance, fuel pressure",
"Drive belt": "serpentine belt, belt tensioner bolt, alternator bolts, starter bolts, battery terminal torque",
"Crankshaft pulley": "crank pulley bolt torque, harmonic balancer bolt, timing cover bolts",
"Timing chain": "cam gear bolts, cam sprocket bolts, camshaft cap bolts, chain tensioner",
"Cylinder head": "head bolt torque, head bolts sequence, head gasket",
"Main bearing": "main cap bolts, crankshaft main bolts, rod bolts, rod bearing bolts, flywheel bolts, flex plate bolts",
"Oil pan": "oil pan bolts, motor mounts, engine mount bolts, transmission mount",
"Exhaust": "header bolts, exhaust manifold nuts, cat bolts, O2 sensor torque, Y-pipe",
"Manual transmission": "gearbox oil, gear oil for the 6 speed manual, how much transmission fluid, pressure plate bolts, clutch slave cylinder",
"Automatic transmission": "ATF type and capacity, auto trans fluid, torque converter bolts",
"Differential": "diff fluid type and capacity, rear end gear oil, diff drain plug, axle nut, prop shaft bolts",
"Wheels": "lug nut torque, wheel nut torque, tire pressure for 18 inch and 19 inch wheels, tyre psi",
"Front brakes": "front caliper bolts, caliper bracket bolts, minimum rotor thickness, pad thickness",
"Rear brakes": "rear caliper bolts, minimum rotor thickness, pad thickness",
"Brembo": "Brembo caliper bolts, minimum rotor thickness with Brembos",
"Brake fluid": "what brake fluid, clutch fluid, brake line nut torque, handbrake clicks",
"Front suspension": "strut bolts, lower control arm ball joint, sway bar link, tie rod end nut, front wheel bearing bolts",
"Rear suspension": "rear shock bolt, control arm bolts, rear wheel bearing bolts",
"Wheel alignment": "alignment specs, camber, caster, toe",
"Power steering": "power steering fluid type and amount",
"Compression": "what should compression be on each cylinder, low compression, psi",
"Oil pressure": "oil pressure at idle when hot, low oil pressure",
"Idle speed": "what should the idle speed be, rpm at idle, ignition timing degrees",
"Valve clearance": "valve lash, valve adjustment, lifter clearance",
"Firing order": "firing order, cylinder order, engine size",
"Service intervals": "spark plug change interval, how often to change oil, when to change coolant, maintenance schedule, what is due at 30,000 miles, 60,000 mile service, 100k service",
"Electrical test values": "how many ohms should it read, multimeter resistance test, good injector ohms, coolant temp sensor ohms, knock sensor ohms, normal charging voltage, alternator volts",
"Keys, remotes": "key remote battery, coin battery size, new key won't start car, security light, unregistered key locked out, program key fob",
"Air conditioning": "how much freon, AC charge, R134a amount, compressor oil",
"Brake bedding": "bed in new pads and rotors, break in brakes",
"Tire pressure sensors": "TPMS sensor nut torque, tire pressure light flashes for a minute then stays on",
"Fuel": "gas tank size, what octane, premium or regular",
"Idle relearn": "idle air volume learning with the gas pedal, idle hangs or hunts after cleaning the throttle bodies, high idle after throttle body work, relearn without a scan tool",
"Steering angle sensor": "reset steering angle sensor after an alignment, VDC or slip light on after alignment, zero the steering sensor",
"Immobilizer lock mode": "P1610, tried an unprogrammed key and now it won't start, security light on, locked out",
"Gearbox trouble": "pops out of gear, jumps out of gear, hard to shift, won't go into gear, noisy gearbox",
"Front pads and rotors": "do front pads and rotors, front brake job, rotor won't come off, bracket in the way",
"Clutch bolts": "pressure plate bolt torque, clutch cover torque sequence, slave cylinder torque, throwout bearing, flywheel bolts, bellhousing bolts",
"Hood height": "hood sits too high or too low, hood not level with the fenders",
}
JOBS = [
("Oil change: engine oil, drain plug, oil filter", """
Engine oil amount with a new filter: 4.9 L (5-1/8 US qt). Without a filter change: 4.6 L (4-7/8 US qt). Dry engine after a rebuild: 5.5 L (5-3/4 US qt) [MA-11]
Engine oil type: SAE 5W-30 with the API Certification Mark [MA-11]
Oil pan drain plug: 34.3 N·m (3.5 kg-m, 25 ft-lb) [LU-8]
Oil filter: 17.7 N·m (1.8 kg-m, 13 ft-lb), or by hand until it touches and then 2/3 turn [MA-18]
Oil pressure switch / sensor: 14.7 N·m (1.5 kg-m, 11 ft-lb), with RTV sealant [LU-7]"""),
("Coolant, radiator, thermostat, water pump", """
Coolant amount including the reservoir at MAX: 9.0 L (9-1/2 US qt); reservoir alone 0.8 L (7/8 US qt) [CO-30]
Coolant type: Genuine NISSAN Long Life Antifreeze/Coolant or equivalent [MA-11]
Radiator drain plug: 1.2 N·m (0.12 kg-m, 11 in-lb). Air relief (bleed) plug: 1.2 N·m (0.12 kg-m, 11 in-lb). These are inch-pounds, very light [CO-11]
Thermostat with water inlet, bolts: 9.0 N·m (0.92 kg-m, 80 in-lb) [CO-26]
Water pump bolts: 9.6 N·m (0.98 kg-m, 85 in-lb) [CO-23]
Thermostat starts to open at 82°C (180°F) [CO-30]
Radiator cap opens at 108 - 127 kPa (16 - 18 psi) when new, limit 88 kPa (13 psi). Cooling system leak test pressure: 157 kPa (23 psi) [CO-30]"""),
("Spark plugs, ignition coils, rocker (valve) covers", """
Spark plug: 19.6 N·m (2.0 kg-m, 14 ft-lb) [MA-19]
Spark plug type: DENSO FXE22HR-11, gap 1.1 mm (0.043 in), do not adjust the gap [MA-18] [MA-19]
Ignition coil bolt: 7.0 N·m (0.71 kg-m, 62 in-lb) [EM-40]
Rocker cover (valve cover) bolts, in the numbered order: 1st step 2.0 N·m (0.2 kg-m, 18 in-lb), 2nd step 8.3 N·m (0.85 kg-m, 73 in-lb) [EM-42]
PCV valve: 2.5 N·m (0.26 kg-m, 22 in-lb) [EM-40]"""),
("Plenum (intake manifold collector), throttle bodies, air flow sensor", """
Plenum (intake manifold collector) bolts and nuts: 19.6 N·m (2.0 kg-m, 14 ft-lb), in the order shown in EM-19 [EM-17]
Intake manifold (below the plenum) bolts and nuts, in the numbered order: 1st step 7.4 N·m (0.75 kg-m, 5 ft-lb), 2nd step and after 29.0 N·m (3.0 kg-m, 21 ft-lb) [EM-21]
Electric throttle body (throttle control actuator) bolts: 8.43 N·m (0.86 kg-m, 75 in-lb) [EM-17]
Mass air flow (MAF) sensor bolt: 1.5 N·m (0.15 kg-m, 13 in-lb) [EM-15]"""),
("Fuel injectors, fuel tube (rail)", """
Fuel tube (fuel rail) bolts, in the numbered order: 1st step 10.1 N·m (1.0 kg-m, 7 ft-lb), 2nd step 23.6 N·m (2.4 kg-m, 17 ft-lb) [EM-38]
Fuel pressure at idle: approximately 350 kPa (51 psi) [EC-718]
Fuel injector resistance: 11.1 - 14.3 ohms (Ω) at 10 - 60°C [EC-719]"""),
("Drive belt (serpentine belt), tensioner, alternator, starter, battery", """
Drive belt auto-tensioner bolt: 56.0 N·m (5.7 kg-m, 41 ft-lb). Idler pulley bolts: 28.0 N·m (2.9 kg-m, 21 ft-lb) [EM-13]
Belt tension is set by the automatic tensioner, there is no adjustment [MA-30]
Alternator bolts: long bolt 64.7 N·m (6.6 kg-m, 48 ft-lb), short bolt and stay bolt 28.0 N·m (2.9 kg-m, 21 ft-lb), "B" terminal nut 10.1 N·m (1.0 kg-m, 7 ft-lb) [SC-26]
Alternator pulley nut: 118 N·m (12.0 kg-m, 87 ft-lb) [SC-27]
Starter motor bolts: 48.0 N·m (4.9 kg-m, 35 ft-lb), "B" terminal nut 8.6 N·m (0.88 kg-m, 76 in-lb) [SC-17]
Battery cable nut: 5.4 N·m (0.55 kg-m, 48 in-lb). Battery hold-down frame nut: 3.9 N·m (0.40 kg-m, 35 in-lb) [SC-7]
Battery: 80D23L, 62 Ah, cold cranking 589 A. Alternator charging voltage: 14.1 - 14.7 V, 150 A [SC-29]"""),
("Crankshaft pulley (harmonic balancer) bolt, front timing chain case (timing cover)", """
Crankshaft pulley bolt, two stages: 44.1 N·m (4.5 kg-m, 33 ft-lb), then turn a further 90 degrees [EM-51]. Ring gear stopper OUT before the crankshaft is turned [EM-45]
Front timing chain case bolts: larger bolts No. 1 to 7 55.0 N·m (5.6 kg-m, 41 ft-lb), M6 bolts 12.7 N·m (1.3 kg-m, 9 ft-lb), in the numbered order [EM-50]
Valve timing control cover bolts: 11.3 N·m (1.2 kg-m, 8 ft-lb), then tighten bolt No. 1 again [EM-51]"""),
("Timing chain, camshaft sprockets, camshaft brackets (cam caps)", """
Camshaft sprocket bolts, intake and exhaust: 103 N·m (11 kg-m, 76 ft-lb) [EM-53]
Primary timing chain tensioner bolts: 8.1 N·m (0.83 kg-m, 72 in-lb). Slack guide bolt: 15.7 N·m (1.6 kg-m, 12 ft-lb) [EM-53]
Secondary timing chain tensioner bolts: 8.5 N·m (0.87 kg-m, 75 in-lb) [EM-53]
Camshaft bracket bolts in steps, order on the page: 1.96 N·m (0.2 kg-m, 17 in-lb), then 5.88 N·m (0.6 kg-m, 52 in-lb), then 10.4 N·m (1.1 kg-m, 92 in-lb) [EM-79]"""),
("Cylinder head bolts (head gasket job), full sequence", """
Cylinder head bolt torque is a six-step sequence, in the numbered order, with new engine oil on threads and seats:
Step 1: tighten all bolts to 105 N·m (11 kg-m, 77 ft-lb) [EM-92]
Step 2: completely loosen all bolts to 0 N·m, in reverse order [EM-92]
Step 3: tighten all bolts to 39.2 N·m (4.0 kg-m, 29 ft-lb) [EM-92]
Step 4: turn all bolts 95 degrees clockwise [EM-93]
Step 5: turn all bolts 95 degrees clockwise again [EM-93]
If head bolts are reused, measure their diameter first: the check is on EM-91 [EM-92]"""),
("Main bearing (lower cylinder block) bolts and connecting rod bolts", """
Lower cylinder block bolts, new engine oil on threads and seats of all 26 [EM-113]:
FIRST bolts No. 17 to 26: 25.0 N·m (2.6 kg-m, 18 ft-lb), then repeat that step [EM-113]
THEN bolts No. 1 to 16 (main bearing bolts): 35.3 N·m (3.6 kg-m, 26 ft-lb) [EM-113], then turn 90 degrees clockwise [EM-114]
Connecting rod bolts, threads and seats OILED first: 28.4 N·m (2.9 kg-m, 21 ft-lb), loosen completely, 24.5 N·m (2.5 kg-m, 18 ft-lb), then turn 90 degrees clockwise [EM-116]
Flywheel (6MT) or drive plate (5AT) bolts: 88.0 N·m (9.0 kg-m, 65 ft-lb) [EM-107]"""),
("Oil pan, engine mounts", """
Lower oil pan bolts: 6.9 N·m (0.70 kg-m, 61 in-lb). Upper oil pan bolts: 17.2 N·m (1.8 kg-m, 13 ft-lb) [EM-26]
Engine mount lower nuts: 92.5 N·m (9.4 kg-m, 68 ft-lb). Upper nuts, bracket bolts and rear mount bolts: 49.0 N·m (5.0 kg-m, 36 ft-lb) [EM-101]"""),
("Exhaust manifold, catalytic converters, oxygen sensors, exhaust pipes", """
Exhaust manifold nuts: 30.5 N·m (3.1 kg-m, 22 ft-lb). Manifold to catalytic converter: 45.0 N·m (4.6 kg-m, 33 ft-lb) [EM-22]
Air fuel ratio sensor and heated oxygen sensor (O2 sensor): 50.0 N·m (5.1 kg-m, 37 ft-lb) [EM-22]
Front tube (Y-pipe) to catalyst nuts: 52.5 N·m (5.4 kg-m, 39 ft-lb). Front tube to center muffler: 57.9 N·m (5.9 kg-m, 43 ft-lb). Center muffler to main muffler: 34.8 N·m (3.5 kg-m, 26 ft-lb) [EX-3]"""),
("Manual transmission (6MT): oil, plugs, clutch", """
Manual transmission oil: 2.93 L (6-1/4 US pt), Genuine NISSAN MTF HQ Multi 75W-85 or API GL-4 75W-85 or 75W-90 [MA-11]
Manual transmission filler plug and drain plug: 34.5 N·m (3.5 kg-m, 25 ft-lb) [MA-20]
Manual transmission to engine bolts: 75 N·m (7.7 kg-m, 55 ft-lb) and 46.6 N·m (4.8 kg-m, 34 ft-lb), positions on the page [MT-21]
Clutch cover (pressure plate) bolts: first 15 N·m (1.5 kg-m, 11 ft-lb), final 39 N·m (4.0 kg-m, 29 ft-lb) [CL-16]
Clutch slave cylinder (CSC, inside the bell housing) bolts: 9 N·m (0.92 kg-m, 80 in-lb). Its bleeder: 4.5 N·m (0.46 kg-m, 40 in-lb) [CL-11]
Clutch master cylinder nuts: 9.3 N·m (0.95 kg-m, 82 in-lb) [CL-8]
Clutch disc: 240 mm outside diameter, wear limit 0.3 mm (0.012 in) to the rivet head [CL-19]"""),
("Automatic transmission (5AT): ATF, drain plug", """
Automatic transmission fluid: 10.3 L (10-7/8 US qt), Genuine NISSAN Matic J ATF only [AT-311]
Automatic transmission drain plug: 34 N·m (3.5 kg-m, 25 ft-lb) [MA-22]. The 6-speed manual transmission drain plug: 34.5 N·m (3.5 kg-m, 25 ft-lb) [MA-20]
Fluid level gauge bolt: 5.1 N·m (0.52 kg-m, 45 in-lb) [MA-23]
Automatic transmission oil pan bolts: 7.9 N·m (0.81 kg-m, 70 in-lb) [AT-215]
Torque converter bolts: 51 N·m (5.2 kg-m, 38 ft-lb) [AT-244]"""),
("Differential (rear final drive) oil, driveshaft, axle nut", """
Differential oil: 1.4 L (3 US pt), API GL-5 SAE 80W-90 [MA-11]
Differential filler plug and drain plug: 34.5 N·m (3.5 kg-m, 25 ft-lb) [MA-23]
Propeller shaft (driveshaft) to differential bolts: 73.5 N·m (7.5 kg-m, 54 ft-lb) [PR-6]
Rear drive shaft (axle) lock nut at the hub: 240 N·m (24 kg-m, 177 ft-lb). Drive shaft to side flange nuts: 71 N·m (7.2 kg-m, 52 ft-lb) [RAX-10]
Differential mounting: rear stud nuts 110 N·m (11 kg-m, 81 ft-lb), front bolt 100 N·m (10 kg-m, 74 ft-lb) [RFD-17]
Final drive ratio: 6MT 3.538, 5AT 3.357 [RFD-59]"""),
("Wheels and tires: lug nuts (wheel nuts), tire pressure", """
Wheel nuts (lug nuts): 108 N·m (11 kg-m, 80 ft-lb) [WT-39]
Tire pressure, all the 18 and 19 inch road tires, front and rear, cold: 240 kPa (35 psi). Temporary spare T145/80 D17: 420 kPa (60 psi) [WT-39]"""),
("Front brakes, standard (not Brembo): caliper, pads, rotor", """
Front caliper slide pin bolts: 26.5 N·m (2.7 kg-m, 20 ft-lb) [BR-27]
Front torque member (caliper bracket) bolts: 153.5 N·m (16 kg-m, 113 ft-lb) [BR-27]
Front brake hose union (banjo) bolt: 18.2 N·m (1.9 kg-m, 13 ft-lb). Bleed valve: 7.8 N·m (0.8 kg-m, 69 in-lb) [BR-27]
Front pad: new 11.0 mm, replace at 2.0 mm (0.079 in). Front rotor: new 28.0 mm, minimum 26.0 mm (1.024 in). Rotor diameter 320 mm [BR-52]
Front rotor runout limit on the car: 0.035 mm (0.0014 in) [BR-52]"""),
("Rear brakes, standard (not Brembo): caliper, pads, rotor", """
Rear caliper slide pin bolts: 43 N·m (4.4 kg-m, 32 ft-lb) [BR-40]
Rear torque member (caliper bracket) bolts: 84.3 N·m (8.6 kg-m, 62 ft-lb) [BR-40]
Rear brake hose union (banjo) bolt: 18.2 N·m (1.9 kg-m, 13 ft-lb). Bleed valve: 8.4 N·m (0.86 kg-m, 74 in-lb) [BR-40]
Rear pad: new 8.5 mm, replace at 2.0 mm (0.079 in). Rear rotor: new 16.0 mm, minimum 14.0 mm (0.551 in). Rear rotor runout limit on the car 0.055 mm (0.0022 in) [BR-53]
Rear rotor diameter: 308 mm [BR-52]"""),
("Brembo brakes, front and rear: caliper, pads, rotor", """
Front Brembo caliper bolts: 153.5 N·m (16 kg-m, 113 ft-lb) [BR-28]
Rear Brembo caliper bolts: 84.3 N·m (8.6 kg-m, 62 ft-lb) [BR-41]; the installation page gives the range 71.6 - 97.0 N·m (53 - 71 ft-lb) [BR-45]
Brembo bleed valves: 13.5 N·m (1.4 kg-m, 10 ft-lb) front [BR-28] and rear [BR-41]
Front Brembo pad: new 9.3 mm, replace at 2.0 mm (0.079 in). Front Brembo rotor: new 30.0 mm, minimum 28.4 mm (1.118 in), diameter 324 mm [BR-52]
Rear Brembo pad: new 9.1 mm, replace at 2.0 mm (0.079 in). Rear Brembo rotor: new 22.0 mm, minimum 20.2 mm (0.795 in) [BR-53]; diameter 322 mm [BR-52]"""),
("Brake fluid, brake lines, master cylinder, parking brake (handbrake)", """
Brake and clutch fluid: Genuine NISSAN Super Heavy Duty Brake Fluid or equivalent DOT 3 [MA-11]
Brake tube flare nuts: 14.8 - 17.6 N·m (1.5 - 1.7 kg-m, 11 - 12 ft-lb) [BR-13]
Master cylinder nuts: 13.2 N·m (1.3 kg-m, 10 ft-lb). Brake booster nuts: 14.2 N·m (1.4 kg-m, 10 ft-lb) [BR-23]
Parking brake lever travel: 6 – 7 notches at 196 N (44 lb) pull. Parking brake lining: new 3.2 mm, wear limit 1.5 mm (0.059 in). Drum inside the rear rotor: 172 mm new, 173 mm limit [PB-7]"""),
("Front suspension and steering: shocks, control arms, ball joints, tie rods, hub", """
Front shock (strut) top nuts to the body: 38.5 N·m (3.9 kg-m, 28 ft-lb). Shock center rod nut: 59.5 N·m (6.1 kg-m, 44 ft-lb). Shock lower nut: 107 N·m (11 kg-m, 79 ft-lb) [FSU-8]
Transverse link (front lower control arm) ball joint nut: 94.5 N·m (9.6 kg-m, 70 ft-lb); inner nut 130 N·m (13 kg-m, 96 ft-lb) [FSU-8]
Compression rod ball joint nut: 84.5 N·m (8.6 kg-m, 62 ft-lb); to the suspension member 155 N·m (16 kg-m, 114 ft-lb) [FSU-8]
Upper link (upper control arm) bolts: 70 N·m (7.1 kg-m, 52 ft-lb); ball joint nut 58.9 N·m (6.0 kg-m, 43 ft-lb) [FSU-8]
Front stabilizer (sway bar) end link nuts: 87.5 N·m (8.9 kg-m, 65 ft-lb) [FSU-8]
Front wheel hub (wheel bearing) bolts: 88.3 N·m (9.0 kg-m, 65 ft-lb). Outer tie-rod end nut: 34.4 N·m (3.5 kg-m, 25 ft-lb) [FAX-4]
Tie-rod lock nut (outer socket lock nut): 88.5 N·m (9.0 kg-m, 65 ft-lb) [PS-19]
Steering wheel nut: 29.4-39.2 N·m (3.0-3.9 kg-m, 22-28 ft-lb) [PS-10]"""),
("Rear suspension: shocks, control arms, wheel bearing", """
Rear shock lower bolt: 110 N·m (11 kg-m, 81 ft-lb). Rear shock rod top nut: 30 N·m (3.1 kg-m, 22 ft-lb). Top mount nuts: 28 N·m (2.9 kg-m, 21 ft-lb) [RSU-7]
Suspension arm (rear upper arm) ball joint nut: 84.5 N·m (8.6 kg-m, 62 ft-lb); inner nuts 72.5 N·m (7.4 kg-m, 53 ft-lb) [RSU-7]
Radius rod: to the axle 87.5 N·m (8.9 kg-m, 65 ft-lb), to the member 72.5 N·m (7.4 kg-m, 53 ft-lb) [RSU-7]
Front lower link: to the axle 87.5 N·m (8.9 kg-m, 65 ft-lb), to the member 72.5 N·m (7.4 kg-m, 53 ft-lb). Rear lower link (spring link): both ends 72.5 N·m (7.4 kg-m, 53 ft-lb) [RSU-7]
Rear wheel bearing and hub bolts: 88 N·m (9.0 kg-m, 65 ft-lb) [RAX-6]"""),
("Wheel alignment", """
Front camber: minimum –1° 20′ (–1.33°), nominal –0° 35′ (–0.58°), maximum 0° 10′ (0.17°) [FSU-21]
Front caster: minimum 7° 25′ (7.42°), nominal 8° 10′ (8.17°), maximum 8° 55′ (8.92°) [FSU-21]
Front total toe-in: 0 to 2 mm (0 to 0.08 in), nominal 1 mm (0.04 in) [FSU-21]
Rear camber: minimum –2° 05′ (–2.08°), nominal –1° 35′ (–1.58°), maximum –1° 05′ (–1.08°) [RSU-18]
Rear total toe-in: 1.1 to 2.7 mm (0.043 to 0.106 in), nominal 1.9 mm (0.075 in) [RSU-18]"""),
("Power steering fluid, pump", """
Power steering fluid: about 1.0 L (1-1/8 US qt), Genuine NISSAN PSF or equivalent [MA-11]
Power steering relief pressure: 9,600 - 10,200 kPa (1,392 - 1,479 psi) [PS-36]
Power steering high pressure eye bolt at the pump: 50-69 N·m (5.1-7.0 kg-m, 37-50 ft-lb) [PS-29]"""),
("Compression test numbers", """
Compression at 300 rpm: standard 1,275 kPa (185 psi), minimum 981 kPa (142 psi), maximum difference between cylinders 98 kPa (14 psi) [EM-136]"""),
("Oil pressure", """
Oil pressure, oil at 80°C (176°F): idle more than 98 kPa (14 psi), 2,000 rpm more than 294 kPa (43 psi) [LU-13]
Check it with a mechanical gauge in place of the oil pressure switch, engine warm, no load [LU-7]"""),
("Idle speed and ignition timing", """
Idle speed: 650 ± 50 rpm, 6MT in neutral, 5AT in P or N. Ignition timing: 15° ± 5° BTDC [EC-718]
After throttle body, accelerator pedal or ECM work, or a wrong idle, do Idle Air Volume Learning [EC-77] [EC-78]"""),
("Valve clearance (valve lash)", """
Valve clearance, cold: intake 0.26 - 0.34 mm (0.010 - 0.013 in), exhaust 0.29 - 0.37 mm (0.011 - 0.015 in) [EM-137]"""),
("Firing order and engine basics", """
Firing order: 1-2-3-4-5-6. It is a V-6: 6 cylinders, 6 spark plugs, 6 ignition coils. Displacement 3,498 cc, compression ratio 10.6 [EM-136]
Bore and stroke: 95.5 x 81.4 mm. V-6, DOHC, 4 main bearings [EM-136]"""),
("Service intervals: maintenance schedule in short", """
Schedule 1 is for hard use (short trips, stop-and-go in hot weather, dust, towing); Schedule 2 is for normal driving [MA-7]
Engine oil and filter: every 7,500 miles or 6 months in normal driving [MA-10]; every 3,750 miles or 3 months in hard use [MA-8]
Spark plugs: every 105,000 miles [MA-8]
Engine air filter: every 30,000 miles [MA-10]
Coolant: at 60,000 miles or 48 months, then every 30,000 miles or 24 months [MA-10]
Drive belts: inspect at 60,000 miles, then every 15,000 miles or 12 months [MA-10]
Transmission and differential oil: inspect every 15,000 miles or 12 months; change every 30,000 miles only with towing or rough roads [MA-9]
Brake pads and rotors: inspect every 15,000 miles in normal driving [MA-10], every 7,500 miles in hard use [MA-9]
Fuel filter: maintenance-free, no interval. Valve clearance: only if valve noise increases [MA-10]
Tires cannot be rotated on this car [MA-9]"""),
("Electrical test values: sensors, injectors, coils, alternator", """
Fuel injector resistance: 11.1 - 14.3Ω at 10 - 60°C (50 - 140°F) [EC-719]
Fuel pump resistance: 0.2 - 5.0Ω at 25°C (77°F) [EC-719]
Coolant temperature sensor: 2.37 - 2.63 kΩ at 20°C (68°F), 0.68 - 1.00 kΩ at 50°C (122°F), 0.236 - 0.260 kΩ at 90°C (194°F) [EC-718]
Intake air temperature sensor: 1.800 - 2.200 kΩ at 25°C (77°F) [EC-718]
Knock sensor, terminal to ground: 532 - 588 kΩ at 20°C (68°F); needs an ohmmeter that reads more than 10 MΩ [EC-385]
Air fuel ratio sensor 1 (upstream) heater: 1.8 - 2.44Ω. Oxygen sensor 2 (downstream) heater: 3.4 - 4.4Ω, both at 25°C (77°F) [EC-718]
Throttle control motor: approximately 1 - 15Ω at 25°C (77°F) [EC-719]
Mass air flow sensor: output 0.8 - 1.1V at warm idle [EC-718]
Alternator regulated output voltage: 14.1 - 14.7 V [SC-29]
Battery: type 80D23L, cold cranking 589 A [SC-29]"""),
("Keys, remotes and the immobilizer (NATS)", """
Remote (key fob) battery: CR2025 or equivalent [Owner's manual page 8-24]
Lock mode after several starts with an unregistered key: with a registered key, ignition ON for 5 seconds without starting, OFF for 5 seconds; do this three times in total, then start [BL-165]
A maximum of five key fob ID codes can be stored [BL-91]"""),
("Air conditioning", """
Refrigerant: HFC-134a (R-134a), 0.55 kg (1.21 lb) [ATC-142]
Compressor oil: Nissan A/C System Oil Type S (DH-PS), 150 mL (5.07 US fl oz) total in the system [ATC-142]"""),
("Brake bedding (burnishing) after new pads or rotors", """
Do this after new pads or new or refinished rotors: on a straight, flat road brake to a stop within 3 to 5 seconds, then drive without braking for a few minutes to cool, and repeat until pad and rotor fit together [BR-38]
CAUTION: until pad and rotor fit together the brakes work poorly. Drive slowly, keep a long distance, only on an empty, safe road [BR-38]
"""),
("Tire pressure sensors (TPMS)", """
Sensor (transmitter) nut on the valve stem: 8.0 N·m (0.82 kg-m, 71 in-lb), turned slowly, below 10 rpm [WT-37]
The low tire pressure lamp flashing for 1 minute after ignition ON and then staying on means a fault in the system, not a low tire [WT-11]
New sensors have to be registered [WT-21]"""),
("Fuel", """
Fuel tank: approx. 76 L (20 US gal) [FL-12]
Fuel: unleaded premium, at least 91 AKI octane. Regular of at least 87 AKI only as a stopgap, partly filled, without full throttle. No E-85 [GI-5]
Fuel tank mounting band bolts: 37.0 - 49.0 N·m (3.8 - 5.0 kg-m, 28 - 36 ft-lb) [FL-12]"""),
("Idle relearn without a scan tool (Idle Air Volume Learning, all steps)", """
Conditions, all needed the whole time: battery more than 12.9 V at idle, coolant 70 - 100°C (158 - 212°F), A/C, headlamps and rear defogger off, steering straight, car stopped, gearbox warm (drive 10 minutes) [EC-78]
Part A, accelerator pedal: pedal released; ignition ON at least 2 seconds, OFF at least 10 seconds, ON at least 2 seconds, OFF at least 10 seconds [EC-77]
Part B, throttle: pedal released; ignition ON, then OFF at least 10 seconds; listen for the throttle moving [EC-77]
Part C, idle: warm the engine up, ignition OFF at least 10 seconds, pedal released, ignition ON, wait 3 seconds [EC-78]
Then press the pedal fully down and release it fully, five times within 5 seconds [EC-78]
Then wait 7 seconds, press the pedal fully and HOLD it about 20 seconds, until the check engine light (MIL) stops blinking and stays on. Release it within 3 seconds after that [EC-79]
Start the engine, let it idle 20 seconds, rev it two or three times, then check idle 650 ± 50 rpm and timing 15° ± 5° BTDC [EC-79]
If it fails: check the throttle valve is fully closed, the PCV valve, and air leaks after the throttle valve [EC-79]"""),
("Steering angle sensor reset (neutral position), all steps", """
Needed after a wheel alignment and after removing or installing steering or suspension parts or the steering angle sensor, or replacing the VDC/TCS/ABS control unit. Not needed after a tire rotation or 4 new tires [BRC-79]
Step 1: stop with the front wheels straight ahead. Step 2: ignition ON; in CONSULT-III touch ABS, WORK SUPPORT, ANGLE SENSOR ADJUSTMENT. Step 3: touch START and do not touch the steering wheel [BRC-79]
Step 4: after about 10 seconds touch END (it ends by itself after about 60 seconds). Step 5: ignition OFF, then ON again; this must be done [BRC-79]
Step 6: drive with the wheels straight ahead, then stop. Step 7: in DATA MONITOR, ECU INPUT SIGNALS, the STEERING ANGLE SIGNAL must be within 0±2.5°; if not, repeat steps 1 to 7 [BRC-79]
Step 8: erase the memory of the VDC/TCS/ABS control unit and ECM. Step 9: ignition OFF [BRC-79]
The manual only gives the way with the CONSULT-III scan tool [BRC-79]"""),
("Immobilizer lock mode (P1610): how to get out of it", """
Lock mode starts after five or more start attempts in a row with an unregistered key, or with a BCM or ECM fault: security light on, engine will not start [BL-157]
No scan tool needed to try this. Use a registered key: ignition ON without starting, wait 5 seconds; OFF, wait 5 seconds; do that three times in total; then start the engine [BL-165]
If it still does not start, the system has to be initialized with CONSULT-III [BL-165]"""),
("Gearbox trouble, 6MT: pops out of gear, hard to shift, noise", """
Jumps (pops) out of gear: check first for worn shift control linkage [MT-12] and a worn or damaged check plug return spring and check ball [MT-26]; then a worn shift fork [MT-26] and worn or damaged gears [MT-24]. Symptom chart: [MT-6]
Hard to shift or will not shift: check first for wrong oil or oil level too high [MT-9]; then worn shift control linkage [MT-12], worn baulk ring or damaged insert spring [MT-24]. Symptom chart: [MT-6]
Noise: check first for low oil level, then wrong oil [MT-9], then worn or damaged gears and bearings [MT-24]. Symptom chart: [MT-6]"""),
("Front pads and rotors, standard (not Brembo): what has to come off", """
Pads only: remove only the lower slide pin bolt and hang the cylinder body with a wire; the bracket (torque member) and hose stay on [BR-29]
Rotor: the bracket (torque member) sits over the rotor, so its two mounting bolts have to come out before the rotor comes off [BR-31]
Putting it back: bracket (torque member) bolts 153.5 N·m (16 kg-m, 113 ft-lb), slide pin bolt 26.5 N·m (2.7 kg-m, 20 ft-lb) [BR-27]
Wipe oil and grease off the washer seats on the knuckle and the bracket's mounting face first [BR-32]
Pump the brake pedal until it is firm, check for drag [BR-29]. Wheel nuts 108 N·m (80 ft-lb) [WT-39]. Then bed in the pads and rotors [BR-38]"""),
("Clutch bolts: pressure plate (clutch cover), slave cylinder (CSC), flywheel, transmission to engine", """
Pressure plate (clutch cover) bolts, tightened evenly in two steps: first 15 N·m (1.5 kg-m, 11 ft-lb), final 39 N·m (4.0 kg-m, 29 ft-lb) [CL-16]
Clutch slave cylinder (CSC, inside the bell housing) bolts: 9 N·m (0.92 kg-m, 80 in-lb), inch-pounds [CL-11]
Bleeder on the slave cylinder: 4.5 N·m (0.46 kg-m, 40 in-lb) [CL-11]
Clutch master cylinder nuts: 9.3 N·m (0.95 kg-m, 82 in-lb) [CL-8]
Flywheel bolts: 88.0 N·m (9.0 kg-m, 65 ft-lb) [EM-107]
Transmission to engine (bell housing) bolts: 75 N·m (7.7 kg-m, 55 ft-lb) and 46.6 N·m (4.8 kg-m, 34 ft-lb), positions on the page [MT-21]"""),
("Hood height at the front", """
Remove the hood lock, then turn the bumper rubbers until the hood's front end is 1 to 1.5 mm (0.04 to 0.059 in) lower than the fender [BL-13]
Plain mechanics, not printed in the manual: the hood rests on these rubbers, so screwed out (up) they hold it higher and screwed in (down) they let it sit lower
Then refit the hood lock, line it up with the striker, and tighten its bolts to 23.6 N·m (2.4 kg-m, 17 ft-lb) [BL-13]"""),
]
REF = re.compile(r"\[([A-Z]{2,3}-\d+)\]")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?(?:-\d+/\d+)?|\d+/\d+")
pages = {}
for f in man.rglob("*.md"):
    for b in re.split(r"(?m)^(?=# \[)", f.read_text(encoding="utf-8")):
        m = REF.match(b[2:])
        if m:
            pages.setdefault(m[1], []).append(b)
norm = lambda s: {x.replace(",", "") for x in NUM.findall(re.sub(r"(\d)- (\d)", r"\1-\2", s).replace("−", "-"))}
bad = nl = 0
jobs_dir = out / "Common jobs"
jobs_dir.mkdir(parents=True, exist_ok=True)
for f in jobs_dir.glob("*.md"):
    f.unlink()
B = kblib.Blocks()
B.start("[quick reference] Common jobs: torque specs, fluids, capacities and service limits — 2007 350Z")
B.add("Everyday names for the most asked numbers. The page in brackets is where the factory service manual gives the number: open that page for "
      "the tightening order, one-time-use parts and warnings before doing the job. N·m first, then kg-m and ft-lb. Watch for in-lb (inch-pounds): 12 in-lb = 1 ft-lb.")
(jobs_dir / "00 How to use.md").write_text(B.render(), encoding="utf-8")
biggest = 0
for n, (title, body) in enumerate(JOBS, 1):
    B = kblib.Blocks(430) if title.startswith(("Idle relearn", "Steering angle", "Immobilizer", "Gearbox", "Front pads", "Hood")) else kblib.Blocks()
    lines = [l for l in body.strip().split("\n")]
    refs = [r for l in lines for r in REF.findall(l)]
    head = f"[{refs[0]}] Quick reference: {title} — torque, capacity, spec — 2007 350Z"
    B.start(head)
    ask = next((v for k, v in ASK.items() if title.startswith(k)), None)
    if not ask:
        print("no everyday words for", title)
    B.add("Everyday words: " + (ask or "") + ".", head + " (continued)")
    for l in lines:
        nl += 1
        cited = REF.findall(l)
        if cited:
            have = set()
            for r in cited:
                if r not in pages:
                    print("NO PAGE", r, l); bad += 1
                have |= norm("\n".join(pages.get(r, [])))
            text = re.sub(r"\b[A-Z]{2,3}-\d+\b", "", REF.sub("", l))
            text = re.sub(r"\b(?:(?:Step|Steps) \d(?: to \d)?:?|6MT|5AT|O2|E-85|No\. 1 again)", "", text)
            miss = [x for x in norm(text) if x not in have]
            if miss:
                bad += 1
                print("CHECK", cited, miss, "|", l[:150])
        B.add("- " + l, head + " (continued)")
    biggest = max(biggest, B.stats()[1])
    short = next(k for k in ASK if title.startswith(k))
    (jobs_dir / f"{n:02d} {short}.md").write_text(B.render(), encoding="utf-8")
old = out / "Common jobs quick reference.md"
if old.exists():
    old.unlink()
print(len(JOBS), "jobs", nl, "lines,", bad, "to check; largest block", biggest)
