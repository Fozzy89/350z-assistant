# [BRC-82] Fault finding, part 1 of 3: Stability control (VDC) codes: steering angle C1143, C1144, C1156, yaw and side sensor C1145, C1146, pressure sensor C1142, brake light switch C1116, brake fluid C1155 — what the code means, first checks — symptom, causes and checks

Everyday words: C1142, C1143, C1144, C1145, C1146, C1155, C1156, C1116, yaw rate sensor, steering angle sensor.
- Only cars with VDC, except C1116. VDC OFF and SLIP light on: no stability control, brakes work [BRC-82]. Drive gently (general advice, not from the manual)
1. C1144: the zero position of the steering angle was never set, after a wheel alignment, steering or suspension work [BRC-98]. Nothing is broken: sheet ABS VDC unit and sensors, zero setting with a scan tool [BRC-79]
2. C1143: zero has moved, or the sensor is bad [BRC-98]. Do the zero setting first
3. C1155: brake fluid low [BRC-98]. Below MIN: do NOT drive. Look for a leak and worn pads before you only fill up, sheet Brake warning light
4. C1145, C1146: came after spins or drifting with VDC off, or on a turntable or ferry: switch the engine off and on. Gone: no fault [BRC-111]
5. C1156 or U1000: communication, sheet Communication codes [BRC-98]
6. C1116: brake light switch. Do the brake lights work? Next part
7. The battery weak or disconnected lately: charge, clear, drive at 30 km/h (19 MPH) or more for 1 minute, read [BRC-96]

# [BRC-110] Fault finding, part 2 of 3: Stability control (VDC) codes: steering angle C1143, C1144, C1156, yaw and side sensor C1145, C1146, pressure sensor C1142, brake light switch C1116, brake fluid C1155 — steering angle C1143 and yaw sensor C1145, C1146: tests — symptom, causes and checks

Everyday words: C1142, C1143, C1144, C1145, C1146, C1155, C1156, C1116, yaw rate sensor, steering angle sensor.
- Control unit plug B114 is behind the right side of the dash [BRC-110] [BRC-129]
1. Scan tool, wheel straight: about 0°. Turned 90 ° right: about + 90°, left: about - 90° [BRC-110]
2. Wrong or jumping: plugs M22 and B114 off, look at the pins. Wire B114 terminal 2 to M22 terminal 3: continuity [BRC-110]
3. Wire good: replace the sensor behind the steering wheel, an airbag job [BRC-110]. Then the zero setting [BRC-79]
4. Yaw sensor, scan tool, car standing level: - 4 to + 4 deg/s and side - 1.1 to + 1.1 m/s² [BRC-112]
5. Driving: right turn negative, left turn positive, both values [BRC-112]
6. Wrong: sensor under the center console. Is it tight and the right way round, no drink in the plug? (general advice, not from the manual)
7. Wires B114 to its plug M51: 18 to 5, 34 to 3, 77 to 2, 78 to 1, 79 to 4, 80 to 6: continuity [BRC-112]
8. Wires good: replace the yaw sensor [BRC-112], sheet ABS VDC unit and sensors

# [BRC-108] Fault finding, part 3 of 3: Stability control (VDC) codes: steering angle C1143, C1144, C1156, yaw and side sensor C1145, C1146, pressure sensor C1142, brake light switch C1116, brake fluid C1155 — brake light switch C1116, pressure sensor C1142, fluid switch C1155: tests — symptom, causes and checks

Everyday words: C1142, C1143, C1144, C1145, C1146, C1155, C1156, C1116, yaw rate sensor, steering angle sensor.
1. Switch at the brake pedal, plug E111, terminals 3 and 4: connected with the pedal pressed, open with the pedal up [BRC-108]. Wrong: adjust or replace, sheet Brake pedal and stop lamp switch
2. Signal at the control unit, plug off: pedal pressed battery voltage, pedal up 0 V [BRC-109]. Cars with VDC: B114 terminal 48 [BRC-109]. Without VDC: E51 terminal 17 [BRC-67]
3. C1142: the manual tests this switch first [BRC-108], then the plugs E50 and B114 [BRC-109]
4. C1142, wires B114 to E50: 69 to 30, 68 to 31, 67 to 32 [BRC-109]
5. C1142, scan tool: pedal up about 0 bar, pressed it must rise [BRC-109]. Not, with good wires: the sensor is inside the ABS unit, the whole unit is replaced [BRC-110]
6. C1155 with the fluid full: plug E44 at the fluid container. E44 terminal 1 to B114 terminal 40: continuity, not to ground. Terminal 2 to ground: continuity [BRC-122]
7. Clear, then drive at 30 km/h (19 MPH) or more for about 1 minute, all lights off [BRC-96]
