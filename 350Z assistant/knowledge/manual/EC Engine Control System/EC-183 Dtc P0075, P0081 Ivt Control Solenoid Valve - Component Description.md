# [EC-183 to EC-189] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-183 to EC-189 (EC.pdf pages 183–189), parts group 23796, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0075, P0081 IVT CONTROL SOLENOID VALVE”.

In this file: Component Description (EC-183); CONSULT-III Reference Value in Data Monitor Mode (EC-183); On Board Diagnosis Logic (EC-183); DTC Confirmation Procedure (EC-183); Wiring Diagram (EC-184); Diagnostic Procedure (EC-188); Component Inspection (EC-189).

# [EC-183] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Component Description — 2007 350Z service manual, Engine Control System

Intake valve timing control solenoid valve is activated by ON/OFF pulse duty (ratio) signals from the ECM. The intake valve timing control solenoid valve changes the oil amount and direction of flow through intake valve timing control unit or stops oil flow. The longer pulse width advances valve angle. The shorter pulse width retards valve angle. When ON and OFF pulse widths become equal, the solenoid valve stops oil pressure flow to fix the intake valve angle at the control position.
[Figure PBIB1842E. Text in the figure: Plunger; Coil.]

# [EC-183] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| INT/V SOL(B1) INT/V SOL(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) • Air conditioner switch: OFF • No load | Idle | 0% - 2% |
| INT/V SOL(B1) INT/V SOL(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) • Air conditioner switch: OFF • No load | 2,000 rpm | Approx. 0% - 50% |

# [EC-183] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0075 0075 (Bank 1) | Intake valve timing control solenoid valve circuit | An improper voltage is sent to the ECM through intake valve timing control solenoid valve. | • Harness or connectors (The intake valve timing control solenoid valve circuit is open or shorted.) • Intake valve timing control solenoid valve |
| P0081 0081 (Bank 2) | Intake valve timing control solenoid valve circuit | An improper voltage is sent to the ECM through intake valve timing control solenoid valve. | • Harness or connectors (The intake valve timing control solenoid valve circuit is open or shorted.) • Intake valve timing control solenoid valve |

# [EC-183] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
**If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.**
**WITH CONSULT-III**
1. Start engine and let it idle for 5 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-188, "Diagnostic Procedure" .
**WITH GST**
Following the procedure “WITH CONSULT-III” above.

# [EC-184] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1621E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-IVCB1-01; BATTERY; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; 15A; 77; IPDM E/R; (INTELLIGENT; POWER; DISTRIBUTION; REFER TO PG-POWER.; ECM; ROOM); MODULE ENGINE; RELAY; E7; E9; 46; 18; 17; BR/Y; W/L; E10; E108; E12; 80G; F1; M15; F3; TO EC-IGNSYS; INTAKE; VALVE TIMING; CONTROL; SOLENOID; VALVE (BANK 1); F69; W/G; 24; 125; SSOFF; VBR; C-IVC1; M71; F110; REFER TO THE FOLLOWING.;

# [EC-184] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1621E, text continued: JUNCTION (SMJ); -SUPER MULTIPLE; 23; 22; 21; 20; 19; 52; 51; 50; 49; 48; 47; 45; 32; 31; 30; 29; 28; 27; 26; 25; GY; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; 13; 33; 37; 41; 97101; 105; 109; 113; 117; 121; 10; 14; 34;
[Wiring diagram TBWT1621E, text continued: 38; 42; 98; 102; 106; 110; 114; 118; 122; 126; 11; 15; 36; 35; 39; 43; 44; 100104 108 112; 99; 103; 107; 111; 115; 119; 123; 127; 12; 16; 40; 116; 120; 124; 128.]

# [EC-185] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 18 | W/G | Intake valve timing control solenoid valve (bank 1) | [Engine is running] • Warm-up condition • Idle speed | BATTERY VOLTAGE (11 - 14V) |
| 18 | W/G | Intake valve timing control solenoid valve (bank 1) | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3546E] 7 - 12V★ |

