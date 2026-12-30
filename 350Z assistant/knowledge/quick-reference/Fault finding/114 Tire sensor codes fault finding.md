# [WT-23] Fault finding, part 1 of 3: Tire pressure monitoring (TPMS) codes C1704 to C1729 and their blink codes — code list — symptom, causes and checks

Everyday words: C1704, C1708, C1712, C1716, C1720, C1724, C1729, TPMS code, tire sensor no data, tire sensor battery low.
- Order is always front left, front right, rear right, rear left. The blink number is what the light shows without a scan tool, how to start it: sheet Tire pressure light
- C1704, C1705, C1706, C1707 (blink 15, 16, 17, 18): that tire is at 190 kPa (28 psi) or less [WT-23] [WT-26]
- C1708, C1709, C1710, C1711 (blink 21, 22, 23, 24): nothing received from that sensor [WT-23] [WT-26]
- C1712, C1713, C1714, C1715 (blink 31, 32, 33, 34): its data are garbled [WT-23] [WT-26]
- C1716, C1717, C1718, C1719 (blink 35, 36, 37, 38): its pressure value is wrong [WT-23] [WT-26]
- C1720, C1721, C1722, C1723 (blink 41, 42, 43, 44): its function code is wrong [WT-23] [WT-26]
- C1724, C1725, C1726, C1727 (blink 45, 46, 47, 48): its battery is weak [WT-23] [WT-26]
- C1729 (blink 52): speed signal [WT-23] [WT-26]
- Safe to drive when the pressures are right; check them by hand (general advice, not from the manual)
- The place is only right if all sensors were registered since the last wheel swap. If not, register first, then read again [WT-23]

# [WT-39] Fault finding, part 2 of 3: Tire pressure monitoring (TPMS) codes C1704 to C1729 and their blink codes — repair by code — symptom, causes and checks

Everyday words: C1704, C1708, C1712, C1716, C1720, C1724, C1729, TPMS code, tire sensor no data, tire sensor battery low.
1. All pressures by hand, cold: 240 kPa (35 psi) [WT-39]
2. C1704 to C1707: fill, look for the leak. No other repair [WT-23]
3. ALL four "no data": not four dead sensors. Does the key remote still open the doors? The same receiver hears both [WT-10]. Look at its plug M78 behind the lower passenger dash [WT-30]. Plug good: the manual replaces the body computer (BCM) [WT-30]. After new wheels without sensors it is normal (general advice, not from the manual)
4. One wheel "no data": register all sensors. That one cannot be registered: replace it [WT-30]
5. C1712 to C1715 and C1720 to C1727: register all, drive, still there: replace that sensor, register again [WT-30] [WT-31]
6. C1716 to C1719: pressure really 64 psi or more? Let air out [WT-31]. Scan tool shows 64 psi or more in a normal tire: replace the sensor [WT-31]
7. C1729: with U1000 the communication first, otherwise the meter, sheet Vehicle speed codes [WT-32]
- Replacing and registering: sheet Tire pressure sensors. A tire shop with a TPMS tool can wake and test each sensor in a minute (general advice, not from the manual)

# [WT-30] Fault finding, part 3 of 3: Tire pressure monitoring (TPMS) codes C1704 to C1729 and their blink codes — proof — symptom, causes and checks

Everyday words: C1704, C1708, C1712, C1716, C1720, C1724, C1729, TPMS code, tire sensor no data, tire sensor battery low.
1. After registering drive at 40 km/h (25 MPH) or more for 3 minutes, then 10 minutes at any speed [WT-30]
2. Read the four pressures with the scan tool within 5 minutes after that [WT-30]. They must fit your tire gauge
3. Without a scan tool: ignition ON: the light comes on for 1 second and goes out [WT-27]
4. Light flashes for 1 minute and stays on: the fault is still there [WT-11]
