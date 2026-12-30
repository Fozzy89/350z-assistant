# [EC-248 to EC-253] DTC P0130, P0150 A/F SENSOR 1 — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-248 to EC-253 (EC.pdf pages 248–253), parts group 22693, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0130, P0150 A/F SENSOR 1”.

In this file: Component Description (EC-248); CONSULT-III Reference Value in Data Monitor Mode (EC-248); On Board Diagnosis Logic (EC-248); DTC Confirmation Procedure (EC-248); Overall Function Check (EC-249); Wiring Diagram (EC-250).

# [EC-248] DTC P0130, P0150 A/F SENSOR 1 › Component Description — 2007 350Z service manual, Engine Control System

The air fuel ratio (A/F) sensor 1 is a planar one-cell limit current sensor. The sensor element of the A/F sensor 1 is composed an electrode layer, which transports ions. It has a heater in the element. The sensor is capable of precise measurement  = 1, but also in theλ lean and rich range. Together with its control electronics, the sensor outputs a clear, continuous signal throughout a wide  range.λ The exhaust gas components diffuse through the diffusion layer at the sensor cell. An electrode layer is applied voltage, and this current relative oxygen density in lean. Also this current relative hydrocarbon density in rich. Therefore, the A/F sensor 1 is able to indicate air fuel ratio by this electrode layer of current. In addition, a heater is integrated in the sensor to ensure the required operating temperature of about 800°C (1,472°F).
[Figure PBIB3559E. Text in the figure: Holder; Protector; Zirconia element.]

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-248] DTC P0130, P0150 A/F SENSOR 1 › Component Description (continued) — 2007 350Z service manual, Engine Control System

[Figure PBIB3354E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 4500; 4000; 3500; (mV); 3000; Output voltage; 2500; 2000; 1500; 1000; 500; Air fuel ratio.]

# [EC-248] DTC P0130, P0150 A/F SENSOR 1 › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| A/F SEN1 (B1) A/F SEN1 (B2) | • Engine: After warming up | Maintaining engine speed at 2,000 rpm | Fluctuates around 2.2V |

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-248] DTC P0130, P0150 A/F SENSOR 1 › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

To judge the malfunction, the diagnosis checks that the A/F signal computed by ECM from the A/F sensor 1 signal fluctuates according to fuel feedback control.

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible Cause |
|---|---|---|---|
| P0130 0130 (Bank 1) | Air fuel ratio (A/F) sensor 1 circuit | • The A/F signal computed by ECM from the A/ F sensor 1 signal is constantly in the range other than approx. 2.2V. | • Harness or connectors (The A/F sensor 1 circuit is open or shorted.) • Air fuel ratio (A/F) sensor 1 |
| P0150 0150 (Bank 2) | Air fuel ratio (A/F) sensor 1 circuit | • The A/F signal computed by ECM from the A/ F sensor 1 signal is constantly approx. 2.2V. | • Harness or connectors (The A/F sensor 1 circuit is open or shorted.) • Air fuel ratio (A/F) sensor 1 |

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-248] DTC P0130, P0150 A/F SENSOR 1 › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**Perform PROCEDURE FOR MALFUNCTION A first. If the DTC cannot be confirmed, perform PROCEDURE FOR MALFUNCTION B.**
**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 11V at idle.**

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-248] DTC P0130, P0150 A/F SENSOR 1 › DTC Confirmation Procedure › PROCEDURE FOR MALFUNCTION A › With CONSULT-III — 2007 350Z service manual, Engine Control System

1. Start engine and warm it up to normal operating temperature.
2. Let engine idle for 2 minutes.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

(NOT THE END: step 3 and the rest are on [EC-249]. Search for them before giving this procedure.)

# [EC-249] DTC P0130, P0150 A/F SENSOR 1 › DTC Confirmation Procedure › PROCEDURE FOR MALFUNCTION A › With CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 2 come before this, on [EC-248].)

3. Check 1st trip DTC.
4. If 1st trip DTC is detected, go to EC-254, "Diagnostic Procedure" .
**With GST**
Follow the procedure “With CONSULT-III” above.
**PROCEDURE FOR MALFUNCTION B**
**CAUTION:**
**Always drive vehicle at a safe speed.**
**With CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Select “A/F SEN1 (B1)” or “A/F SEN1 (B2)” in “DATA MONITOR” mode with CONSULT-III.
3. Check “A/F SEN1 (B1)” or “A/F SEN1 (B2)” indication. If the indication is constantly approx. 1.5V and does not fluctuates, go to EC-254, "Diagnostic Procedure" . If the indication fluctuates around 1.5V, go to next step.

(NOT THE END: step 4 and the rest are on [EC-249]. Search for them before giving this procedure.)

# [EC-249] DTC P0130, P0150 A/F SENSOR 1 › DTC Confirmation Procedure › PROCEDURE FOR MALFUNCTION B › With CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 3 come before this, on [EC-249].)

4. Select “A/F SEN1 (B1) P1276” (for DTC P0130) or “A/F SEN1 (B2) P1286” (for DTC P0150) of “A/F SEN1” in “DTC WORK SUPPORT” mode with CONSULT-III.
5. Touch “START”.
6. When the following conditions are met, “TESTING” will be displayed on the CONSULT-III screen.

