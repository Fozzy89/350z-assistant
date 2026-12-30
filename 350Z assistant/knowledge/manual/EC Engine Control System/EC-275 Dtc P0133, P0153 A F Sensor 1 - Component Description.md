# [EC-275 to EC-280] DTC P0133, P0153 A/F SENSOR 1 — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-275 to EC-280 (EC.pdf pages 275–280), parts group 22693, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0133, P0153 A/F SENSOR 1”.

In this file: Component Description (EC-275); CONSULT-III Reference Value in Data Monitor Mode (EC-275); On Board Diagnosis Logic (EC-275); DTC Confirmation Procedure (EC-276); Wiring Diagram (EC-277).

# [EC-275] DTC P0133, P0153 A/F SENSOR 1 › Component Description — 2007 350Z service manual, Engine Control System

The air fuel ratio (A/F) sensor 1 is a planar one-cell limit current sensor. The sensor element of the A/F sensor 1 is composed an electrode layer, which transports ions. It has a heater in the element. The sensor is capable of precise measurement  = 1, but also in theλ lean and rich range. Together with its control electronics, the sensor outputs a clear, continuous signal throughout a wide  range.λ The exhaust gas components diffuse through the diffusion layer at the sensor cell. An electrode layer is applied voltage, and this current relative oxygen density in lean. Also this current relative hydrocarbon density in rich. Therefore, the A/F sensor 1 is able to indicate air fuel ratio by this electrode layer of current. In addition, a heater is integrated in the sensor to ensure the required operating temperature of about 800°C (1,472°F).
[Figure PBIB3559E. Text in the figure: Holder; Protector; Zirconia element.]

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-275] DTC P0133, P0153 A/F SENSOR 1 › Component Description (continued) — 2007 350Z service manual, Engine Control System

[Figure PBIB3354E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 4500; 4000; 3500; (mV); 3000; Output voltage; 2500; 2000; 1500; 1000; 500; Air fuel ratio.]

# [EC-275] DTC P0133, P0153 A/F SENSOR 1 › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| A/F SEN1 (B1) A/F SEN1 (B2) | • Engine: After warming up | Maintaining engine speed at 2,000 rpm | Fluctuates around 2.2V |

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-275] DTC P0133, P0153 A/F SENSOR 1 › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

To judge the malfunction of A/F sensor 1, this diagnosis measures response time of the A/F signal computed by ECM from the A/F sensor 1 signal. The time is compensated by engine operating (speed and load), fuel feedback control constant, and the A/F sensor 1 temperature index. Judgment is based on whether the compensated time (the A/F signal cycling time index) is inordinately long or not.

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible Cause |
|---|---|---|---|
| P0133 0133 (Bank 1) | Air fuel ratio (A/F) sensor 1 circuit slow response | • The response of the A/F signal computed by ECM from A/F sensor 1 signal takes more than the specified time. | • Harness or connectors (The A/F sensor 1 circuit is open or shorted.) • Air fuel ratio (A/F) sensor 1 • Air fuel ratio (A/F) sensor 1 heater • Fuel pressure • Fuel injector • Intake air leaks • Exhaust gas leaks • PCV valve • Mass |

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-275] DTC P0133, P0153 A/F SENSOR 1 › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible Cause |
|---|---|---|---|
| P0133 0133 (Bank 1) | Air fuel ratio (A/F) sensor 1 circuit slow response | • The response of the A/F signal computed by ECM from A/F sensor 1 signal takes more than the specified time. | air flow sensor |

# [EC-275] DTC P0133, P0153 A/F SENSOR 1 › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible Cause |
|---|---|---|---|
| P0153 0153 (Bank 2) | Air fuel ratio (A/F) sensor 1 circuit slow response | • The response of the A/F signal computed by ECM from A/F sensor 1 signal takes more than the specified time. | • Harness or connectors (The A/F sensor 1 circuit is open or shorted.) • Air fuel ratio (A/F) sensor 1 • Air fuel ratio (A/F) sensor 1 heater • Fuel pressure • Fuel injector • Intake air leaks • Exhaust gas leaks • PCV valve • Mass |

# [EC-275] DTC P0133, P0153 A/F SENSOR 1 › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible Cause |
|---|---|---|---|
| P0153 0153 (Bank 2) | Air fuel ratio (A/F) sensor 1 circuit slow response | • The response of the A/F signal computed by ECM from A/F sensor 1 signal takes more than the specified time. | air flow sensor |

# [EC-276] DTC P0133, P0153 A/F SENSOR 1 › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 11V at idle.**
**WITH CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Start engine and keep the engine speed between 3,500 and 4,000 rpm for at least 1minute under no load.
4. Let engine idle for 1 minute.
5. Select “A/F SEN1(B1) P1278/P1279” (for DTC P0133) or “A/F SEN1(B2) P1288/P1289” (for DTC P0153) of “A/F SEN1” in “DTC WORK SUPPORT” mode with CONSULT-III.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

(NOT THE END: step 6 and the rest are on [EC-276]. Search for them before giving this procedure.)

# [EC-276] DTC P0133, P0153 A/F SENSOR 1 › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 5 come before this, on [EC-276].)

6. Touch “START”. If “COMPLETED” appears on CONSULT-III screen, go to step 10. If “COMPLETED” does not appear on CONSULT-III screen, go to the following step.
7. After perform the following procedure, “TESTING” will be displayed on the CONSULT-III screen.
a. Increase the engine speed up to 4,000 to 5,000 rpm and keep it for 10 seconds.
b. Fully release accelerator pedal and then let engine idle for about 10 seconds.
    **If “TESTING” is not displayed after 10 seconds, refer to EC-132, "TROUBLE DIAGNOSIS - SPECIFI- CATION VALUE" .**
