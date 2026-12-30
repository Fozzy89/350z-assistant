# [EC-465 to EC-473] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-465 to EC-473 (EC.pdf pages 465–473), parts group 25085, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR”.

In this file: Component Description (EC-465); CONSULT-III Reference Value in Data Monitor Mode (EC-465); On Board Diagnosis Logic (EC-466); DTC Confirmation Procedure (EC-466); Wiring Diagram (EC-467); Diagnostic Procedure (EC-469).

# [EC-465] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The EVAP control system pressure sensor detects pressure in the purge line. The sensor output voltage to the ECM increases as pressure increases.
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]
[Figure PBIB1207E. Text in the figure: 4.5; Output voltage; 3.5; 2.5; 1.5; 0.5; 60.0; 106.7; (450, 17.72); (800.7, 31.52); Pressure kPa (mmHg, inHg); (Absolute pressure).]

# [EC-465] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| EVAP SYS PRES | • Ignition switch: ON | Approx. 1.8 - 4.8V |

# [EC-466] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0453 0453 | EVAP control system pressure sensor high input | An excessively high voltage from the sensor is sent to ECM. | • Harness or connectors (EVAP control system pressure sensor circuit is shorted.) [CKP sensor (POS) circuit is shorted.] [CMP sensor (PHASE) (bank 2) circuit is shorted.] [EVT control position sensor (bank 2) circuit is shorted.] (APP sensor 2 circuit is shorted.) (Refrigerant pressure sensor circuit is shorted.) • EVAP control system pressure sensor • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) (bank 2) • Exhaust valve timing control position sensor (bank 2) • Accelerator pedal position sensor • Refrigerant pressure sensor • EVAP canister vent control valve • EVAP canister • Rubber hose from EVAP canister vent control valve to vehicle frame |

# [EC-466] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Always perform test at a temperature of 5°C (41°F) or more.**
**WITH CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Turn ignition switch ON.
4. Select “DATA MONITOR” mode with CONSULT-III.
5. Make sure that “FUEL T/TEMP SE” is more than 0°C (32°F).
6. Start engine and wait at least 20 seconds.
7. Check 1st trip DTC.
8. If 1st trip DTC is detected, go to EC-469, "Diagnostic Procedure" .

# [EC-466] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

1. Start engine and warm it up to normal operating temperature.
2. Check that voltage between ECM terminal 106 (Fuel tank temperature sensor signal) and ground is less than 4.2V.
[Figure PBIB3574E. Text in the figure: H.S.; 106.]
3. Turn ignition switch OFF and wait at least 10 seconds.
4. Start engine and wait at least 20 seconds.
5. Select Service $07 with GST. If 1st trip DTC is detected, go to EC-469, "Diagnostic Procedure" .

# [EC-467] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1650E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-PRE/SE-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; EVAP CONTROL; SYSTEM; PRESSURE; SENSOR; T21; B/W; 25; T2; 26; 23; B44; GY; LG/R; B/P; R/B; TO EC-POS; TO EC-PHSB2,; B1; W/G; EVCSB2; 39J; M12; 38J; 37J; BR; LG; PU; TO EC-APPS2,; IG; APPS3; ORI; TO EC-RP/SEN; OR; 107; 102; 112; 46; 64; 103; 111; AVCC2-; FTPRS;

# [EC-467] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1650E, text continued: GNDA-; AVCC2; POS; APS2; PDPRES; ECM; M71; F110; F111; REFER TO THE FOLLOWING.; 10; 11; 12; 13; 14; 15; 16; JUNCTION (SMJ); -SUPER MULTIPLE; 17; 18; 19; 20; 21; 22; 24; 27; 28; 29; 30; 31; 32; 33; 37; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81;
[Wiring diagram TBWT1650E, text continued: 85; 89; 93; 970; 105; 109; 113; 117; 121; 125; 34; 38; 42; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 98; 106; 110; 114; 118; 122; 126; 35; 39; 43; 47; 51; 55; 59; 63; 67; 71; 75; 79; 83;

# [EC-467] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1650E, text continued: 87; 91; 95; 99; 115; 119; 123; 127; H.S.; 36; 40; 44; 48; 52; 56; 60; 68; 72; 76; 80; 84; 88; 92; 96; 100104; 108; 2116120; 124; 128.]

# [EC-468] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 46 | R/B | Sensor power supply [Crankshaft position sensor (POS)] | [Ignition switch: ON] | 5V |
| 64 | W/G | Sensor power supply [Camshaft position sensor (PHASE) (bank 2), Exhaust valve timing control position sensor (bank 2)] | [Ignition switch: ON] | 5V |
| 102 | LG | EVAP control system pressure sensor | [Ignition switch: ON] | 1.8 - 4.8V |
| 103 | G | Sensor power supply (Accelerator pedal position sensor 2) | [Ignition switch: ON] | 5V |

# [EC-468] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 107 | BR | Sensor power supply (EVAP control system pressure sensor) | [Ignition switch: ON] | 5V |
| 111 | OR | Sensor power supply (Refrigerant pressure sensor) | [Ignition switch: ON] | 5V |
| 112 | PU | Sensor ground (EVAP control system pressure sensor) | [Engine is running] • Warm-up condition • Idle speed | 0V |

# [EC-469] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

# [EC-470] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 2. CHECK CONNECTOR — 2007 350Z service manual, Engine Control System

1. Disconnect EVAP control system pressure sensor harness connector.
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]
2. Check sensor harness connector for water.
        **Water should not exist.**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace harness connector.

