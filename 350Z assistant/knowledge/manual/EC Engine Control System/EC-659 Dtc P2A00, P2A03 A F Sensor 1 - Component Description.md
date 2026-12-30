# [EC-659 to EC-670] DTC P2A00, P2A03 A/F SENSOR 1 — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-659 to EC-670 (EC.pdf pages 659–670), parts group 22693, Revision: 2006 November. Part 1 of 2 of the topic “DTC P2A00, P2A03 A/F SENSOR 1”.

In this file: Component Description (EC-659); CONSULT-III Reference Value in Data Monitor Mode (EC-659); On Board Diagnosis Logic (EC-659); DTC Confirmation Procedure (EC-660); Wiring Diagram (EC-661); Diagnostic Procedure (EC-665).

# [EC-659] DTC P2A00, P2A03 A/F SENSOR 1 › Component Description — 2007 350Z service manual, Engine Control System

The air fuel ratio (A/F) sensor 1 is a planar one-cell limit current sensor. The sensor element of the A/F sensor 1 is composed an electrode layer, which transports ions. It has a heater in the element. The sensor is capable of precise measurement  = 1, but also in theλ lean and rich range. Together with its control electronics, the sensor outputs a clear, continuous signal throughout a wide  range.λ The exhaust gas components diffuse through the diffusion layer at the sensor cell. An electrode layer is applied voltage, and this current relative oxygen density in lean. Also this current relative hydrocarbon density in rich. Therefore, the A/F sensor 1 is able to indicate air fuel ratio by this electrode layer of current. In addition, a heater is integrated in the sensor to ensure the required operating temperature of about 800°C (1,472°F).
[Figure PBIB3559E. Text in the figure: Holder; Protector; Zirconia element.]

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-659] DTC P2A00, P2A03 A/F SENSOR 1 › Component Description (continued) — 2007 350Z service manual, Engine Control System

[Figure PBIB3354E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: 4500; 4000; 3500; (mV); 3000; Output voltage; 2500; 2000; 1500; 1000; 500; Air fuel ratio.]

# [EC-659] DTC P2A00, P2A03 A/F SENSOR 1 › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| A/F SEN1 (B1) A/F SEN1 (B2) | • Engine: After warming up | Maintaining engine speed at 2,000 rpm | Fluctuates around 2.2V |

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-659] DTC P2A00, P2A03 A/F SENSOR 1 › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

To judge the malfunction, the A/F signal computed by ECM from the A/F sensor 1 signal is monitored not to be shifted to LEAN side or RICH side.

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible Cause |
|---|---|---|---|
| P2A00 2A00 (Bank 1) | Air fuel ratio (A/F) sensor 1 circuit range/performance | • The output voltage computed by ECM from the A/F sensor 1 signal is shifted to the lean side for a specified period. • The output voltage computed by ECM from the A/F sensor 1 signal is shifted to the rich side for a specified period. | • Air fuel ratio (A/F) sensor 1 • Air fuel ratio (A/F) sensor 1 heater • Fuel pressure • Fuel injector • Intake air leaks |

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-659] DTC P2A00, P2A03 A/F SENSOR 1 › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible Cause |
|---|---|---|---|
| P2A03 2A03 (Bank 2) | Air fuel ratio (A/F) sensor 1 circuit range/performance | • The output voltage computed by ECM from the A/F sensor 1 signal is shifted to the lean side for a specified period. • The output voltage computed by ECM from the A/F sensor 1 signal is shifted to the rich side for a specified period. | • Air fuel ratio (A/F) sensor 1 • Air fuel ratio (A/F) sensor 1 heater • Fuel pressure • Fuel injector • Intake air leaks |

