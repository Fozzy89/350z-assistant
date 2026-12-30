# [EC-424 to EC-430] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-424 to EC-430 (EC.pdf pages 424–430), Revision: 2006 November.

In this file: On Board Diagnosis Logic (EC-424); DTC Confirmation Procedure (EC-424); Wiring Diagram (EC-425); Diagnostic Procedure (EC-427); Component Inspection (EC-430); Removal and Installation (EC-430).

# [EC-424] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0443 0443 | EVAP canister purge volume control solenoid valve | The canister purge flow is detected during the specified driving conditions, even when EVAP canister purge volume control solenoid valve is completely closed. | • EVAP control system pressure sensor • EVAP canister purge volume control solenoid valve (The valve is stuck open.) • EVAP canister vent control valve • EVAP canister • Hoses (Hoses are connected incorrectly or clogged.) |

# [EC-424] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Always perform test at a temperature of 5°C (41°F) or more.**
**WITH CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Turn ignition switch ON.
4. Select “PURG VOL CN/V P1444” of “EVAPORATIVE SYSTEM” in “DTC WORK SUPPORT” mode with CONSULT-III.
5. Touch “START”.
6. Start engine and let it idle until “TESTING” on CONSULT-III changes to “COMPLETED”. (It will take approximately 10 seconds.)
    **If “TESTING” is not displayed after 5 minutes, retry from step 2.**
7. Make sure that “OK” is displayed after touching “SELF-DIAG RESULTS”. If “NG” is displayed, refer to EC-427, "Diagnostic Procedure" .

# [EC-424] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Start engine and let it idle for at least 20 seconds.
4. Select Service $07 with GST.
5. If 1st trip DTC is detected, go to EC-427, "Diagnostic Procedure" .

# [EC-425] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1648E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-PGC/V-01; 1: DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; BATTERY; 15A; 77; IPDM E/R; (INTELLIGENT; POWER DISTRIBUTION; REFER TO PG-POWER.; MODULE ENGINE; ROOM); ECM; RELAY; E7; E9; 46; 18; BR/Y; E10; E108; 80G; F1; M15; IR; 4H; M72; F102; PURGE VOLUME; EVAP CANISTER; CONTROL; SOLENOID VALVE; F5; GY/R; 24; 125; SSOFF; VBR; EVAP; M71; F110; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 23;

# [EC-425] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1648E, text continued: 22; 21; 20; 19; 17; 52; 51; 50; 49; 48; 47; 45; 32; 31; 30; 29; 28; 27; 26; 25; GY; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; 13; 33; 37; 41; 109; 113; 117; 121; 10; 14; 34; 38; 42; 98; 102;
[Wiring diagram TBWT1648E, text continued: 106; 110; 114; 118; 122; 126; 11; 12; 16; 15; 35; 36; 39; 40; 44; 43; 99; 100104; 103; 108112116120; 107; 11115; 119; 124; 123; 127; 128.]

# [EC-426] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 21 | GY/R | EVAP canister purge volume control solenoid valve | [Engine is running] • Idle speed • Accelerator pedal: Not depressed even slightly, after engine starting. | [Figure PBIB3547E] BATTERY VOLTAGE (11 - 14V)★ |
| 21 | GY/R | EVAP canister purge volume control solenoid valve | [Engine is running] • Engine speed: About 2,000 rpm (More than 100 seconds after starting engine) | [Figure PBIB3548E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-426] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3547E. Text in the figure: 50mSec/div; 10V/div.]
[Figure PBIB3548E. Text in the figure: 50mSec/div; y my y y; 10V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-427] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 1. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE POWER SUPPLY CIR- — 2007 350Z service manual, Engine Control System

**CUIT**
1. Turn ignition switch OFF.
2. Disconnect EVAP canister purge volume control solenoid valve (2) harness connector.
[Figure PBIB3507E. Text in the figure: LLLLL; LLLL; FF.]
        1 : EVAP service port