# [EC-470] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 3. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Check voltage between EVAP control system pressure sensor terminal 3 and ground with CONSULT-III or tester.
[Figure PBIB0138E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 10.
  NG    >> GO TO 4.

# [EC-470] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 4. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between EVAP control system pressure sensor terminal 3 and ECM terminal 107. Refer to Wiring Diagram.
        **Continuity should exist.**
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-470] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
1. Harness connectors T2, B44
2. Harness connectors B1, M12
3. Harness for open between ECM and EVAP control system pressure sensor.
        >> Repair open circuit.

# [EC-471] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 6.  CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR POWER SUPPLY CIRCUIT-III — 2007 350Z service manual, Engine Control System

Check harness for short to power and short to ground, between the following terminals.

| ECM terminal | Sensor terminal | Reference Wiring Diagram |
|---|---|---|
| 46 | CKP sensor (POS) terminal 1 | EC-388 |
| 64 | CMP sensor (PHASE) (bank 2) terminal 1 | EC-399 |
| 64 | EVT control position sensor (bank 2) terminal 1 | EC-532 |
| 103 | APP sensor terminal 4 | EC-643 |
| 107 | EVAP control system pressure sensor terminal 3 | EC-458 |
| 111 | Refrigerant pressure sensor 1 | EC-711 |

OK or NG
  OK    >> GO TO 7.
  NG    >> Repair short to ground or short to power in harness or connectors.

# [EC-471] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 7. CHECK COMPONENTS — 2007 350Z service manual, Engine Control System

Check the following.
• Crankshaft position sensor (POS) (Refer to EC-393, "Component Inspection" .)
• Camshaft position sensor (PHASE) (bank 2) (Refer to EC-405, "Component Inspection" .)
• Exhaust valve timing control position sensor (bank 2) (Refer to EC-539, "Component Inspection" .)
• Refrigerant pressure sensor (Refer to ATC-80, "COMPONENT INSPECTION" .
OK or NG
  OK    >> GO TO 8.
  NG    >> Replace malfunctioning component.

# [EC-471] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 8. CHECK APP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-648, "Component Inspection" . OK or NG
  OK    >> GO TO 20.
  NG    >> GO TO 9.

# [EC-471] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 9. REPLACE ACCELERATOR PEDAL ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace accelerator pedal assembly.
2. Perform EC-77, "Accelerator Pedal Released Position Learning" .
3. Perform EC-77, "Throttle Valve Closed Position Learning" .
4. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

# [EC-472] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 10. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between EVAP control system pressure sensor terminal 1 and ECM terminal 112. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 12.
  NG    >> GO TO 11.

# [EC-472] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 11. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors T2, B44
• Harness connectors B1, M12
• Harness for open or short between EVAP control system pressure sensor and ECM
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-472] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 12. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check harness continuity between ECM terminal 102 and EVAP control system pressure sensor terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 14.
  NG    >> GO TO 13.

# [EC-472] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 13. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors T2, B44
• Harness connectors B1, M12
• Harness for open or short between EVAP control system pressure sensor and ECM
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-472] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 14. CHECK RUBBER TUBE — 2007 350Z service manual, Engine Control System

1. Disconnect rubber tube connected to EVAP canister vent control valve.
2. Check the rubber tube for clogging, vent and kinked.
OK or NG
  OK    >> GO TO 15.
  NG    >> Clean the rubber tube using an air blower.

# [EC-473] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 15. CHECK EVAP CANISTER VENT CONTROL VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-442, "Component Inspection" . OK or NG
  OK    >> GO TO 16.
  NG    >> Replace EVAP canister vent control valve.

# [EC-473] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 16. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-474, "Component Inspection" . OK or NG
  OK    >> GO TO 17.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-473] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 17. CHECK IF EVAP CANISTER SATURATED WITH WATER — 2007 350Z service manual, Engine Control System

1. Remove EVAP canister with EVAP canister vent control valve and EVAP control system pressure sensor attached.
2. Does water drain from the EVAP canister?
[Figure PBIB1031E. Text in the figure: EVAP canister; ÈVAP canister; Water-; vent control valve.]
Yes or No
  Yes    >> GO TO 18.
  No    >> GO TO 20.

# [EC-473] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 18. CHECK EVAP CANISTER — 2007 350Z service manual, Engine Control System

Weigh the EVAP canister with the EVAP canister vent control valve and EVAP control system pressure sensor attached.
**The weight should be less than 2.2 kg (4.9 lb).**
OK or NG
  OK    >> GO TO 20.
  NG    >> GO TO 19.

# [EC-473] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 19. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• EVAP canister for damage
• EVAP hose between EVAP canister and vehicle frame for clogging or poor connection
        >> Repair hose or replace EVAP canister.

# [EC-473] DTC P0453 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 20. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
