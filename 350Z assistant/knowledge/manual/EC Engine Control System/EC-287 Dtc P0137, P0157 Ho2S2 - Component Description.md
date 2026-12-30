# [EC-287 to EC-292] DTC P0137, P0157 HO2S2 — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-287 to EC-292 (EC.pdf pages 287–292), parts group 226A0, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0137, P0157 HO2S2”.

In this file: Component Description (EC-287); CONSULT-III Reference Value in Data Monitor Mode (EC-287); On Board Diagnosis Logic (EC-287); DTC Confirmation Procedure (EC-288); Overall Function Check (EC-288); Wiring Diagram (EC-289).

# [EC-287] DTC P0137, P0157 HO2S2 › Component Description — 2007 350Z service manual, Engine Control System

The heated oxygen sensor 2, after three way catalyst 1, monitors the oxygen level in the exhaust gas on each bank. Even if switching characteristics of the air fuel ratio (A/F) sensor 1 are shifted, the air-fuel ratio is controlled to stoichiometric, by the signal from the heated oxygen sensor 2. This sensor is made of ceramic zirconia. The zirconia generates voltage from approximately 1V in richer conditions to 0V in leaner conditions. Under normal conditions the heated oxygen sensor 2 is not used for engine control operation.
[Figure SEF327R. Text in the figure: Holder; Heater pad; Zirconia tube—.]

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-287] DTC P0137, P0157 HO2S2 › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| HO2S2 (B1) HO2S2 (B2) | • Revving engine from idle to 3,000 rpm quickly after the following conditions are met – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load | 0 - 0.3V ←→ Approx. 0.6 - 1.0V |
| HO2S2 MNTR(B1) HO2S2 MNTR(B2) | • Revving engine from idle to 3,000 rpm quickly after the following conditions are met – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load | LEAN ←→ RICH |

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-287] DTC P0137, P0157 HO2S2 › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

The heated oxygen sensor 2 has a much longer switching time between rich and lean than the air fuel ratio (A/F) sensor 1. The oxygen storage capacity before the three way catalyst 1 causes the longer switching time. To judge the malfunctions of heated oxygen sensor 2, ECM monitors whether the maximum voltage of the sensor is sufficiently high during the various driving condition such as fuel-cut.
[Figure SEF259VA. Text in the figure: OK; NG; OV.]

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0137 0137 (Bank 1) | Heated oxygen sensor 2 circuit low voltage | The maximum voltage from the sensor is not reached to the specified voltage. | • Harness or connectors (The sensor circuit is open or shorted) • Heated oxygen sensor 2 • Fuel pressure • Fuel injector • Intake air leaks |

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-287] DTC P0137, P0157 HO2S2 › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0157 0157 (Bank 2) | Heated oxygen sensor 2 circuit low voltage | The maximum voltage from the sensor is not reached to the specified voltage. | • Harness or connectors (The sensor circuit is open or shorted) • Heated oxygen sensor 2 • Fuel pressure • Fuel injector • Intake air leaks |

# [EC-288] DTC P0137, P0157 HO2S2 › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
**TESTING CONDITION: For better results, perform “DTC WORK SUPPORT” at a temperature of 0 to 30 °C (32 to 86 °F).**
1. Turn ignition switch ON and select “DATA MONITOR” mode with CONSULT-III
2. Start engine and warm it up to the normal operating temperature.
3. Turn ignition switch OFF and wait at least 10 seconds.
4. Start engine and keep the engine speed between 3,500 and 4,000 rpm for at least 1 minute under no load.
5. Let engine idle for 1 minute.
6. Make sure that “COOLAN TEMP/S” indicates more than 70°C (158°F). If not, warm up engine and go to next step when “COOLAN TEMP/S” indication reaches to 70°C (158°F).
7. Open engine hood.

Everyday words: O2 sensor test, downstream oxygen sensor.

(NOT THE END: step 8 and the rest are on [EC-288]. Search for them before giving this procedure.)

# [EC-288] DTC P0137, P0157 HO2S2 › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 7 come before this, on [EC-288].)

8. Select “HO2S2 (B1) P1147” (for DTC P0137) or “HO2S2 (B2) P1167” (for DTC P0157) of “HO2S2” in “DTC WORK SUPPORT” mode with CONSULT-III.
9. Start engine and following the instruction of CONSULT-III.
    **NOTE:**
    It will take at most 10 minutes until “COMPLETED” is displayed.