|  |  |
|---|---|
| ENG SPEED | 1,100 - 3,200 rpm |
| VHCL SPEED SE | More than 64 km/h (40 MPH) |
| B/FUEL SCHDL | 1.0 - 8.0 msec |
| Shift lever | D position (A/T) 5th position (M/T) |

    **If “TESTING” is not displayed after 20 seconds, retry from step 2.**
7. Release accelerator pedal fully.
    **NOTE:**
    Never apply brake during releasing the accelerator pedal.
8. Make sure that “TESTING” changes to “COMPLETED”.
    **If “TESTING” changed to “OUT OF CONDITION”, retry from step 6.**
9. Make sure that “OK” is displayed after touching “SELF-DIAG RESULT”. If “NG” is displayed, go to EC-254, "Diagnostic Procedure" .

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-249] DTC P0130, P0150 A/F SENSOR 1 › Overall Function Check — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall function of the A/F sensor 1 circuit. During this check, a 1st trip DTC might not be confirmed.
**WITH GST**
1. Start engine and warm it up to normal operating temperature.
2. Drive the vehicle at a speed of 80 km/h (50 MPH) for a few minutes in the suitable gear position.
3. Set shift lever to D position (A/T) or 5th position (M/T), then release the accelerator pedal fully until the vehicle speed decreases to 50 km/h (30 MPH).
    **NOTE:**
    Never apply brake during releasing the accelerator pedal.
4. Repeat steps 2 and 3 for five times.
5. Stop the vehicle and turn ignition switch OFF.
6. Wait at least 10 seconds and restart engine.
7. Repeat steps 2 and 3 for five times.
8. Stop the vehicle and connect GST to the vehicle.
9. Make sure that no 1st trip DTC is displayed. If the 1st trip DTC is displayed, go to EC-254, "Diagnostic Procedure" .

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-250] DTC P0130, P0150 A/F SENSOR 1 › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1632E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-AF1B1-01; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; 15A; POWER; DISTRIBUTION; REFER TO PG-POWER.; 85; MODULE ENGINE; ROOM); : DETECTABLE LINE FOR DTC; 24; E7; : NON-DETECTABLE LINE FOR DTC; B/W; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; *1; B/W :; E12; R/W; F3; TO EC-AF1HB2; R/L; AIR FUEL; RATIO (A/F); SENSOR 1; (BANK 1); F49; W/R; B/P; TO EC-MAIN; F103; F151; B113; 57; 61; AFH1; AF+1; AF-1;

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-250] DTC P0130, P0150 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1632E, text continued: ECM; F110; F111; F152; E17; E43; B102; 23; 22; 21; 20; 19; 18; 17; H.S.; 32; 31; 30; 29; 28; 27; 26; 25; GY; 13; 33; 37; 41; 45; 49; 53; 65; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46; 50;
[Wiring diagram TBWT1632E, text continued: 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88;
[Wiring diagram TBWT1632E, text continued: 92; 96; BR.]

# [EC-251] DTC P0130, P0150 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 1 | W/R | A/F sensor 1 heater (bank 1) | [Engine is running] • Warm-up condition • Idle speed (More than 140 seconds after starting engine) | [Figure PBIB3538E] 2.9 - 8.8V★ |
| 57 | L | A/F sensor 1 (bank 1) | [Ignition switch: ON] | 2.2V |

# [EC-251] DTC P0130, P0150 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 61 | R | A/F sensor 1 (bank 1) | [Ignition switch: ON] • Warm-up condition • Engine speed: 2,000 rpm | 1.8V Output voltage varies with air fuel ratio. |

[Figure PBIB3538E. Text in the figure: 50mSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-252] DTC P0130, P0150 A/F SENSOR 1 › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1633E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-AF1B2-01; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; 15A; POWER; DISTRIBUTION; REFER TO PG-POWER.; 85; MODULE ENGINE; ROOM); : DETECTABLE LINE FOR DTC; 24; E7; : NON-DETECTABLE LINE FOR DTC; B/W; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; *1; E12; B/W :; R/W; F3; AIR FUEL; RATIO (A/F); (BANK 2); SENSOR 1; F64; GY/L; PU; LG; B/P; TO EC-MAIN; F103; F151; B113; 65; 66; AFH2; AF+2; AF-2;

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-252] DTC P0130, P0150 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1633E, text continued: ECM; F110; F111; F152; E17; E43; B102; 23; 22; 21; 20; 19; 18; 17; H.S.; 32; 31; 30; 29; 28; 27; 26; 25; GY; 13; 33; 37; 41; 45; 49; 53; 57; 61; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46;
[Wiring diagram TBWT1633E, text continued: 50; 54; 58; 62; 70; 74; 78; 82; 86; 90; 94; 11; 15; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88;
[Wiring diagram TBWT1633E, text continued: 92; 96; BR.]

# [EC-253] DTC P0130, P0150 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 5 | GY/L | A/F sensor 1 heater (bank 2) | [Engine is running] • Warm-up condition • Idle speed (More than 140 seconds after starting engine) | [Figure PBIB3538E] 2.9 - 8.8★ |
| 65 | PU | A/F sensor 1 (bank 2) | [Ignition switch: ON] | 2.2V |

# [EC-253] DTC P0130, P0150 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 66 | LG | A/F sensor 1 (bank 2) | [Ignition switch: ON] • Warm-up condition • Engine speed: 2,000 rpm | 1.8V Output voltage varies with air fuel ratio. |

[Figure PBIB3538E. Text in the figure: 50mSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)
