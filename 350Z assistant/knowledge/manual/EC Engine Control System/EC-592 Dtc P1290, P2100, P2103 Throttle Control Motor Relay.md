# [EC-592 to EC-599] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-592 to EC-599 (EC.pdf pages 592–599), parts group 16119, Revision: 2006 November.

In this file: Component Description (EC-592); CONSULT-III Reference Value in Data Monitor Mode (EC-592); On Board Diagnosis Logic (EC-592); DTC Confirmation Procedure (EC-592); Wiring Diagram (EC-594); Diagnostic Procedure (EC-597).

# [EC-592] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Component Description — 2007 350Z service manual, Engine Control System

Power supply for the throttle control motor is provided to the ECM via throttle control motor relay. The throttle control motor relay is ON/OFF controlled by the ECM. When the ignition switch is turned ON, the ECM sends an ON signal to throttle control motor relay and battery voltage is provided to the ECM. When the ignition switch is turned OFF, the ECM sends an OFF signal to throttle control motor relay and battery voltage is not provided to the ECM.

# [EC-592] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| THRTL RELAY | • Ignition switch: ON | ON |

# [EC-592] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**These self-diagnoses have the one trip detection logic.**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1290 1290 (Bank 2) | Throttle control motor relay circuit open | ECM detects a voltage of power source for throttle control motor is excessively low. | • Harness or connectors (The throttle control motor relay circuit is open) • Throttle control motor relay |
| P2100 2100 (Bank 1) | Throttle control motor relay circuit open | ECM detects a voltage of power source for throttle control motor is excessively low. | • Harness or connectors (The throttle control motor relay circuit is open) • Throttle control motor relay |
| P2103 2103 | Throttle control motor relay circuit short | ECM detect the throttle control motor relay is stuck ON. | • Harness or connectors (The throttle control motor relay circuit is shorted) • Throttle control motor relay |

# [EC-592] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, ECM enters fail-safe mode and the MIL lights up.
          Engine operating condition in fail-safe mode
  ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring.

# [EC-592] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**PROCEDURE FOR DTC P1290, P2100**
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 8V.**
**With CONSULT-III**
1. Turn ignition switch ON and wait at least 2 seconds.
2. Start engine and let it idle for 5 seconds.
3. Check DTC.
4. If DTC is detected, go to EC-597, "Diagnostic Procedure" .

# [EC-592] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › DTC Confirmation Procedure › PROCEDURE FOR DTC P1290, P2100 › With GST — 2007 350Z service manual, Engine Control System

Follow the procedure “With CONSULT-III” above.
**PROCEDURE FOR DTC P2103**
**With CONSULT-III**
1. Turn ignition switch ON and wait at least 1 second.
2. Start engine and let it idle for 5 seconds.

(NOT THE END: step 3 and the rest are on [EC-593]. Search for them before giving this procedure.)

# [EC-593] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › DTC Confirmation Procedure › PROCEDURE FOR DTC P2103 › With CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 2 come before this, on [EC-592].)

3. Check DTC.
4. If DTC is detected, go to EC-597, "Diagnostic Procedure" .
**With GST**
Follow the procedure “With CONSULT-III” above.

# [EC-594] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1664E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ETC2B1-01; BATTERY; : DETECTABLE LINE FOR DTC; 15A; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; 87; POWER; DISTRIBUTION; REFER TO PG-POWER.; ENGINE; MODULE; THROTTLE; ROOM); CONTROL; E8; E9; MOTOR RELAY; 47; 42; OR; R/W; ELECTRIC THROTTLE; OPENT; → CLOSE; CONTROL ACTUATOR; (BANK 1); (THROTTLE CONTROL; MOTOR); F57; E12; F1; F3; BR; 25; 52; MOTRLY; VMOT-B1; VMOT-B2; MOTOR2-B1; MOTOR1-B1; ECM; F110; F111;

# [EC-594] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1664E, text continued: 37; 36; 35; 34; 33; 51; 50; 49; 48; 46; 45; 44; 43; 41; 40; 39; 38; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; GY; 13; 17; 21; 29; 61; 65; 69; 73; 77; 81; 85; 89; 93; 10; 14; 18; 22; 26;
[Wiring diagram TBWT1664E, text continued: 30; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 19; 23; 24; 27; 31; 64; 63; 67; 71; 75; 79; 80; 84; 83; 88; 91; 92; 95; 12; 16; 20; 28; 32; 68; 72; 76; 96.]

# [EC-595] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 2 | G | Throttle control motor (Open) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | [Figure PBIB3539E] 0 - 14V★ |
| 2 | G | Throttle control motor (Open) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | [Figure PBIB3540E] 0 - 14V★ |

# [EC-595] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 3 | R/W | Throttle control motor relay power supply (bank 1) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |
| 4 | BR | Throttle control motor (Close) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: In the middle of releasing operation | [Figure PBIB3541E] 0 - 14V★ |

