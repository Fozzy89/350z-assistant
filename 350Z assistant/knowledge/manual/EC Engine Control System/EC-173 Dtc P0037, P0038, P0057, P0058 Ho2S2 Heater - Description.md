# [EC-173 to EC-181] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER — Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-173 to EC-181 (EC.pdf pages 173–181), parts group 226A0, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0037, P0038, P0057, P0058 HO2S2 HEATER”.

In this file: Description (EC-173); CONSULT-III Reference Value in Data Monitor Mode (EC-173); On Board Diagnosis Logic (EC-173); DTC Confirmation Procedure (EC-174); Wiring Diagram (EC-175); Diagnostic Procedure (EC-179).

# [EC-173] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Description › SYSTEM DESCRIPTION — 2007 350Z service manual, Engine Control System

| Sensor | Input signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Camshaft position sensor (PHASE) | Engine speed | Heated oxygen sensor 2 (HO2S2) heater control | Heated oxygen sensor 2 (HO2S2) heater |
| Crankshaft position sensor (POS) | Engine speed | Heated oxygen sensor 2 (HO2S2) heater control | Heated oxygen sensor 2 (HO2S2) heater |
| Engine coolant temperature sensor | Engine coolant temperature | Heated oxygen sensor 2 (HO2S2) heater control | Heated oxygen sensor 2 (HO2S2) heater |
| Mass air flow sensor | Amount of intake air | Heated oxygen sensor 2 (HO2S2) heater control | Heated oxygen sensor 2 (HO2S2) heater |

The ECM performs ON/OFF control of the heated oxygen sensor 2 (HO2S2) heater corresponding to the engine speed, amount of intake air and engine coolant temperature.

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-173] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Description › OPERATION — 2007 350Z service manual, Engine Control System

| Engine speed rpm | Heated oxygen sensor 2 heater |
|---|---|
| Above 3,600 | OFF |
| Below 3,600 rpm after the following conditions are met. • Engine: After warming up • Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load | ON |

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-173] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| HO2S2 HTR (B1) HO2S2 HTR (B2) | • Engine speed: Below 3,600 rpm after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load | ON |
| HO2S2 HTR (B1) HO2S2 HTR (B2) | • Engine speed: Above 3,600 rpm | OFF |

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-173] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0037 0037 (Bank 1) | HO2S2 heater control circuit low | The current amperage in the HO2S2 heater circuit is out of the normal range. (An excessively low voltage signal is sent to ECM through the HO2S2 heater.) | • Harness or connectors (The HO2S2 heater circuit is open or shorted.) • HO2S2 heater |
| P0057 0057 (Bank 2) | HO2S2 heater control circuit low | The current amperage in the HO2S2 heater circuit is out of the normal range. (An excessively low voltage signal is sent to ECM through the HO2S2 heater.) | • Harness or connectors (The HO2S2 heater circuit is open or shorted.) • HO2S2 heater |

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-173] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0038 0038 (Bank 1) | HO2S2 heater control circuit high | The current amperage in the HO2S2 heater circuit is out of the normal range. (An excessively high voltage signal is sent to ECM through the HO2S2 heater.) | • Harness or connectors (The HO2S2 heater circuit is shorted.) • HO2S2 heater |
| P0058 0058 (Bank 2) | HO2S2 heater control circuit high | The current amperage in the HO2S2 heater circuit is out of the normal range. (An excessively high voltage signal is sent to ECM through the HO2S2 heater.) | • Harness or connectors (The HO2S2 heater circuit is shorted.) • HO2S2 heater |

# [EC-174] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is between 11V and 16V at idle.**
**WITH CONSULT-III**
1. Start engine and warm it up to the normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Start the engine and keep the engine speed between 3,500 rpm and 4,000 rpm for at least 1 minute under no load.
4. Let engine idle for 1 minute.
5. Check 1st trip DTC.
6. If 1st trip DTC is detected, go to EC-179, "Diagnostic Procedure" .

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-174] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSUT-III” above.

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-175] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1619E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-O2H2B1-01; IGNITION SWITCH; : DETECTABLE LINE FOR DTC; ON OR START; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; POWER; REFER TO PG-POWER.; 15A; 85; DISTRIBUTION; MODULE; ENGINE ROOM); 24; E7; B/W; E12; F3; R/B; TO EC-O2H2B2; HEATED OXYGEN; SENSOR 2; (BANK 1); F45; W/R; G/B; ■G; TO EC-ECTS; 84; 17; O2SR1; 76; GNDA; O2HR1; ECM; F110; F111; 23; 22; 21; 20; 19; 18; 32;

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-175] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1619E, text continued: 31; 30; 29; 28; 27; 26; 25; GY; H.S.; 13; 33; 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15;
[Wiring diagram TBWT1619E, text continued: 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 80; 88; 92; 96; BR.]

