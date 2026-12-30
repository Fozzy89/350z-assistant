# [EC-508 to EC-511] DTC P0603 ECM POWER SUPPLY — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-508 to EC-511 (EC.pdf pages 508–511), parts group 23710, Revision: 2006 November.

In this file: Component Description (EC-508); On Board Diagnosis Logic (EC-508); DTC Confirmation Procedure (EC-508); Wiring Diagram (EC-509); Diagnostic Procedure (EC-510).

# [EC-508] DTC P0603 ECM POWER SUPPLY › Component Description — 2007 350Z service manual, Engine Control System

Battery voltage is supplied to the ECM even when the ignition switch is turned OFF for the ECM memory function of the DTC memory, the air-fuel ratio feedback compensation value memory, the Idle Air Volume Learning value memory, etc.
[Figure PBIB3532E.]

# [EC-508] DTC P0603 ECM POWER SUPPLY › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0603 0603 | ECM power supply circuit | ECM back-up RAM system does not function properly. | • Harness or connectors [The ECM power supply (back-up) circuit is open or shorted.] • ECM |

# [EC-508] DTC P0603 ECM POWER SUPPLY › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Start engine and let it idle for 1 second.
2. Turn ignition switch OFF, wait at least 10 seconds, and then turn ON.
3. Repeat steps 3 and 4 for four times.
4. Check 1st trip DTC.
5. If 1st trip DTC is detected, go to EC-510, "Diagnostic Procedure" .

# [EC-508] DTC P0603 ECM POWER SUPPLY › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-509] DTC P0603 ECM POWER SUPPLY › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1652E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ECM/PW-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; BATTERY; REFER TO PG-POWER.; 15A; 34; E12; F3; BATT; 93; ECM; F111; 49; 53; 57; 61; 65; 69; 73; 81; 85; 89; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87;
[Wiring diagram TBWT1652E, text continued: 91; 95; H.S.; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88; 92; 96; BR.]

# [EC-510] DTC P0603 ECM POWER SUPPLY › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 93 | P | Power supply for ECM (Back-up) | [Ignition switch: OFF] | BATTERY VOLTAGE (11 - 14V) |

# [EC-510] DTC P0603 ECM POWER SUPPLY › Diagnostic Procedure › 1. CHECK ECM POWER SUPPLY — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check voltage between ECM terminal 93 and ground with CON- SULT-III or tester.
[Figure PBIB3576E. Text in the figure: COFF; H.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 2.

# [EC-510] DTC P0603 ECM POWER SUPPLY › Diagnostic Procedure › 2. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E12, F3
• 15A fuse
• Harness for open or short between ECM and battery
        >> Repair or replace harness or connectors.

# [EC-510] DTC P0603 ECM POWER SUPPLY › Diagnostic Procedure › 3. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace harness or connectors.

# [EC-511] DTC P0603 ECM POWER SUPPLY › Diagnostic Procedure › 4. PERFORM DTC CONFIRMATION PROCEDURE — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELF DIAG RESULTS” mode with CONSULT-III.
3. Touch “ERASE”.
4. Perform DTC Confirmation Procedure.
    See EC-508, "DTC Confirmation Procedure" .
5. Is the 1st trip DTC P0603 displayed again?
    **With GST**
1. Turn ignition switch ON.
2. Select Service $04 with GST.
3. Perform DTC Confirmation Procedure.
    See EC-508, "DTC Confirmation Procedure" .
4. Is the 1st trip DTC P0603 displayed again?
Yes or No
  Yes    >> GO TO 5.
  **No    >> INSPECTION END**

# [EC-511] DTC P0603 ECM POWER SUPPLY › Diagnostic Procedure › 5. REPLACE ECM — 2007 350Z service manual, Engine Control System

1. Replace ECM.
2. Perform initialization of NVIS (NATS) system and registration of all NVIS (NATS) ignition key IDs. Refer to BL-152, "ECM Re-communicating Function" .
3. Perform EC-76, "VIN Registration" .
4. Perform EC-76, "Exhaust Valve Timing Control Learning" .
5. Perform EC-77, "Accelerator Pedal Released Position Learning" .
6. Perform EC-77, "Throttle Valve Closed Position Learning" .
7. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**
