# [EC-437 to EC-443] DTC P0447 EVAP CANISTER VENT CONTROL VALVE — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-437 to EC-443 (EC.pdf pages 437–443), parts group 14935, Revision: 2006 November.

In this file: Component Description (EC-437); CONSULT-III Reference Value in Data Monitor Mode (EC-437); On Board Diagnosis Logic (EC-437); DTC Confirmation Procedure (EC-438); Wiring Diagram (EC-439); Diagnostic Procedure (EC-440); Component Inspection (EC-442).

# [EC-437] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Component Description — 2007 350Z service manual, Engine Control System

The EVAP canister vent control valve is located on the EVAP canister and is used to seal the canister vent. This solenoid valve responds to signals from the ECM. When the ECM sends an ON signal, the coil in the solenoid valve is energized. A plunger will then move to seal the canister vent. The ability to seal the vent is necessary for the on board diagnosis of other evaporative emission control system components. This solenoid valve is used only for diagnosis, and usually remains opened. When the vent is closed, under normal purge conditions, the evaporative emission control system is depressurized and allows “EVAP Control System” diagnosis.
[Figure PBIB1263E. Text in the figure: To atmosphere; -Terminal; Valve; Spring; Coil; O-ring; Plunger; Canister side.]
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]

# [EC-437] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| VENT CONT/V | • Ignition switch: ON | OFF |

# [EC-437] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0447 0447 | EVAP canister vent control valve circuit open | An improper voltage signal is sent to ECM through EVAP canister vent control valve. | • Harness or connectors (The valve circuit is open or shorted.) • EVAP canister vent control valve |

# [EC-438] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm battery voltage is more than 11V at idle.**
**WITH CONSULT-III**
1. Start engine and wait at least 8 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-440, "Diagnostic Procedure" .

# [EC-438] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-439] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1649E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-VENT/V-01; BATTERY; 15A; IPDM E/R; 77; (INTELLIGENT; POWER; REFER TO PG-POWER.; MODULE ENGINE; DISTRIBUTION; ECM; ROOM); RELAY; 46; 18; 17; BR/Y; W/L; ■ W/L; TO EC-IGNSYS; W/R; 13; E106; : DETECTABLE LINE FOR DTC; B2; : NON-DETECTABLE LINE FOR DTC; Y/B; : COUPE MODELS; B43; CP; E10; E108; B61; RS; : ROADSTER MODELS; F1; 80G; M15; *1; 2:; T1; 11:RS; T23; VENT CONTROL; EVAP CANISTER;

# [EC-439] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1649E, text continued: VALVE; T20; R/B; T2; 24; B44; B1; 36J; LG; M12; 125; 121; SSOFF; VBR; CDCV; M71; F110; REFER TO THE FOLLOWING.; 23; 22; 21; 20; 19; 52; 51; 50; 49; 48; 47; 45; JUNCTION (SMJ); -SUPER MULTIPLE; 32; 31; 30; 29; 28; 27; 26; 25; GY; E7; 60; 59; 58;
[Wiring diagram TBWT1649E, text continued: 57; 56; 55; 54; 53; E9; H.S.; 10; 11; 12; 14; 15; 16; 33; 37; 41; 97; 101; 105; 109; 113; 117; 34; 38; 42; 98; 102; 106; 110; 114; 118; 122; 126; 1112; 35; 39; 43; 99; 103; 107; 111; 115; 119; 123; 127;

# [EC-439] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1649E, text continued: 36; 40; 44; 100104; 108; 112; 116; 120; 124; 128.]

# [EC-440] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |
| 121 | LG | EVAP canister vent control valve | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

# [EC-440] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

# [EC-440] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 1. INSPECTION START — 2007 350Z service manual, Engine Control System

Do you have CONSULT-III? Yes or No
  Yes    >> GO TO 2.
  No    >> GO TO 3.

# [EC-440] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 2. CHECK EVAP CANISTER VENT CONTROL VALVE CIRCUIT — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “VENT CONTROL/V” in “ACTIVE TEST” mode with CONSULT-III.
3. Touch “ON/OFF” on CONSULT-III screen.
4. Check for operating sound of the valve.
        **Clicking noise should be heard.**
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 3.

# [EC-441] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 3. CHECK EVAP CANISTER VENT CONTROL VALVE POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect EVAP canister vent control valve harness connector.
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]
3. Turn ignition switch ON.
4. Check voltage between EVAP canister vent control valve terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0152E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-441] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E106, B2
• Harness connectors B43, T1 (Coupe models)
• Harness connectors B61, T23 (Roadster models)
• IPDM E/R harness connector E7
• Harness for open or short between EVAP canister vent control valve and IPDM E/R
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-441] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 5. CHECK EVAP CANISTER VENT CONTROL VALVE OUTPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal 121 and EVAP canister vent control valve terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 6.

# [EC-442] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 6. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors T2, B44
• Harness connectors B1, M12
• Harness for open or short between EVAP canister vent control valve and ECM
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-442] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 7. CHECK RUBBER TUBE FOR CLOGGING — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect rubber tube connected to EVAP canister vent control valve.
3. Check the rubber tube for clogging.
OK or NG
  OK    >> GO TO 8.
  NG    >> Clean the rubber tube using an air blower.

# [EC-442] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 8. CHECK EVAP CANISTER VENT CONTROL VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-442, "Component Inspection" . OK or NG
  OK    >> GO TO 9.
  NG    >> Replace EVAP canister vent control valve.

# [EC-442] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 9. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-442] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Component Inspection › EVAP CANISTER VENT CONTROL VALVE › With CONSULT-III — 2007 350Z service manual, Engine Control System

1. Remove EVAP canister vent control valve from EVAP canister.
2. Check portion B  of EVAP canister vent control valve for being rusted. If NG, replace EVAP canister vent control valve. If OK, go to next step.
[Figure PBIB1033E.]
3. Reconnect harness connectors disconnected.
4. Turn ignition switch ON.
5. Perform “VENT CONTROL/V” in “ACTIVE TEST” mode.
6. Check air passage continuity and operation delay time.
    **Make sure new O-ring is installed properly.**

| Condition VENT CONTROL/V | Air passage continuity between A and B |
|---|---|
| ON | No |
| OFF | Yes |

    **Operation takes less than 1 second.**
    If NG, replace EVAP canister vent control valve. If OK, go to next step.
7. Clean the air passage (Portion A  to B ) of EVAP canister vent control valve using an air blower.
8. Perform step 6 again.

# [EC-443] DTC P0447 EVAP CANISTER VENT CONTROL VALVE › Component Inspection › EVAP CANISTER VENT CONTROL VALVE › Without CONSULT-III — 2007 350Z service manual, Engine Control System

1. Remove EVAP canister vent control valve from EVAP canister.
2. Check portion B  of EVAP canister vent control valve for being rusted.
[Figure PBIB1033E.]
3. Check air passage continuity and operation delay time under the following conditions.
[Figure PBIB1034E. Text in the figure: FUSE; BAT; BATTERY.]
    **Make sure new O-ring is installed properly.**

| Condition | Air passage continuity between A and B |
|---|---|
| 12V direct current supply between terminals 1 and 2 | No |
| OFF | Yes |

    **Operation takes less than 1 second.**
    If NG, replace EVAP canister vent control valve. If OK, go to next step.
4. Clean the air passage (Portion A  to B ) of EVAP canister vent control valve using an air blower.
5. Perform step 3 again.