3. Turn ignition switch ON.
4. Check voltage between EVAP canister purge volume control solenoid valve terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0148E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 2.

# [EC-427] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 2. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness connectors M72, F102
• Harness for open or short between EVAP canister purge volume control solenoid valve and IPDM E/R
• Harness for open or short between EVAP canister purge volume control solenoid valve and ECM
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-427] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 3. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE OUTPUT SIGNAL CIR- CUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal 21 and EVAP canister purge volume control solenoid valve terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-428] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 4. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR CONNECTOR — 2007 350Z service manual, Engine Control System

1. Disconnect EVAP control system pressure sensor harness connector.
2. Check connectors for water.
        **Water should not exist.**
OK or NG
  OK    >> GO TO 5.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-428] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 5. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-455, "Component Inspection" . OK or NG
  OK (With CONSULT-III)>>GO TO 6. OK (Without CONSULT-III)>>GO TO 7.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-428] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 6. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch OFF.
2. Reconnect harness connectors disconnected.
3. Start engine.
4. Perform “PURG VOL CONT/V” in “ACTIVE TEST” mode with CONSULT-III. Check that engine speed varies according to the valve opening.
OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 7.

# [EC-428] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 7. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-430, "Component Inspection" . OK or NG
  OK    >> GO TO 8.
  NG    >> Replace EVAP canister purge volume control solenoid valve.

# [EC-428] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 8. CHECK RUBBER TUBE FOR CLOGGING — 2007 350Z service manual, Engine Control System

1. Disconnect rubber tube connected to EVAP canister vent control valve.
2. Check the rubber tube for clogging.
OK or NG
  OK    >> GO TO 9.
  NG    >> Clean the rubber tube using an air blower.

# [EC-428] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 9. CHECK EVAP CANISTER VENT CONTROL VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-442, "Component Inspection" . OK or NG
  OK    >> GO TO 10.
  NG    >> Replace EVAP canister vent control valve.

# [EC-429] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 10. CHECK IF EVAP CANISTER SATURATED WITH WATER — 2007 350Z service manual, Engine Control System

1. Remove EVAP canister with EVAP canister vent control valve and EVAP control system pressure sensor attached.
2. Does water drain from the EVAP canister?
[Figure PBIB1031E. Text in the figure: EVAP canister; ÈVAP canister; Water-; vent control valve.]
OK or NG
  OK    >> GO TO 11.
  NG    >> GO TO 13.

# [EC-429] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 11. CHECK EVAP CANISTER — 2007 350Z service manual, Engine Control System

Weigh the EVAP canister with the EVAP canister vent control valve and EVAP control system pressure sensor attached.
**The weight should be less than 2.2 kg (4.9 lb).**
OK or NG
  OK    >> GO TO 13.
  NG    >> GO TO 12.

# [EC-429] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 12. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• EVAP canister for damage
• EVAP hose between EVAP canister and vehicle frame for clogging or poor connection
        >> Repair hose or replace EVAP canister.

# [EC-429] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 13. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-430] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Component Inspection › EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › With CONSULT-III — 2007 350Z service manual, Engine Control System

Check air passage continuity of EVAP canister purge volume control solenoid valve under the following conditions.
[Figure PBIB3567E.]

| Condition (PURG VOL CONT/V value) | Air passage continuity between A and B |
|---|---|
| 100% | Yes |
| 0% | No |

**Without CONSULT-III**
Check air passage continuity of EVAP canister purge volume control solenoid valve under the following conditions.
[Figure PBIB3571E. Text in the figure: FUSE; BAT.]

| Condition | Air passage continuity between A and B |
|---|---|
| 12V direct current supply between terminals 1 and 2 | Yes |
| No supply | No |

# [EC-430] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Removal and Installation › EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

Refer to EM-17, "INTAKE MANIFOLD COLLECTOR" .