# [EC-660] DTC P2A00, P2A03 A/F SENSOR 1 › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 11V at idle.**
**WITH CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Turn ignition switch ON and select “SELF-LEARNING CONT” in “WORK SUPPORT” mode with CON- SULT-III.
4. Clear the self-learning coefficient by touching “CLEAR”.
5. Turn ignition switch OFF and wait at least 10 seconds.
6. Start engine and keep the engine speed between 3,500 and 4,000 rpm for 1 minute under no load.
7. Let engine idle for 1 minute.
8. Keep engine speed between 2,500 and 3,000 rpm for 20 minutes.
9. Check 1st trip DTC.
10. If 1st trip DTC is detected, go to EC-665, "Diagnostic Procedure" .

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-660] DTC P2A00, P2A03 A/F SENSOR 1 › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Disconnect mass air flow sensor (bank 1) harness connector.
[Figure PBIB3501E.]
  1. Mass air flow sensor (with intake air 2. Mass air flow sensor (with intake air
      temperature sensor) (bank 1)    temperature sensor) (bank 2)
4. Start engine and let it idle for at least 5 seconds.
5. Stop engine and reconnect mass air flow sensor (bank 1) harness connector.
6. Select Service $03 with GST and make sure that DTC P0102 is detected.
7. Select Service $04 with GST and erase the DTC P0102.
8. Start engine and keep the engine speed between 3,500 and 4,000 rpm for 1 minute under no load.
9. Let engine idle for 1 minute.
10. Keep engine speed between 2,500 and 3,000 rpm for 20 minutes.
11. Select Service $07 with GST. If 1st trip DTC is detected, go to EC-665, "Diagnostic Procedure" .

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-661] DTC P2A00, P2A03 A/F SENSOR 1 › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1632E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-AF1B1-01; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; 15A; POWER; DISTRIBUTION; REFER TO PG-POWER.; 85; MODULE ENGINE; ROOM); : DETECTABLE LINE FOR DTC; 24; E7; : NON-DETECTABLE LINE FOR DTC; B/W; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; *1; B/W :; E12; R/W; F3; TO EC-AF1HB2; R/L; AIR FUEL; RATIO (A/F); SENSOR 1; (BANK 1); F49; W/R; B/P; TO EC-MAIN; F103; F151; B113; 57; 61; AFH1; AF+1; AF-1;

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-661] DTC P2A00, P2A03 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1632E, text continued: ECM; F110; F111; F152; E17; E43; B102; 23; 22; 21; 20; 19; 18; 17; H.S.; 32; 31; 30; 29; 28; 27; 26; 25; GY; 13; 33; 37; 41; 45; 49; 53; 65; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46; 50;
[Wiring diagram TBWT1632E, text continued: 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88;
[Wiring diagram TBWT1632E, text continued: 92; 96; BR.]

# [EC-662] DTC P2A00, P2A03 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 1 | W/R | A/F sensor 1 heater (bank 1) | [Engine is running] • Warm-up condition • Idle speed (More than 140 seconds after starting engine) | [Figure PBIB3538E] 2.9 - 8.8V★ |
| 57 | L | A/F sensor 1 (bank 1) | [Ignition switch: ON] | 2.2V |

# [EC-662] DTC P2A00, P2A03 A/F SENSOR 1 › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 61 | R | A/F sensor 1 (bank 1) | [Ignition switch: ON] • Warm-up condition • Engine speed: 2,000 rpm | 1.8V Output voltage varies with air fuel ratio. |

[Figure PBIB3538E. Text in the figure: 50mSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-663] DTC P2A00, P2A03 A/F SENSOR 1 › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1633E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-AF1B2-01; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; 15A; POWER; DISTRIBUTION; REFER TO PG-POWER.; 85; MODULE ENGINE; ROOM); : DETECTABLE LINE FOR DTC; 24; E7; : NON-DETECTABLE LINE FOR DTC; B/W; NT; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; NAVIGATION SYSTEM AND TELEPHONE; *1; E12; B/W :; R/W; F3; AIR FUEL; RATIO (A/F); (BANK 2); SENSOR 1; F64; GY/L; PU; LG; B/P; TO EC-MAIN; F103; F151; B113; 65; 66; AFH2; AF+2; AF-2;

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-663] DTC P2A00, P2A03 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1633E, text continued: ECM; F110; F111; F152; E17; E43; B102; 23; 22; 21; 20; 19; 18; 17; H.S.; 32; 31; 30; 29; 28; 27; 26; 25; GY; 13; 33; 37; 41; 45; 49; 53; 57; 61; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46;
[Wiring diagram TBWT1633E, text continued: 50; 54; 58; 62; 70; 74; 78; 82; 86; 90; 94; 11; 15; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88;
[Wiring diagram TBWT1633E, text continued: 92; 96; BR.]

# [EC-664] DTC P2A00, P2A03 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 5 | GY/L | A/F sensor 1 heater (bank 2) | [Engine is running] • Warm-up condition • Idle speed (More than 140 seconds after starting engine) | [Figure PBIB3538E] 2.9 - 8.8★ |
| 65 | PU | A/F sensor 1 (bank 2) | [Ignition switch: ON] | 2.2V |

# [EC-664] DTC P2A00, P2A03 A/F SENSOR 1 › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 66 | LG | A/F sensor 1 (bank 2) | [Ignition switch: ON] • Warm-up condition • Engine speed: 2,000 rpm | 1.8V Output voltage varies with air fuel ratio. |

[Figure PBIB3538E. Text in the figure: 50mSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-665] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"  .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"  .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-666] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 2. RETIGHTEN AIR FUEL RATIO SENSOR 1 — 2007 350Z service manual, Engine Control System