# [EC-595] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 25 | OR | Throttle control motor relay | [Ignition switch: OFF] | BATTERY VOLTAGE (11 - 14V) |
| 25 | OR | Throttle control motor relay | [Ignition switch: ON] | 0 - 1.0V |
| 52 | R/W | Throttle control motor relay power supply (bank 2) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3539E. Text in the figure: 500μSec/div; 5V/div.]
[Figure PBIB3540E. Text in the figure: 500μSec/div; 5V/div.]
[Figure PBIB3541E. Text in the figure: 500μSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-596] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1665E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ETC2B2-01; BATTERY; : DETECTABLE LINE FOR DTC; 15A; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; 87; POWER; DISTRIBUTION; REFER TO PG-POWER.; ENGINE; MODULE; THROTTLE; ROOM); CONTROL; E8; E9; MOTOR RELAY; 47; 42; OR; R/W; ELECTRIC THROTTLE; OPENT; → CLOSE; CONTROL ACTUATOR; (THROTTLE CONTROL; (BANK 2); MOTOR); F65; E12; F1; F3; L/B; PU/W; 25; 52; 49; 50; MOTRLY; VMOT-B1; VMOT-B2; MOTOR2-B2; MOTOR1-B2;

# [EC-596] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1665E, text continued: ECM; F110; F111; 37; 36; 35; 34; 33; 51; 48; 46; 45; 44; 43; 41; 40; 39; 38; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; GY; 13; 17; 21; 29; 61; 65; 69; 73; 77; 81; 85; 89; 93; 345; 10; 14; 18;
[Wiring diagram TBWT1665E, text continued: 23; 22; 26; 30; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 19; 24; 27; 31; 64; 63; 67; 71; 75; 79; 80; 84; 83; 88; 91; 92; 95; BR; 12; 16; 20; 28; 32; 68; 72; 76; 96.]

# [EC-597] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 3 | R/W | Throttle control motor relay power supply (bank 1) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |
| 25 | OR | Throttle control motor relay | [Ignition switch: OFF] | BATTERY VOLTAGE (11 - 14V) |
| 25 | OR | Throttle control motor relay | [Ignition switch: ON] | 0 - 1.0V |

# [EC-597] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 49 | L/B | Throttle control motor (Close) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: In the middle of releasing operation | [Figure PBIB3541E] 0 - 14V★ |

# [EC-597] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 50 | PU/W | Throttle control motor (Open) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | [Figure PBIB3539E] 0 - 14V★ |
| 50 | PU/W | Throttle control motor (Open) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | [Figure PBIB3540E] 0 - 14V★ |

# [EC-597] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 52 | R/W | Throttle control motor relay power supply (bank 2) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3541E. Text in the figure: 500μSec/div; 5V/div.]
[Figure PBIB3539E. Text in the figure: 500μSec/div; 5V/div.]
[Figure PBIB3540E. Text in the figure: 500μSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-597] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Diagnostic Procedure › 1. CHECK THROTTLE CONTROL MOTOR RELAY POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check voltage between ECM terminal 25 and ground with CON- SULT-III or tester.
[Figure PBIB3579E. Text in the figure: H.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 2.

# [EC-598] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Diagnostic Procedure › 2. CHECK THROTTLE CONTROL MOTOR RELAY POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Disconnect IPDM E/R harness connector E9.
3. Check continuity between ECM terminal 25 and IPDM E/R terminal 47. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [EC-598] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Diagnostic Procedure › 3. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E10, F1
• Harness for open or short between ECM and IPDM E/R
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-598] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Diagnostic Procedure › 4. CHECK FUSE — 2007 350Z service manual, Engine Control System

1. Disconnect 15A fuse.
2. Check 15A fuse for blown.
OK or NG
  OK    >> GO TO 8.
  NG    >> Replace 15A fuse.

# [EC-598] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Diagnostic Procedure › 5. CHECK THROTTLE CONTROL MOTOR RELAY INPUT SIGNAL CIRCUIT-I — 2007 350Z service manual, Engine Control System

Check voltage between ECM terminal 3 (bank 1), 52 (bank 2) and ground under the following conditions with CONSULT-III or tester.
[Figure PBIB3580E. Text in the figure: H.S..]

| Ignition switch | Voltage |
|---|---|
| OFF | Approximately 0V |
| ON | Battery voltage (11 - 14V) |

OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 6.

# [EC-598] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Diagnostic Procedure › 6. CHECK THROTTLE CONTROL MOTOR RELAY INPUT SIGNAL CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Disconnect IPDM E/R harness connector E8.
3. Check continuity between ECM terminal 3 (bank 1), 52 (bank 2) and IPDM E/R terminal 42. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 7.

# [EC-599] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Diagnostic Procedure › 7. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E12, F3
• Harness for open or short between ECM and IPDM E/R
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-599] DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY › Diagnostic Procedure › 8. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-16, "IPDM E/R (INTELLIGENT POWER DISTRIBUTION MOD-
          ULE ENGINE ROOM)" .
  NG    >> Repair or replace harness or connectors.
