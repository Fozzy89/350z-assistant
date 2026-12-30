# [EC-444 to EC-449] DTC P0448 EVAP CANISTER VENT CONTROL VALVE — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-444 to EC-449 (EC.pdf pages 444–449), parts group 16935, Revision: 2006 November.

In this file: Component Description (EC-444); CONSULT-III Reference Value in Data Monitor Mode (EC-444); On Board Diagnosis Logic (EC-444); DTC Confirmation Procedure (EC-445); Wiring Diagram (EC-446); Diagnostic Procedure (EC-447); Component Inspection (EC-449).

# [EC-444] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Component Description — 2007 350Z service manual, Engine Control System

The EVAP canister vent control valve is located on the EVAP canister and is used to seal the canister vent. This solenoid valve responds to signals from the ECM. When the ECM sends an ON signal, the coil in the solenoid valve is energized. A plunger will then move to seal the canister vent. The ability to seal the vent is necessary for the on board diagnosis of other evaporative emission control system components. This solenoid valve is used only for diagnosis, and usually remains opened. When the vent is closed, under normal purge conditions, the evaporative emission control system is depressurized and allows “EVAP Control System” diagnosis.
[Figure PBIB1263E. Text in the figure: To atmosphere; -Terminal; Valve; Spring; Coil; O-ring; Plunger; Canister side.]
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]

# [EC-444] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| VENT CONT/V | • Ignition switch: ON | OFF |

# [EC-444] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0448 0448 | EVAP canister vent control valve close | EVAP canister vent control valve remains closed under specified driving conditions. | • EVAP canister vent control valve • EVAP control system pressure sensor and the circuit • Blocked rubber tube to EVAP canister vent control valve • EVAP canister is saturated with water |

# [EC-445] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch ON and wait at least 5 seconds.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Turn ignition switch ON and select “DATA MONITOR” mode with CONSULT-III.
4. Start engine and let it idle for at least 1 minute.
5. Repeat next procedures for three times.
a. Increase the engine speed up to 3,000 to 3,500 rpm and keep it for 2 minutes and 50 seconds to 3 minutes.
    **Never exceed 3 minutes.**
b. Fully released accelerator pedal and keep engine idle for about 5 seconds.
6. Check 1st trip DTC.
7. If 1st trip DTC is detected, go to EC-447, "Diagnostic Procedure" . If 1st trip DTC is not detected, go to the next step.
8. Repeat next procedure for 20 times.

(NOT THE END: step 9 and the rest are on [EC-445]. Search for them before giving this procedure.)

# [EC-445] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 8 come before this, on [EC-445].)

a. Quickly increase the engine speed up to 4,000 to 4,500 rpm or more and keep it for 25 to 30 seconds.
b. Fully released accelerator pedal and keep engine idle for at least 35 seconds.
[Figure PBIB0972E. Text in the figure: Never exceed 3 minutes; Engine speed; 4,000 rpm; 3,000 rpm; Idle; 0 rpm; 5 seconds; 25 to 30; More than; 1 minute 2 minutes and 50; seconds; 35 seconds; Engine start; seconds to 3 minutes.]
9. Check 1st trip DTC.
10. If 1st trip DTC is detected, go to EC-447, "Diagnostic Procedure" .

# [EC-445] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-446] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1649E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-VENT/V-01; BATTERY; 15A; IPDM E/R; 77; (INTELLIGENT; POWER; REFER TO PG-POWER.; MODULE ENGINE; DISTRIBUTION; ECM; ROOM); RELAY; 46; 18; 17; BR/Y; W/L; ■ W/L; TO EC-IGNSYS; W/R; 13; E106; : DETECTABLE LINE FOR DTC; B2; : NON-DETECTABLE LINE FOR DTC; Y/B; : COUPE MODELS; B43; CP; E10; E108; B61; RS; : ROADSTER MODELS; F1; 80G; M15; *1; 2:; T1; 11:RS; T23; VENT CONTROL; EVAP CANISTER;

# [EC-446] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1649E, text continued: VALVE; T20; R/B; T2; 24; B44; B1; 36J; LG; M12; 125; 121; SSOFF; VBR; CDCV; M71; F110; REFER TO THE FOLLOWING.; 23; 22; 21; 20; 19; 52; 51; 50; 49; 48; 47; 45; JUNCTION (SMJ); -SUPER MULTIPLE; 32; 31; 30; 29; 28; 27; 26; 25; GY; E7; 60; 59; 58;
[Wiring diagram TBWT1649E, text continued: 57; 56; 55; 54; 53; E9; H.S.; 10; 11; 12; 14; 15; 16; 33; 37; 41; 97; 101; 105; 109; 113; 117; 34; 38; 42; 98; 102; 106; 110; 114; 118; 122; 126; 1112; 35; 39; 43; 99; 103; 107; 111; 115; 119; 123; 127;

# [EC-446] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1649E, text continued: 36; 40; 44; 100104; 108; 112; 116; 120; 124; 128.]

# [EC-447] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |
| 121 | LG | EVAP canister vent control valve | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

# [EC-447] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

# [EC-447] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 1. CHECK RUBBER TUBE — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect rubber tube connected to EVAP canister vent control valve.
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]
3. Check the rubber tube for clogging.
OK or NG
  OK    >> GO TO 2.
  NG    >> Clean rubber tube using an air blower.

# [EC-447] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 2. CHECK EVAP CANISTER VENT CONTROL VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-449, "EVAP CANISTER VENT CONTROL VALVE" . OK or NG
  OK    >> GO TO 3.
  NG    >> Replace EVAP canister vent control valve.

# [EC-448] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 3. CHECK IF EVAP CANISTER SATURATED WITH WATER — 2007 350Z service manual, Engine Control System

1. Remove EVAP canister with EVAP canister vent control valve and EVAP control system pressure sensor attached.
2. Does water drain from the EVAP canister?
[Figure PBIB1031E. Text in the figure: EVAP canister; ÈVAP canister; Water-; vent control valve.]
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 6.

# [EC-448] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 4. CHECK EVAP CANISTER — 2007 350Z service manual, Engine Control System

Weigh the EVAP canister with the EVAP canister vent control valve and EVAP control system pressure sensor attached.
**The weight should be less than 2.2 kg (4.9 lb).**
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-448] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• EVAP canister for damage
• EVAP hose between EVAP canister and vehicle frame for clogging or poor connection
        >> Repair hose or replace EVAP canister.

# [EC-448] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 6. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR CONNECTOR — 2007 350Z service manual, Engine Control System

1. Disconnect EVAP control system pressure sensor harness connector.
2. Check connectors for water.
        **Water should not exist.**
OK or NG
  OK    >> GO TO 7.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-448] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 7. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-455, "Component Inspection" . OK or NG
  OK    >> GO TO 8.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-448] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Diagnostic Procedure › 8. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-449] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Component Inspection › EVAP CANISTER VENT CONTROL VALVE › With CONSULT-III — 2007 350Z service manual, Engine Control System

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

# [EC-449] DTC P0448 EVAP CANISTER VENT CONTROL VALVE › Component Inspection › EVAP CANISTER VENT CONTROL VALVE › Without CONSULT-III — 2007 350Z service manual, Engine Control System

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