1. Loosen and retighten the air fuel ratio (A/F) sensor 1.
[Figure PBIB3517E.]
  1. A/F sensor 1 (bank1)    2. A/F sensor 1 (bank 2)
        Vehicle front
      [white arrow]:
        **Tightening torque: 50 N-m (5.1 kg-m, 37 ft-lb)**
        >> GO TO 3.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-666] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 3. CHECK FOR INTAKE AIR LEAK — 2007 350Z service manual, Engine Control System

1. Start engine and run it at idle.
2. Listen for an intake air leak after the mass air flow sensor.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-667] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 4. CLEAR THE SELF-LEARNING DATA — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Select “SELF-LEARNING CONT” in “WORK SUPPORT” mode with CONSULT-III.
3. Clear the self-learning control coefficient by touching “CLEAR”.
4. Run engine for at least 10 minutes at idle speed.
    **Is the 1st trip DTC P0171, P0172, P0174 or P0175 detected? Is it difficult to start engine?**
    **Without CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF.
3. Disconnect mass air flow sensor (bank 1) harness connector.
[Figure PBIB3501E.]
    1. Mass air flow sensor (with intake air 2. Mass air flow sensor (with intake air
        temperature sensor) (bank 1)    temperature sensor) (bank 2)
4. Restart engine and let it idle for at least 5 seconds.
5. Stop engine and reconnect mass air flow sensor (bank 1) harness connector.
6. Make sure DTC P0102 is displayed.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

(NOT THE END: step 7 and the rest are on [EC-667]. Search for them before giving this procedure.)

# [EC-667] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 4. CLEAR THE SELF-LEARNING DATA (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 6 come before this, on [EC-667].)

7. Erase the DTC memory. Refer to EC-61, "HOW TO ERASE EMISSION-RELATED DIAGNOSTIC INFOR- MATION" .
8. Make sure DTC P0000 is displayed.
9. Run engine for at least 10 minutes at idle speed.
    **Is the 1st trip DTC P0171, P0172, P0174 or P0175 detected? Is it difficult to start engine?**
Yes or No
  Yes    >> Perform trouble diagnosis for DTC P0171, P0174 or P0172, P0175. Refer to EC-324, "DTC
          P0171, P0174 FUEL INJECTION SYSTEM FUNCTION"  or EC-334, "DTC P0172, P0175 FUEL INJECTION SYSTEM FUNCTION" .
  No    >> GO TO 5.

# [EC-668] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 5. CHECK HARNESS CONNECTOR — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect A/F sensor 1 harness connector.
[Figure PBIB3516E.]
  1. A/F sensor 1 (bank 1) harness con- 2. A/F sensor 1 (bank 2) harness con-
        nector    nector
      [white arrow]: Vehicle front
3. Check harness connector for water.
        **Water should not exit.**
