# [EC-87] Fault finding, part 1 of 3: Many trouble codes together: which one to repair first — write down, sort — symptom, causes and checks

Everyday words: scanner shows a bunch of codes, where to start, multiple codes, lots of codes, which code first, codes all over the place, check engine and ABS and SLIP light together, too many codes.
1. Write down ALL codes of ALL computers: engine, and with an automatic also the gearbox, and ABS. Stored and pending, with the freeze frame data. Only then clear anything
2. Think back: did it start after a repair, a dead battery, a jump start or water? Then most codes may be leftovers. Clear once, drive, and look which come back (general advice, not from the manual)
3. Battery and charging first, sheet Battery light. Low voltage makes every computer complain (general advice, not from the manual)
4. The order of the manual for engine codes: U1000, U1001, U1010 before everything [EC-87]
5. Then group 1: air flow, intake air, coolant, oil and fuel temperature, throttle and pedal sensors, thermostat, knock, crank and cam sensors, fuel level, speed, P0605, P0643, P0700, P0705, P0850, key codes P1610 to P1615 [EC-87]
6. Then group 2: sensor heaters, front and rear oxygen sensors, purge and vent valve, tank pressure sensor, P0550, P0603, gearbox solenoids, throttle motor, P1217, P1805 [EC-88]
7. LAST group 3: P0171, P0174, P0172, P0175, misfire P0300 to P0306, catalyst P0420, P0430, fuel vapor leaks, valve timing P0011, P0021, idle P0506, P0507, cruise control [EC-88]
- Group 3 codes are mostly results of something else (general advice, not from the manual)

# [EC-48] Fault finding, part 2 of 3: Many trouble codes together: which one to repair first — what the common codes mean, one line each — symptom, causes and checks

Everyday words: scanner shows a bunch of codes, where to start, multiple codes, lots of codes, which code first, codes all over the place, check engine and ABS and SLIP light together, too many codes.
- Give only these meanings, never one from memory. Then search "fault finding" plus the code that comes first
- U1000 computers do not talk on the CAN line, P0011 / P0021 intake cam timing right / left, P0101 AIR FLOW sensor right (not the pedal), P010B air flow sensor left [EC-48]
- P0128 thermostat, P0171 / P0174 too lean right / left, P0172 / P0175 too rich right / left, P0300 several cylinders misfire, P0301 to P0306 that cylinder [EC-49]
- P0335 crank sensor, P0340 / P0345 cam sensor right / left, P0420 / P0430 catalyst right / left, P0442 small fuel vapor leak, P0455 big vapor leak, P0456 VERY SMALL vapor leak: gas cap first, P0500 speed signal, P0506 / P0507 idle too low / too high, P0605 engine computer, P0643 sensor supply, P0700 gearbox computer has a code, P0705 gearbox position switch [EC-50]
- P1212 no word from the ABS computer, P1217 engine too hot [EC-51]

# [EM-22] Fault finding, part 3 of 3: Many trouble codes together: which one to repair first — find the one cause behind several codes — symptom, causes and checks

Everyday words: scanner shows a bunch of codes, where to start, multiple codes, lots of codes, which code first, codes all over the place, check engine and ABS and SLIP light together, too many codes.
1. Several sensors of different kinds dead at once: shared sensor supply or a common ground. With P0643: sheet Sensor supply code. Else sheet Poor engine ground
2. Codes from only one side of the engine: something only that side has. Bank 1 is the right side of the car, bank 2 the left [EM-22]: its air duct, air flow sensor, throttle, exhaust leak
3. Lean codes on BOTH sides: something both share: fuel pressure, plenum gasket, PCV or booster hose, sheet Lean codes
4. Air flow sensor and intake air temperature codes together: both sit in one part with one plug, look there first [EC-218]
5. Misfire and catalyst code: the misfire first, it ruins the catalyst, sheets Misfire and Catalyst codes
6. ABS light plus P0500 plus dead speedometer: wheel sensor or ABS unit, sheet Vehicle speed codes
7. Engine codes plus ABS codes C1130 to C1136: the engine is the cause [BRC-107]
8. Many codes of one engine side after a repair: a plug left off, sheet Check engine light after repair
- Repair ONE thing, clear, drive two trips, read again. Changing several parts at once hides what helped (general advice, not from the manual)