# [EC-185] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3546E. Text in the figure: 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-186] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1622E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-IVCB2-01; BATTERY; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; 15A; 77; IPDM E/R; (INTELLIGENT; POWER; DISTRIBUTION; REFER TO PG-POWER.; ECM; ROOM); MODULE ENGINE; RELAY; E7; E9; 46; 18; 17; BR/Y; W/L; E10; E108; E12; 80G; F1; M15; F3; TO EC-IGNSYS; INTAKE; VALVE TIMING; CONTROL; SOLENOID; VALVE (BANK 2); F26; G/W; 24; 125; 29; SSOFF; VBR; C-IVC2; M71; F110;

# [EC-186] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1622E, text continued: REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 23; 22; 21; 20; 19; 52; 51; 50; 49; 48; 47; 45; 32; 31; 30; 28; 27; 26; 25; GY; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; 13; 33; 37; 41; 97101; 105; 109; 113; 117; 121; 10; 14; 34;
[Wiring diagram TBWT1622E, text continued: 38; 42; 98; 102; 106; 110; 114; 118; 122; 126; 11; 15; 36; 35; 39; 43; 44; 100104 108 112; 99; 103; 107; 111; 115; 119; 123; 127; 12; 16; 40; 116; 120; 124; 128.]

# [EC-187] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |

# [EC-187] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 29 | G/W | Intake valve timing control solenoid valve (bank 2) | [Engine is running] • Warm-up condition • Idle speed | BATTERY VOLTAGE (11 - 14V) |
| 29 | G/W | Intake valve timing control solenoid valve (bank 2) | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3546E] 7 - 12V★ |
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3546E. Text in the figure: 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-188] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Diagnostic Procedure › 1. CHECK INTAKE VALVE TIMING CONTROL SOLENOID VALVE POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect intake valve timing control solenoid valve harness connector.
[Figure PBIB3508E.]
  1. Exhaust valve timing control magnet 2. Intake valve timing control solenoid 3. Intake valve timing control solenoid
      retarder (bank 1) harness connector    valve (bank 1) harness connector    valve (bank 2) harness connector
  4. Exhaust valve timing control magnet retarder (bank 2) harness connector
3. Turn ignition switch ON.
4. Check voltage between intake valve timing control solenoid valve terminal 2 and ground with CONSULT-III or tester.
[Figure PBIB0192E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 2.

# [EC-188] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Diagnostic Procedure › 2. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E12, F3
• Harness for open or short between intake valve timing control solenoid valve and IPDM E/R
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-188] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Diagnostic Procedure › 3. CHECK INTAKE VALVE TIMING CONTROL SOLENOID VALVE OUTPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal 18 (bank 1) or 29 (bank 2) and intake valve timing control solenoid valve terminal 1. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-189] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Diagnostic Procedure › 4. CHECK INTAKE VALVE TIMING CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-189, "Component Inspection" . OK or NG
  OK    >> GO TO 5.
  NG    >> Replace malfunctioning intake valve timing control solenoid valve.

# [EC-189] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Diagnostic Procedure › 5. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-189] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Component Inspection › INTAKE VALVE TIMING CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

1. Disconnect intake valve timing control solenoid valve harness connector.
2. Check resistance between intake valve timing control solenoid valve as follows.
[Figure PBIB0193E. Text in the figure: DISCONNECT; T.S..]

| Terminal | Resistance |
|---|---|
| 1 and 2 | 7.0 - 7.5Ω [at 20°C (68°F)] |
| 1 or 2 and ground | ∞ Ω (Continuity should not exist.) |

    If NG, replace intake valve timing control solenoid valve. If OK, go to next step.
3. Remove intake valve timing control solenoid valve.
4. Provide 12V DC between intake valve timing control solenoid valve terminals and then interrupt it. Make sure that the plunger moves as shown in the figure.
[Figure PBIB2275E. Text in the figure: DISCONNECT; T.S.; FUSE; BAT.]
    **CAUTION:**
    **Do not apply 12V DC continuously for 5 seconds or more. Doing so may result in damage to the coil in intake valve timing control solenoid valve.**

# [EC-189] DTC P0075, P0081 IVT CONTROL SOLENOID VALVE › Component Inspection › INTAKE VALVE TIMING CONTROL SOLENOID VALVE (continued) — 2007 350Z service manual, Engine Control System

If NG, replace intake valve timing control solenoid valve.
    **NOTE:**
    **Always replace O-ring when intake valve timing control solenoid valve is removed.**