10. Make sure that “OK” is displayed after touching “SELF-DIAG RESULTS”. If “NG” is displayed, refer to EC-293, "Diagnostic Procedure" . If “CAN NOT BE DIAGNOSED” is displayed, perform the following.
a. Turn ignition switch OFF and leave the vehicle in a cool place (soak the vehicle).
b. Return to step 1.

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-288] DTC P0137, P0157 HO2S2 › Overall Function Check — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall function of the heated oxygen sensor 2 circuit. During this check, a 1st trip DTC might not be confirmed.
**WITH GST**
1. Start engine and warm it up to the normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Start engine and keep the engine speed between 3,500 and 4,000 rpm for at least 1 minute under no load.
4. Let engine idle for 1 minute.
5. Set voltmeter probes between ECM terminal 76 [HO2S2 (B1) signal] or 80 [HO2S2 (B2) signal] and ground.
6. Check the voltage when revving up to 4,000 rpm under no load at least 10 times. (Depress and release accelerator pedal as soon as possible.)
[Figure PBIB3473E. Text in the figure: H.S..]
    **The voltage should be above 0.68V at least once during this procedure. If the voltage can be confirmed in step 6, step 7 is not necessary.**

Everyday words: O2 sensor test, downstream oxygen sensor.

(NOT THE END: step 7 and the rest are on [EC-288]. Search for them before giving this procedure.)

# [EC-288] DTC P0137, P0157 HO2S2 › Overall Function Check › WITH GST (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 6 come before this, on [EC-288].)

7. Keep vehicle at idling for 10 minutes, then check the voltage. Or check the voltage when coasting from 80 km/h (50 MPH) in D position (A/T), 4th gear position (M/T).
    **The voltage should be above 0.68V at least once during this procedure.**
8. If NG, go to EC-293, "Diagnostic Procedure" .

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-289] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1634E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-O2S2B1-01; IGNITION SWITCH; : DETECTABLE LINE FOR DTC; ON OR START; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; POWER; REFER TO PG-POWER.; 15A; 85; DISTRIBUTION; MODULE; ENGINE ROOM); 24; E7; B/W; E12; F3; R/B; TO EC-O2H2B2; HEATED OXYGEN; SENSOR 2; (BANK 1); F45; W/R; G/B; ■G; TO EC-ECTS; 84; 17; O2SR1; 76; GNDA; O2HR1; ECM; F110; F111; 23; 22; 21; 20; 19; 18; 32;

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-289] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1634E, text continued: 31; 30; 29; 28; 27; 26; 25; GY; H.S.; 13; 33; 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15;
[Wiring diagram TBWT1634E, text continued: 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 80; 88; 92; 96; BR.]

# [EC-290] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 17 | P | Heated oxygen sensor 2 heater (bank 1) | [Engine is running] • Engine speed: Below 3,600 rpm after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load. | [Figure PBIB3545E] 0 - 14V★ |

# [EC-290] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 17 | P | Heated oxygen sensor 2 heater (bank 1) | [Ignition switch: ON] • Engine stopped [Engine is running] • Engine speed: Above 3,600 rpm | BATTERY VOLTAGE (11 - 14V) |
| 76 | W/R | Heated oxygen sensor 2 (bank 1) | [Engine is running] • Revving engine from idle to 3,000 rpm quickly after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load. | 0 - 1.0V |

# [EC-290] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 84 | G | Sensor ground (Heated oxygen sensor 2, Engine coolant temperature sensor, Engine oil temperature sensor) | [Engine is running] • Warm-up condition • Idle speed | 0V |

[Figure PBIB3545E. Text in the figure: 50mSec/div; 5V/div.]

# [EC-291] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1635E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-O2S2B2-01; IGNITION SWITCH; : DETECTABLE LINE FOR DTC; ON OR START; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; POWER; REFER TO PG-POWER.; 15A; 85; DISTRIBUTION; MODULE; ENGINE ROOM); 24; E7; B/W; E12; F3; R/B; HEATED OXYGEN; SENSOR 2; (BANK 2); F46; PU/W; R/Y; G/R; ■G; TO EC-ECTS; 33; 80; 84; O2HR2; O2SR2; GNDA; ECM; F110; F111; 23; 22; 21; 20; 19; 18; 17;

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-291] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1635E, text continued: 32; 31; 30; 29; 28; 27; 26; 25; GY; H.S.; 13; 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15;
[Wiring diagram TBWT1635E, text continued: 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 88; 92; 96; BR.]

# [EC-292] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 33 | PU/W | Heated oxygen sensor 2 heater (bank 2) | [Engine is running] • Engine speed: Below 3,600 rpm after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load. | [Figure PBIB3545E] 0 - 14V★ |

# [EC-292] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 33 | PU/W | Heated oxygen sensor 2 heater (bank 2) | [Ignition switch: ON] • Engine stopped [Engine is running] • Engine speed: Above 3,600 rpm | BATTERY VOLTAGE (11 - 14V) |

# [EC-292] DTC P0137, P0157 HO2S2 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 80 | R/Y | Heated oxygen sensor 2 (bank 2) | [Engine is running] • Revving engine from idle to 3,000 rpm quickly after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load. | 0 - 1.0V |
| 84 | G | Sensor ground (Heated oxygen sensor 2, Engine coolant temperature sensor, Engine oil temperature sensor) | [Engine is running] • Warm-up condition • Idle speed | 0V |

[Figure PBIB3545E. Text in the figure: 50mSec/div; 5V/div.]
