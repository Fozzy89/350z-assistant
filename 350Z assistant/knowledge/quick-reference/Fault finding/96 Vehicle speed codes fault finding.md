# [EC-496] Fault finding, part 1 of 2: Vehicle speed code P0500, speedometer dead, and cruise control speed code P1574 — meaning, what to repair first — symptom, causes and checks

Everyday words: speedometer not working, vehicle speed sensor, VSS code, P0500, P1574, speedo dead ABS light on.
- This car has no speed sensor of its own for the engine computer. The ABS computer sends the speed from the wheel sensors to the meter unit, and that sends it to the engine computer [EC-496]. So P0500 is usually read together with the ABS codes
- P0500: the computer sees almost 0 km/h (0 MPH) while you drive [EC-496]. Light after two trips [EC-50]. The radiator fans then run on high whenever the engine runs [EC-496]
- P1574: the two speed signals differ, only the cruise control is affected, no light [EC-625]
- Drive carefully and slowly to the repair: with an ABS light there is no ABS, and without speedometer you may speed (general advice, not from the manual)
1. U1000, U1001 or U1010 there too: repair that first, sheet Communication codes [EC-496] [EC-625]
2. P1574 with P0500: P0500 first. P1574 with P0605: P0605 first [EC-625]
3. ABS or SLIP light on: read the ABS codes, sheet ABS wheel sensor codes. That is the manual's first step [EC-497]

# [DI-47] Fault finding, part 2 of 2: Vehicle speed code P0500, speedometer dead, and cruise control speed code P1574 — more checks, repair, proof — symptom, causes and checks

Everyday words: speedometer not working, vehicle speed sensor, VSS code, P0500, P1574, speedo dead ABS light on.
4. Battery weak lately? 7 - 8 V for about 2 seconds is enough to store a false speed fault in the meter unit [DI-47]. Charge, clear, test again
5. Meter fuses 14 and 19 [DI-17], ABS fuse: sheet Fuses and relays
6. Speedometer dead, no ABS code: do the meter self test, sheet Fuel level codes. Needle does not move in it: the meter is bad [DI-15]
7. Needle moves in the test, ABS has no fault: the manual then points to the meter unit (unified meter and A/C amp.) [DI-55]. Test the plugs before you buy one (general advice, not from the manual)
8. P1574 with an automatic: read the gearbox codes too, sheet Automatic gearbox codes [EC-626]
9. Other wheel or tire sizes than original make the speed wrong (general advice, not from the manual)
10. Clear the codes. Drive: the live speed on a scan tool must go over 10 km/h (6 MPH) and match the speedometer [EC-497]
