# Known-issues research notes - 2007 Nissan 350Z (Z33), VQ35HR

Companion to `known_issues.json` (25 issues, 9 does-not-apply entries). Researched 2026-12-26.
Everything in the JSON was read on a fetched web page or in local project files; nothing was written from memory. No torque values are stated anywhere.

## How the confidence label was assigned

| Label | Rule used |
|---|---|
| well-documented | Two or more independent sources describe the same failure on 2007-2008 350Z HR cars. An official Nissan/NHTSA document for the 2007-2008 350Z counts as one. |
| single-source | Exactly one source is explicitly about a 2007-2008 350Z HR car. Other sources, if any, are other model years or sister cars. |
| anecdotal | No source is explicitly about a 2007-2008 350Z HR car, or the only HR report is unresolved, or the explanations conflict. |

`inferred_from_other_models: true` marks every entry whose evidence is partly or wholly from earlier 350Zs, the G35/G37 or the 370Z. Several of those (compression rod bushings, differential bushing, axle click, fuel starvation) are chassis-wide Z33 items that are widely discussed, but I could not find a thread that names a 2007-2008 car, so they are labelled conservatively.

Part numbers, prices, labour hours and pressure readings in the JSON are owner reports from forums. They are flagged as such and should be checked against the VIN before ordering.

## NHTSA complaint themes (73 complaints in `vehicle_5466_details.json`)

Each complaint is counted once under its main theme (read manually, then keyword-checked).

| Theme | Count |
|---|---|
| Clutch system on the 6MT (pedal sticks/drops, slave or master cylinder, clutch failure, clutch noise) | 46 |
| Airbag - warning light / passenger occupant sensor | 10 |
| Airbag - unintended side/curtain deployment | 2 |
| Airbag - did not deploy in a crash | 1 |
| Original alloy wheels cracked / spoke fracture | 3 |
| Tyre pressure monitoring | 2 |
| Fuel tank will not fill (one of these also reports a dead window) | 2 |
| Power window (window only) | 1 |
| Wheel bearing / hub | 1 |
| Radiator cooling fan failed twice | 1 |
| Seat belt locking | 1 |
| Automatic transmission (owner calls it a CVT) | 1 |
| Engine failure / stalling on a used car | 1 |
| Rattle, creak and misfire at 1,000 rpm | 1 |
| **Total** | **73** |

Inside the 46 clutch complaints (keyword pass, overlapping): about 34 describe the pedal sticking, dropping or losing pressure; 17 name the slave/master cylinder or campaign P7252; 4 mention fluid loss; 6 are mainly about rattle/grinding/noise. Incident dates run from 2007 to 2017.

No complaint mentions oil pressure or gallery gaskets, fuel starvation, axle click, a steering lock, or the soft top.

Also in the local NHTSA file: recall 08V521000 (occupant classification system, 2007-2008 350Z included) and investigation EA07-005 (wheel spoke fracture, closed with no defect found in original wheels; all separations involved aftermarket-chromed wheels).

## Sources that blocked me (dropped, not worked around)

| Source | What happened |
|---|---|
| z1motorsports.com, z1offroad.com | HTTP 403 |
| conceptzperformance.com | HTTP 403 |
| forums.nicoclub.com, nicoclub.com | HTTP 403 |
| repairpal.com | HTTP 403 |
| my350z.com `...-printthread.html` pages | HTTP 403 (normal thread URLs worked) |
| the370z.com | TLS error (unsupported protocol) |
| evo.co.uk 350Z checkpoints article | HTTP 410 Gone |
| garagedreams.net buyer's guide | returned no content |
| blog.1aauto.com | returned an unrelated index page |
| Online NHTSA / other PDFs | not fetched (no-download rule) |

Local bulletin PDFs already in `E:\350zPRO\sources\nhtsa\mc_pdfs` were read instead: NTB08-002a (clutch campaign, VIN ranges), NTB17-030 (fuel tank slow to fill, lists 2003-2009 350Z), NTB92-123d (wheel chroming), NTB13-107G (key not detected). The NTB08-002 owner-letter PDF contains only a "pages omitted - copyright" notice. NTB-11-019 (idle) and FE-08-003 (fuel fill) have no local document, only a one-line summary.

## Items I could not corroborate for the HR (left out of the JSON)

