# [LT-26] Fault finding, part 1 of 5: One headlight, both headlights, high beam, tail lights or brake lights do not work — safety and first sort — symptom, causes and checks

Everyday words: headlight out, one light out, reverse light not working, no low beam, no high beam, taillights not working, brake lights out, lights wont turn off, daytime lights.
- Do not drive in the dark without low beam or tail lights, and not at all without brake lights (general advice, not from the manual)
- DANGER, high voltage: these are xenon lights. Lights off, BOTH door windows down, only then battery negative cable off, before you touch bulb or ballast. Never use a meter on the ballast circuit [LT-26]
- CAUTION: with the battery off, never open or close a door while its window is fully up [LT-26]
1. ONE low beam out: next block
2. BOTH low beams or both high beams out: third block
3. Tail, parking and license plate lights out together: last block
4. A single small bulb: see the sheet Outside bulbs
- Reverse light (measuring with the lever in R: parking brake on, wheels chocked, engine OFF, nobody under the car (general advice, not from the manual)): bulb 12V 21W [LT-126], its fuse No. 83 (10A) in the IPDM E/R [PG-23]. Automatic: back-up lamp relay in the middle of the dash behind the triple meters, not in the engine bay [PG-71].
5. Fuses, in the IPDM E/R in the engine bay: low beam right 15A No. 76, left 15A No. 86, high beam right 10A No. 72 [LT-6], left 10A No. 74 [LT-7]. A new fuse blows again: find the short first [LT-16]

# [LT-6] Fault finding, part 2 of 5: One headlight, both headlights, high beam, tail lights or brake lights do not work — one low beam out, flickering or dim — symptom, causes and checks

Everyday words: headlight out, one light out, reverse light not working, no low beam, no high beam, taillights not working, brake lights out, lights wont turn off, daytime lights.
- Fuse first, in the IPDM E/R: left low beam No. 86 (15A), right low beam No. 76 (15A) [LT-6]
1. Fuse good: in most cases it is the xenon bulb [LT-26]. Worn bulb: much dimmer, flashes, or reddish light [LT-26]
2. Swap in a known good bulb. Lights up: buy a bulb. If not, swap the ballast (HID control unit), then the housing [LT-27]
3. Before you buy a ballast, check power. LIGHTS AND IGNITION OFF FIRST, then unplug the headlight, only then ignition on, lights on. Right plug E24 terminal 7, left plug E40 terminal 7: battery voltage to ground [LT-25]
4. No voltage with a good fuse: wire from the IPDM E/R plug E7, terminal 20 for the right side, terminal 30 for the left side [LT-25]. Wire good: IPDM E/R [LT-25]
5. Voltage there: terminal 4 of the HEADLIGHT plug (E24 right, E40 left) must have contact to ground [LT-25]
6. Bulb and ballast change: see the sheet Headlight bulb and headlight

# [LT-6] Fault finding, part 3 of 5: One headlight, both headlights, high beam, tail lights or brake lights do not work — high beam out, or both sides out — symptom, causes and checks

Everyday words: headlight out, one light out, reverse light not working, no low beam, no high beam, taillights not working, brake lights out, lights wont turn off, daytime lights.
- One bulb per side makes both beams. For high beam a magnet moves a shade, so high beam alone out is never the bulb [LT-6] [LT-7]
1. One high beam out: fuse 72 (right) [LT-6] or 74 (left) [LT-7]. Then terminal 3 of the headlight plug (E24 right, E40 left) with high beam on: battery voltage [LT-21]
2. Voltage and ground good but no high beam: the shade magnet in the headlight (general advice, not from the manual)
3. Both sides out: run the auto active test of the IPDM E/R, no scan tool needed, see the sheet BCM and IPDM [LT-19] [LT-22]
4. Lights come on in the test: the fault is the light switch on the column, the body computer (BCM) or the data line [LT-22] [LT-23]
5. Lights stay off in the test: fuses, wires, ground or the IPDM E/R itself [LT-23] [LT-24]
6. Quick switch check: the headlight switch shares a line with the right turn signal and the parking light position. If those fail too, the column switch or its wires are at fault [LT-92]
7. Headlights stay on: with the switch left on, they go off by themselves 5 minutes after the ignition is off [LT-7]. Do they stay on with the switch off: column switch, data line or IPDM E/R [LT-26]

# [LT-34] Fault finding, part 4 of 5: One headlight, both headlights, high beam, tail lights or brake lights do not work — Canada cars: daytime lights — symptom, causes and checks

Everyday words: headlight out, one light out, reverse light not working, no low beam, no high beam, taillights not working, brake lights out, lights wont turn off, daytime lights.
- Low beam, parking and tail lights come on by themselves with the engine running once the parking brake is released. That is normal [LT-34]
- If parking and tail lights fail only there: fuse 33 (10A) in the box near the battery and the daytime light relay [LT-34]
- USA cars do not have this relay [LT-104]

# [LT-29] Fault finding, part 5 of 5: One headlight, both headlights, high beam, tail lights or brake lights do not work — tail, parking and license plate lights, brake lights — symptom, causes and checks

Everyday words: headlight out, one light out, reverse light not working, no low beam, no high beam, taillights not working, brake lights out, lights wont turn off, daytime lights.
- TAIL LIGHTS STAY ON with the key out, car must be parked: both windows down first, then battery negative off; never open or close a door with the glass fully up [LT-29]
1. All dead together: fuse 71 (10A) in the IPDM E/R [LT-5], then the auto active test. They light in the test: switch, body computer or data line. They stay dark: wires or IPDM E/R [LT-116]
2. One tail light dead: at its plug (right T17, left T9) terminal 2 must have battery voltage with the lights on [LT-117], terminal 3 ground [LT-104]. Both good: replace the lamp, it is LED [LT-172]
3. License plate light: right plug T104, left plug T102, terminal 2 battery voltage [LT-117]
4. All brake lights dead: fuse 20 (10A), inside the car, then the brake light switch at the pedal [LT-95]. Bridge its two wires: lights on means the switch is bad or out of adjustment (general advice, not from the manual)
5. Brake lights always on: brake pedal switch or its adjustment, it also drains the battery (general advice, not from the manual)
6. Automatic: a dead brake light switch can also keep the shifter locked in P, see the sheet Stuck in park
