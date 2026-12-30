# [EC-287] Fault finding, part 1 of 3: Rear oxygen sensor (heated oxygen sensor 2) codes P0137, P0138, P0139, P0157, P0158, P0159 — what they mean, safe to drive, easy checks first — symptom, causes and checks

Everyday words: downstream O2 sensor code, bank 1 sensor 2, bank 2 sensor 2, rear O2 sensor, O2 sensor low voltage, slow response, P0138, P0157.
- The rear sensor sits after the first catalyst and watches it. In normal driving it does not control the engine [EC-287]
- Bank 1, the car's right side [EM-22]: P0137 voltage never gets high enough, P0138 voltage too high or never gets low enough, P0139 reacts too slowly [EC-287] [EC-299] [EC-313]
- Bank 2, left side, same order: P0157, P0158, P0159 [EC-287] [EC-299] [EC-313]
- Light comes on after two trips [EC-49]. Safe to drive if the engine runs normally (general advice, not from the manual)
1. P0171 or P0174 (lean), P0172 or P0175 (rich) there too: repair that first, sheet Lean codes [EC-294] [EC-309]
2. Heater code P0037, P0038, P0057 or P0058 there too: sheet Oxygen sensor heater codes first
3. Exhaust cold, car safely on stands: plug clicked in? Cable melted or torn? Water in the plug [EC-307]? Left and right sensor plugs mixed up?
4. Loosen and retighten the body grounds E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-293]
5. Exhaust leak near the sensor: outside air gives false values (general advice, not from the manual)

# [EC-103] Fault finding, part 2 of 3: Rear oxygen sensor (heated oxygen sensor 2) codes P0137, P0138, P0139, P0157, P0158, P0159 — test the sensor signal (scan tool or voltmeter) — symptom, causes and checks

Everyday words: downstream O2 sensor code, bank 1 sensor 2, bank 2 sensor 2, rear O2 sensor, O2 sensor low voltage, slow response, P0138, P0157.
- A scan tool with live data shows the rear sensor voltage. Without one: voltmeter between ground and the engine computer plug (ECM) behind the passenger side lower dash panel [EC-103], ECM 76 (W/R, white with red) for bank 1, ECM 80 (R/Y, red with yellow) for bank 2 [EC-296] [EC-176] [EC-178]
- STOP: never let the two test probes touch, that can kill the ECM. Use body ground, not an ECM ground pin [EC-20]
1. Engine warm, key OFF at least 10 seconds. Start, hold 3,500 to 4,000 rpm for 1 minute in neutral, idle 1 minute [EC-296]
2. Snap the accelerator up to 4,000 rpm and let go, at least 10 times. The voltage must rise above 0.68V at least once [EC-297]
3. Idle for 10 minutes, or coast down from 80 km/h (50 MPH) in 4th gear (automatic in D) with a helper reading. The voltage must fall below 0.18V at least once [EC-297]
4. P0139 and P0159: in the same test the voltage must change by more than 0.24V within 1 second [EC-314]
5. All reached: the sensor is good, test the wires. Not reached: test the wires first too, then replace the sensor [EC-295] [EC-297]
- Do this outdoors, exhaust gas is deadly

# [EC-19] Fault finding, part 3 of 3: Rear oxygen sensor (heated oxygen sensor 2) codes P0137, P0138, P0139, P0157, P0158, P0159 — test the wires, what to replace, proof it is fixed — symptom, causes and checks

Everyday words: downstream O2 sensor code, bank 1 sensor 2, bank 2 sensor 2, rear O2 sensor, O2 sensor low voltage, slow response, P0138, P0157.
1. Key OFF, battery minus off, ECM plug off [EC-19], sensor plug off
2. Sensor terminal 4 to ECM 76 (bank 1) or ECM 80 (bank 2): continuity [EC-295]
3. Sensor terminal 1 to ECM 84 (G, green), the shared sensor ground: continuity [EC-295] [EC-290]
4. The same wires must have no contact to ground or power [EC-295]. Bad: repair the wire
5. ECM 84 is also the ground of the coolant and oil temperature sensors [EC-290]. Codes P0118 or P0198 together with these: look at this ground wire first (general advice, not from the manual)
6. Wires good, sensor test failed: replace the sensor of that side, job sheet Oxygen sensors, 50.0 N·m (5.1 kg-m, 37 ft-lb) [EM-22]. One that fell more than 0.5 m (19.7 in) goes in the trash [EC-296]
7. All plugs on, ECM lever fully locked [EC-19], battery on, relearns in the sheet Relearns
8. Clear the codes, do the sensor test above again, drive normally on several trips and read the codes, also pending ones
- Do not confuse: P0420 and P0430 are the catalyst, sheet Catalyst codes