8. Wait for about 20 seconds at idle at under the condition that “TESTING” is displayed on the CONSULT-III screen.
9. Make sure that “TESTING” changes to “COMPLETED”.
    **If “TESTING” changed to “OUT OF CONDITION”, refer to EC-132, "TROUBLE DIAGNOSIS - SPECI- FICATION VALUE" .**

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

(NOT THE END: step 10 and the rest are on [EC-276]. Search for them before giving this procedure.)

# [EC-276] DTC P0133, P0153 A/F SENSOR 1 › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 9 come before this, on [EC-276].)

10. Make sure that “OK” is displayed after touching “SELF-DIAG RESULT”. If “NG” is displayed, go to EC-281, "Diagnostic Procedure" .
**WITH GST**
1. Start engine and warm it up to normal operating temperature.
2. Select Service $01 with GST.
3. Calculate the total value of “Short term fuel trim” and “Long term fuel trim” indications. Make sure that the total percentage should be within ±15%. If OK, go to the following step. If NG, check the following.
    • Intake air leaks
    • Exhaust gas leaks
    • Incorrect fuel pressure
    • Lack of fuel
    • Fuel injector
    • Incorrect PCV hose connection
    • PCV valve
    • Mass air flow sensor
4. Turn ignition switch OFF and wait at least 10 seconds.
5. Start engine and keep the engine speed between 3,500 and 4,000 rpm for at least 1minute under no load.
6. Let engine idle for 1 minute.
7. Increase the engine speed up to 4,000 to 5,000 rpm and keep it for 10 seconds.
8. Fully release accelerator pedal and then let engine idle for about 1 minute.
9. Select Service $07 with GST. If 1st trip DTC is detected, go to EC-281, "Diagnostic Procedure" .

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-277] DTC P0133, P0153 A/F SENSOR 1 › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1632E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-AF1B1-01; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; 15A; POWER; DISTRIBUTION; REFER TO PG-POWER.; 85; MODULE ENGINE; ROOM); : DETECTABLE LINE FOR DTC; 24; E7; : NON-DETECTABLE LINE FOR DTC; B/W; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; *1; B/W :; E12; R/W; F3; TO EC-AF1HB2; R/L; AIR FUEL; RATIO (A/F); SENSOR 1; (BANK 1); F49; W/R; B/P; TO EC-MAIN; F103; F151; B113; 57; 61; AFH1; AF+1; AF-1;

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-277] DTC P0133, P0153 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1632E, text continued: ECM; F110; F111; F152; E17; E43; B102; 23; 22; 21; 20; 19; 18; 17; H.S.; 32; 31; 30; 29; 28; 27; 26; 25; GY; 13; 33; 37; 41; 45; 49; 53; 65; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46; 50;
[Wiring diagram TBWT1632E, text continued: 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88;
[Wiring diagram TBWT1632E, text continued: 92; 96; BR.]

# [EC-278] DTC P0133, P0153 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 1 | W/R | A/F sensor 1 heater (bank 1) | [Engine is running] • Warm-up condition • Idle speed (More than 140 seconds after starting engine) | [Figure PBIB3538E] 2.9 - 8.8V★ |
| 57 | L | A/F sensor 1 (bank 1) | [Ignition switch: ON] | 2.2V |

# [EC-278] DTC P0133, P0153 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 61 | R | A/F sensor 1 (bank 1) | [Ignition switch: ON] • Warm-up condition • Engine speed: 2,000 rpm | 1.8V Output voltage varies with air fuel ratio. |

[Figure PBIB3538E. Text in the figure: 50mSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-279] DTC P0133, P0153 A/F SENSOR 1 › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1633E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-AF1B2-01; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; 15A; POWER; DISTRIBUTION; REFER TO PG-POWER.; 85; MODULE ENGINE; ROOM); : DETECTABLE LINE FOR DTC; 24; E7; : NON-DETECTABLE LINE FOR DTC; B/W; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; *1; E12; B/W :; R/W; F3; AIR FUEL; RATIO (A/F); (BANK 2); SENSOR 1; F64; GY/L; PU; LG; B/P; TO EC-MAIN; F103; F151; B113; 65; 66; AFH2; AF+2; AF-2;

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-279] DTC P0133, P0153 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1633E, text continued: ECM; F110; F111; F152; E17; E43; B102; 23; 22; 21; 20; 19; 18; 17; H.S.; 32; 31; 30; 29; 28; 27; 26; 25; GY; 13; 33; 37; 41; 45; 49; 53; 57; 61; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46;
[Wiring diagram TBWT1633E, text continued: 50; 54; 58; 62; 70; 74; 78; 82; 86; 90; 94; 11; 15; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88;
[Wiring diagram TBWT1633E, text continued: 92; 96; BR.]

# [EC-280] DTC P0133, P0153 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 5 | GY/L | A/F sensor 1 heater (bank 2) | [Engine is running] • Warm-up condition • Idle speed (More than 140 seconds after starting engine) | [Figure PBIB3538E] 2.9 - 8.8★ |
| 65 | PU | A/F sensor 1 (bank 2) | [Ignition switch: ON] | 2.2V |

# [EC-280] DTC P0133, P0153 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 66 | LG | A/F sensor 1 (bank 2) | [Ignition switch: ON] • Warm-up condition • Engine speed: 2,000 rpm | 1.8V Output voltage varies with air fuel ratio. |

[Figure PBIB3538E. Text in the figure: 50mSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)