# [EC-176] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 17 | P | Heated oxygen sensor 2 heater (bank 1) | [Engine is running] • Engine speed: Below 3,600 rpm after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load. | [Figure PBIB3545E] 0 - 14V★ |

# [EC-176] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 17 | P | Heated oxygen sensor 2 heater (bank 1) | [Ignition switch: ON] • Engine stopped [Engine is running] • Engine speed: Above 3,600 rpm | BATTERY VOLTAGE (11 - 14V) |
| 76 | W/R | Heated oxygen sensor 2 (bank 1) | [Engine is running] • Revving engine from idle to 3,000 rpm quickly after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load. | 0 - 1.0V |

# [EC-176] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 84 | G | Sensor ground (Heated oxygen sensor 2, Engine coolant temperature sensor, Engine oil temperature sensor) | [Engine is running] • Warm-up condition • Idle speed | 0V |

[Figure PBIB3545E. Text in the figure: 50mSec/div; 5V/div.]

# [EC-177] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1620E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-O2H2B2-01; IGNITION SWITCH; : DETECTABLE LINE FOR DTC; ON OR START; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; POWER; REFER TO PG-POWER.; 15A; 85; DISTRIBUTION; MODULE; ENGINE ROOM); 24; E7; B/W; E12; F3; R/B; HEATED OXYGEN; SENSOR 2; (BANK 2); F46; PU/W; R/Y; G/R; ■G; TO EC-ECTS; 33; 80; 84; O2HR2; O2SR2; GNDA; ECM; F110; F111; 23; 22; 21; 20; 19; 18; 17;

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-177] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1620E, text continued: 32; 31; 30; 29; 28; 27; 26; 25; GY; H.S.; 13; 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15;
[Wiring diagram TBWT1620E, text continued: 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 88; 92; 96; BR.]

# [EC-178] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 33 | PU/W | Heated oxygen sensor 2 heater (bank 2) | [Engine is running] • Engine speed: Below 3,600 rpm after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load. | [Figure PBIB3545E] 0 - 14V★ |

# [EC-178] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 33 | PU/W | Heated oxygen sensor 2 heater (bank 2) | [Ignition switch: ON] • Engine stopped [Engine is running] • Engine speed: Above 3,600 rpm | BATTERY VOLTAGE (11 - 14V) |

# [EC-178] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 80 | R/Y | Heated oxygen sensor 2 (bank 2) | [Engine is running] • Revving engine from idle to 3,000 rpm quickly after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load. | 0 - 1.0V |
| 84 | G | Sensor ground Heated oxygen sensor 2, Engine coolant temperature sensor, Engine oil temperature sensor) | [Engine is running] • Warm-up condition • Idle speed | 0V |

[Figure PBIB3545E. Text in the figure: 50mSec/div; 5V/div.]

# [EC-179] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection" .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection" .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-180] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Diagnostic Procedure › 2. CHECK HO2S2 POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect heated oxygen sensor 2 harness connector.
[Figure PBIB3502E.]
  1. Heated oxygen sensor 2 (bank 2)    2. Heated oxygen sensor 2 (bank 2)    3. Heated oxygen sensor 2 (bank 1)
          harness connector
  4. Heated oxygen sensor 2 (bank 1) harness connector
        Vehicle front
      [white arrow]:
2. Turn ignition switch ON.
3. Check voltage between HO2S2 terminal 2 and ground with CONSULT-III or tester.
[Figure MBIB0186E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-180] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Diagnostic Procedure › 3. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E12, F3
• 15A fuse
• Harness for open or short between heated oxygen sensor 2 and fuse
        >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-181] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Diagnostic Procedure › 4. CHECK HO2S2 HEATER OUTPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal and HO2S2 terminal as follows. Refer to Wiring Diagram.

| DTC | Terminals |  | Bank |
|---|---|---|---|
| DTC | ECM | Sensor | Bank |
| P0037, P0038 | 17 | 3 | 1 |
| P0057, P0058 | 33 | 3 | 2 |

        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 5.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-181] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Diagnostic Procedure › 5. CHECK HEATED OXYGEN SENSOR 2 HEATER — 2007 350Z service manual, Engine Control System

Refer to EC-181, "Component Inspection" . OK or NG
  OK    >> GO TO 6.
  NG    >> Replace malfunctioning heated oxygen sensor 2.

Everyday words: O2 sensor test, downstream oxygen sensor.

# [EC-181] DTC P0037, P0038, P0057, P0058 HO2S2 HEATER › Diagnostic Procedure › 6. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

Everyday words: O2 sensor test, downstream oxygen sensor.
