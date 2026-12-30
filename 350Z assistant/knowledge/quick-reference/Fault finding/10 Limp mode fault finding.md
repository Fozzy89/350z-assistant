# [EC-89] Fault finding, part 1 of 3: No power, will not rev, stuck at low rpm, limp mode (fail-safe) — what the rpm limit tells you — symptom, causes and checks

Everyday words: no power, limp mode, wont rev over 2500, stuck at 2000 rpm, wont go over 3000 rpm, rev limit, pedal does nothing, slow, gas pedal not responding.
- The engine computer limits the engine on purpose when it no longer trusts a sensor or the throttle. The check engine light comes on [EC-89]
1. Read the codes first (sheet Read codes). The limit and the code belong together:
2. Will not go over 2,400 rpm: air flow sensor code P0102, P0103, P010C or P010D [EC-89]
3. Will not go over 2,500 rpm and the check engine light never lights: a fault for five trips and the warning lamp circuit itself is open [EC-90]
4. Will not go over 2,000 rpm: throttle return spring, P1238 or P2119 [EC-89]. Do not drive
5. Slows down by itself, stalls after stopping, then no more than 1,000 rpm in N, P or neutral: throttle stuck open, P1238 or P2119 [EC-89]. Do not drive it
6. Pedal does nothing, engine only idles a little high: throttle held at approx. 5 degrees by its spring: P0643, P1233, P2101, P1236, P2118, P1290, P2100 or P2103 [EC-89]
7. Pedal works but slow and weak: throttle or pedal sensor codes P0122, P0123, P0222, P0223, P0227, P0228, P1239, P2132, P2133, P2122, P2123, P2127, P2128, P2135 or P2138 [EC-89]
8. About 3,000 rpm limit, maybe with P0011 or P0021: valve timing and oil pressure. Owners report it (general advice and known issues, not from the manual). Check oil level now, see the sheet Oil pressure light

# [EC-569] Fault finding, part 2 of 3: No power, will not rev, stuck at low rpm, limp mode (fail-safe) — what to do — symptom, causes and checks

Everyday words: no power, limp mode, wont rev over 2500, stuck at 2000 rpm, wont go over 3000 rpm, rev limit, pedal does nothing, slow, gas pedal not responding.
- Pull over when it is safe, let it idle, check oil level, coolant gauge and lights before going on
1. Key OFF for a minute and restart. Normal power back: the fault comes and goes, read the codes before it clears (general advice, not from the manual)
2. Did somebody just have the intake tubes off? Both air flow sensor plugs, then the tubes and clamps
3. Throttle codes: remove the air ducts, look for dirt around both throttle plates [EC-569]; then see the sheet Throttle codes
4. Several sensor codes plus P0643: one shorted sensor pulls the shared supply down. Fix P0643 first [EC-394]
5. Grounds: loosen and retighten E17, E43 and B102, or F152 on cars without VDC, navigation and phone [EC-146]
6. After the repair: clear the codes, then the relearns in the sheet Idle relearn
7. Automatic only, and it stays in one gear: the gearbox computer has its own safety mode. Read the gearbox codes too

# [EC-90] Fault finding, part 3 of 3: No power, will not rev, stuck at low rpm, limp mode (fail-safe) — no power but no code and no rpm limit — symptom, causes and checks

Everyday words: no power, limp mode, wont rev over 2500, stuck at 2000 rpm, wont go over 3000 rpm, rev limit, pedal does nothing, slow, gas pedal not responding.
1. Timing, then fuel pump, injectors, ignition: that is the manual's order for lack of power [EC-90]
2. Both air filters, both inlet tubes: anything sucked in or blocked? A rag in the tube happens (general advice, not from the manual)
3. Parking brake off, brakes not dragging: roll it on the flat and feel each wheel for heat, careful, hot (general advice, not from the manual)
4. Fuel pressure: about 350 kPa (3.57 kg/cm², 51 psi) at idle [EC-80]
5. Exhaust blocked: dents in the pipes or a rattling catalyst [EC-373]. A clogged one gets worse the higher you rev (general advice, not from the manual)
6. Compression: worst allowed 981 kPa (10.0 kg/cm², 142 psi) [EM-89]
7. Hot day, knocking or low octane fuel: the computer retards the timing and takes power away [EC-28]; use at least 91 AKI [GI-5]
8. Cannot hold more than 1,800 rpm standing in neutral: normal fuel cut at no load, not a fault [EC-28]