OK or NG
  OK    >> GO TO 6.
  NG    >> Repair or replace harness connector.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-668] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 6. CHECK A/F SENSOR 1 POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Check voltage between A/F sensor 1 terminal 4 and ground with CONSULT-III or tester.
[Figure PBIB3308E. Text in the figure: #幻酒; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 7.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-668] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 7. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E12, F3
• IPDM E/R harness connector E7
• 15A fuse
• Harness for open or short between A/F sensor 1 and fuse
        >> Repair or replace harness or connectors.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-669] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 8. CHECK A/F SENSOR 1 INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between the following terminals. Refer to Wiring Diagram.

|  | A/F sensor 1 terminal | ECM terminal |
|---|---|---|
| Bank1 | 1 | 57 |
| Bank1 | 2 | 61 |
| Bank 2 | 1 | 65 |
| Bank 2 | 2 | 66 |

        **Continuity should exist.**
4. Check harness continuity between the following terminals and ground. Refer to Wiring Diagram.

| Bank 1 |  | Bank 2 |  |
|---|---|---|---|
| A/F sensor 1 terminal | ECM terminal | A/F sensor 1 terminal | ECM terminal |
| 1 | 57 | 1 | 65 |
| 2 | 61 | 2 | 66 |

        **Continuity should not exist.**
5. Also check harness for short to power.
OK or NG
  OK    >> GO TO 9.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-669] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 9. CHECK AIR FUEL RATIO (A/F) SENSOR 1 HEATER — 2007 350Z service manual, Engine Control System

Refer to EC-172, "Component Inspection" . OK or NG
  OK    >> GO TO 10.
  NG    >> GO TO 11.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-669] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 10. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Perform EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> GO TO 11.
  NG    >> Repair or replace.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-669] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 11. REPLACE AIR FUEL RATIO (A/F) SENSOR 1 — 2007 350Z service manual, Engine Control System

Replace malfunctioning A/F sensor 1.
**CAUTION:**
• Discard any A/F sensor which has been dropped from a height of more than 0.5 m (19.7 in) onto a hard surface such as a concrete floor; use a new one.
• Before installing new A/F sensor, clean exhaust system threads using Oxygen Sensor Thread Cleaner tool J-43897-18 or J-43897-12 and approved anti-seize lubricant.
        >> GO TO 12.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-670] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 12. CONFIRM A/F ADJUSTMENT DATA — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Select “A/F ADJ-B1” and “A/F ADJ-B2” in “DATA MONITOR” mode with CONSULT-III.
3. Make sure that “0.000” is displayed on CONSULT-III screen.
OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 13.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-670] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 13. CLEAR THE SELF-LEARNING DATA. — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Select “SELF-LEARNING CONT” in “WORK SUPPORT” mode with CONSULT-III.
3. Clear the self-learning control coefficient by touching “CLEAR”.
    **Without CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF.
3. Disconnect mass air flow sensor (bank 1) harness connector.
[Figure PBIB3501E.]
  1. Mass air flow sensor (with intake air 2. Mass air flow sensor (with intake air
      temperature sensor) (bank 1)    temperature sensor) (bank 2)
4. Restart engine and let it idle for at least 5 seconds.
5. Stop engine and reconnect mass air flow sensor (bank 1) harness connector.
6. Make sure DTC P0102 is displayed.
7. Erase the DTC memory. Refer to EC-61, "HOW TO ERASE EMISSION-RELATED DIAGNOSTIC INFOR- MATION" .
8. Make sure DTC P0000 is displayed.
        >> GO TO 14.

Everyday words: upstream O2 sensor, wideband, air fuel sensor.

# [EC-670] DTC P2A00, P2A03 A/F SENSOR 1 › Diagnostic Procedure › 14. CONFIRM A/F ADJUSTMENT DATA — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF and then ON.
2. Select “A/F ADJ-B1” and “A/F ADJ-B2” in “DATA MONITOR” mode with CONSULT-III.
3. Make sure that “0.000” is displayed on CONSULT-III screen.
        **>> INSPECTION END**

Everyday words: upstream O2 sensor, wideband, air fuel sensor.