- **Brakes (judder, Brembo vs standard):** no HR-specific failure pattern found. The local list has only general Nissan brake bulletins (NTB00033E, NTB04094A).
- **Power steering hose or pump leaks:** one DIY thread, model year and engine not stated. One poster says the original high-pressure hose (49720-CF40A) is discontinued - unverified.
- **Thermostat failure:** nothing found.
- **Door lock actuators:** only generic repair-estimate pages; no 350Z HR pattern.
- **Tail light condensation / water in the hatch area:** only a 2004-car thread with no confirmed cause. Local bulletin NTB-03-074-C says lamp fogging is generally not a defect.
- **A/C:** nothing HR-specific. Local NTB09099A is a general refrigerant-joint O-ring bulletin.
- **Bose amplifier cutting out:** described as very common, but the thread read is a 2003 car; not confirmed for the 2007-2008 audio system.
- **Battery drain:** one 2005 car (stuck driver's door switch plus an aftermarket radio wiring fault).
- **Fuel pump / fuel damper ticking:** one UK thread with no engine stated; the one site describing it as a pattern was blocked.
- **Factory oil cooler O-ring leak:** thread is a 2006 car.
- **HR gearbox grinding into 5th:** one 2007 Nismo owner; no pattern. (The gearbox identity facts are in `does_not_apply`.)
- **Front lower link inner bushing, torn engine mounts:** threads without a model year; the bushing parts listing shown was 2003-2006.
- **Propeller shaft, differential internals, 5AT:** nothing found beyond one NHTSA complaint about the automatic.
- **Stability control / SLIP light, belt noise, hatch water leaks:** seen only in search-result excerpts, not on pages I read.

Claims seen only in search excerpts and deliberately **not** used as facts: bulletin NTB08-082 (in-tank fill limit vent valve bracket), the scope of NTB04-065 (axle click), Infiniti ITB11-018b (idle reprogram), a heater-connector part number, and "the HR has four cam sensors".

## Where sources contradicted each other

1. **Gallery gaskets:** widely given as the cause of low hot-idle oil pressure, but in two threads new gaskets did not restore pressure.
2. **Clutch:** Nissan's campaign replaced the slave cylinder on 2007 cars; many complaints say the pedal problem came back with a new one, and 2008 cars (never in the campaign) fail the same way. Whether the master cylinder is part of the cause is not settled.
3. **Neutral rattle:** "normal gearbox/flywheel rattle" versus "release bearing or slave cylinder".
4. **Idle surge:** owners blame 2007 ECM software, yet some cured it with a relearn alone; some say Nissan's newest 2007 software did not help and only 2008 software did. I could not read what bulletin NTB-11-019 actually instructs.
5. **Hard-to-fill tank:** Nissan's 2017 bulletin blames the tank-to-canister vent line; owners describe an earlier in-tank fix.
6. **Wheel cracks:** NHTSA and Nissan attribute separations to aftermarket chroming; a 2007 owner reports a crack in an untouched original wheel.
7. **Compression rod bushings:** stated not to be fluid-filled, yet one owner reports a failed one leaking thick black liquid.
8. **Differential bushing urgency:** "not a major problem" versus "do not ignore it".
9. **Oil cooler:** "a must for the HR" (one poster, track use) versus oil temperatures others consider normal.
10. **Gearbox naming:** the HR box is in the CD009 family with the same internals, but it is not interchangeable with a DE-car CD009.

## Local cross-checks against the converted factory manual

- No mention of ESCL, steering lock unit, Intelligent Key or push-button start in any section; the BL section covers the NATS key immobiliser. This supports the "370Z steering lock does not apply" entry.
- P1273 and P1283 do not appear in the EC section. P0011/P0021, P0340/P0345, P010B/P010C/P010D, P0461, P1217 and P1610-P1615 do.
- LU-7 oil pressure check values (quoted in the gallery-gasket notes) are specified at 80 C oil temperature, which is also what owners say on the forum. This is the one place the JSON repeats a factory-manual number; it is a pressure, not a torque.
- GW-52/GW-53 hold the window reset-switch procedure that owners quote.
- PG-20/PG-21 hold the IPDM E/R auto active test, which includes the cooling fan.
- FL shows a main and a sub fuel level sensor unit.
- "dual mass" has no hit anywhere, so the dual-mass flywheel statement in the neutral-rattle entry rests on forum posters only.
- The local bulletin list has **no** bulletin for gallery gaskets, axle click, radiator fan motors, window motors, compression rods or the soft top.
