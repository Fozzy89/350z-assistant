# [EC-561 to EC-569] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION — Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-561 to EC-569 (EC.pdf pages 561–569), parts group 16119, Revision: 2006 November. Part 1 of 2 of the topic “DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION”.

In this file: Description (EC-561); On Board Diagnosis Logic (EC-561); DTC Confirmation Procedure (EC-561); Wiring Diagram (EC-562); Diagnostic Procedure (EC-566).

# [EC-561] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Description — 2007 350Z service manual, Engine Control System

**NOTE:**
**If DTC P1233 or P2101 is displayed with DTC P1238, P1290, P2100, P2119 first perform the trouble diagnosis for DTC P1238, P2119 or P1290, P2100. Refer to EC-580, "DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR"  or EC-592, "DTC P1290, P2100, P2103 THROTTLE CONTROL MOTOR RELAY" .**
Electric throttle control actuator consists of throttle control motor, throttle position sensor, etc. The throttle control motor is operated by the ECM and it opens and closes the throttle valve. The current opening angle of the throttle valve is detected by the throttle position sensor and it provides feedback to the ECM to control the throttle control motor to make the throttle valve opening angle properly in response to driving condition.

# [EC-561] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**This self-diagnosis has the one trip detection logic.**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1233 1233 (Bank 2) | Electric throttle control performance | Electric throttle control function does not operate properly. | • Harness or connectors (The throttle control motor circuit is open or shorted) • Electric throttle control actuator |
| P2101 2101 (Bank 1) | Electric throttle control performance | Electric throttle control function does not operate properly. | • Harness or connectors (The throttle control motor circuit is open or shorted) • Electric throttle control actuator |

# [EC-561] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, ECM enters fail-safe mode and the MIL lights up.
          Engine operating condition in fail-safe mode
ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring.

# [EC-561] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 11V when engine is running.**
**WITH CONSULT-III**
1. Turn ignition switch ON and wait at least 2 seconds.
2. Start engine and let it idle for 5 seconds.
3. Check DTC.
4. If DTC is detected, go to EC-566, "Diagnostic Procedure" .

# [EC-561] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-562] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1666E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ETC1B1-01; BATTERY; : DETECTABLE LINE FOR DTC; 15A; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; 87; POWER; DISTRIBUTION; REFER TO PG-POWER.; MODULE; ENGINE; THROTTLE; ROOM); CONTROL; E8; E9; MOTOR RELAY; 47; 42; OR; R/W; ELECTRIC THROTTLE; OPENT; → CLOSE; CONTROL ACTUATOR; (BANK 1); (THROTTLE CONTROL; MOTOR); F57; E12; F1; F3; BR; 25; 52; MOTRLY; VMOT-B1; VMOT-B2; MOTOR2-B1; MOTOR1-B1; ECM; F110; F111;

# [EC-562] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1666E, text continued: 37; 36; 35; 34; 33; 51; 50; 49; 48; 46; 45; 44; 43; 41; 40; 39; 38; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; GY; 13; 17; 21; 29; 61; 65; 69; 73; 77; 81; 85; 89; 93; 10; 14; 18; 22; 26;
[Wiring diagram TBWT1666E, text continued: 30; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 20; 19; 23; 24; 27; 31; 32; 64; 63; 67; 71; 75; 79; 80; 84; 83; 88; 91; 92; 95; 12; 16; 28; 68; 72; 76; 96.]

# [EC-563] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 2 | G | Throttle control motor (Open) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | [Figure PBIB3539E] 0 - 14V★ |
| 2 | G | Throttle control motor (Open) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | [Figure PBIB3540E] 0 - 14V★ |

# [EC-563] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 3 | R/W | Throttle control motor relay power supply (bank 1) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |
| 4 | BR | Throttle control motor (Close) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: In the middle of releasing operation | [Figure PBIB3541E] 0 - 14V★ |

# [EC-563] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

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

# [EC-564] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1667E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ETC1B2-01; BATTERY; : DETECTABLE LINE FOR DTC; 15A; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; 87; POWER; DISTRIBUTION; REFER TO PG-POWER.; ENGINE; MODULE; THROTTLE; ROOM); CONTROL; E8; E9; MOTOR RELAY; 47; 42; OR; R/W; ELECTRIC THROTTLE; OPENT; → CLOSE; CONTROL ACTUATOR; (THROTTLE CONTROL; (BANK 2); MOTOR); F65; E12; F1; F3; L/B; PU/W; 25; 52; 49; 50; MOTRLY; VMOT-B1; VMOT-B2; MOTOR2-B2; MOTOR1-B2;

# [EC-564] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1667E, text continued: ECM; F110; F111; 37; 36; 35; 34; 33; 51; 48; 46; 45; 44; 43; 41; 40; 39; 38; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; GY; 13; 17; 21; 29; 61; 65; 69; 73; 77; 81; 85; 89; 93; 10; 14; 18; 22;
[Wiring diagram TBWT1667E, text continued: 26; 30; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 19; 23; 24; 27; 31; 32; 64; 63; 67; 71; 75; 79; 80; 84; 83; 88; 91; 92; 95; BR; 12; 16; 20; 28; 68; 72; 76; 96.]

# [EC-565] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 3 | R/W | Throttle control motor relay power supply (bank 1) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |
| 25 | OR | Throttle control motor relay | [Ignition switch: OFF] | BATTERY VOLTAGE (11 - 14V) |
| 25 | OR | Throttle control motor relay | [Ignition switch: ON] | 0 - 1.0V |

# [EC-565] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 49 | L/B | Throttle control motor (Close) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: In the middle of releasing operation | [Figure PBIB3541E] 0 - 14V★ |

# [EC-565] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 50 | PU/W | Throttle control motor (Open) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | [Figure PBIB3539E] 0 - 14V★ |
| 50 | PU/W | Throttle control motor (Open) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | [Figure PBIB3540E] 0 - 14V★ |

# [EC-565] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 52 | R/W | Throttle control motor relay power supply (bank 2) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3541E. Text in the figure: 500μSec/div; 5V/div.]
[Figure PBIB3539E. Text in the figure: 500μSec/div; 5V/div.]
[Figure PBIB3540E. Text in the figure: 500μSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-566] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"   .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"   .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

# [EC-566] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 2. CHECK THROTTLE CONTROL MOTOR RELAY INPUT SIGNAL CIRCUIT-I — 2007 350Z service manual, Engine Control System

Check voltage between ECM terminal 3 (bank 1), 52 (bank 2) and ground under the following conditions with CONSULT-III or tester.
[Figure PBIB3580E. Text in the figure: H.S..]

| Ignition switch | Voltage |
|---|---|
| OFF | Approximately 0V |
| ON | Battery voltage (11 - 14V) |

OK or NG
  OK    >> GO TO 12.
  NG    >> GO TO 3.

# [EC-567] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 3. CHECK THROTTLE CONTROL MOTOR RELAY POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check voltage between ECM terminal 25 and ground with CON- SULT-III or tester.
[Figure PBIB3579E. Text in the figure: H.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 4.

# [EC-567] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 4. CHECK THROTTLE CONTROL MOTOR RELAY POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Disconnect IPDM E/R harness connector E9.
3. Check continuity between ECM terminal 25 and IPDM E/R terminal 47. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 5.

# [EC-567] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E10, F1
• Harness for open or short between ECM and IPDM E/R
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-567] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 6. CHECK FUSE — 2007 350Z service manual, Engine Control System

1. Disconnect 15A fuse.
2. Check 15A fuse for blown.
OK or NG
  OK    >> GO TO 9.
  NG    >> Replace 15A fuse.

# [EC-567] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 7. CHECK THROTTLE CONTROL MOTOR RELAY INPUT SIGNAL CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Disconnect IPDM E/R harness connector E8.
3. Check continuity between ECM terminal 3 (bank 1), 52 (bank 2) and IPDM E/R terminal 42. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 9.
  NG    >> GO TO 8.

# [EC-568] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 8. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E12, F3
• Harness for open or short between ECM and IPDM E/R
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-568] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 9. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-16, "IPDM E/R (INTELLIGENT POWER DISTRIBUTION MOD-
          ULE ENGINE ROOM)" .
  NG    >> Repair or replace harness or connectors.

# [EC-568] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 10. CHECK THROTTLE CONTROL MOTOR OUTPUT SIGNAL CIRCUIT FOR OPEN OR SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect electric throttle control actuator harness connector.
[Figure PBIB3504E.]
  1. Electric throttle control acutator    2. Electric throttle control acutator
      (bank 1)    (bank 2)
3. Disconnect ECM harness connector.
4. Check harness continuity between the following terminals. Refer to Wiring Diagram.

| Bank | Electric throttle control actuator terminal | ECM terminal | Continuity |
|---|---|---|---|
| 1 | 1 | 2 | Should exist |
| 1 | 1 | 4 | Should not exist |
| 1 | 2 | 2 | Should not exist |
| 1 | 2 | 4 | Should exist |
| 2 | 1 | 49 | Should not exist |
| 2 | 1 | 50 | Should exist |
| 2 | 2 | 49 | Should exist |
| 2 | 2 | 50 | Should not exist |

5. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 11.
  NG    >> Repair or replace.

# [EC-569] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 11. CHECK ELECTRIC THROTTLE CONTROL ACTUATOR VISUALLY — 2007 350Z service manual, Engine Control System

1. Remove the intake air duct.
2. Check if foreign matter is caught between the throttle valve and the housing.
[Figure PBIB3513E.]
    1. Throttle valve (bank 1)    2. Throttle valve (bank 2)
OK or NG
  OK    >> GO TO 12.
  NG    >> Remove the foreign matter and clean the electric throttle control actuator inside.

# [EC-569] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 12. CHECK THROTTLE CONTROL MOTOR — 2007 350Z service manual, Engine Control System

Refer to EC-570, "Component Inspection" . OK or NG
  OK    >> GO TO 13.
  NG    >> GO TO 14.

# [EC-569] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 13. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> GO TO 14.
  NG    >> Repair or replace harness or connectors.

# [EC-569] DTC P1233, P2101 ELECTRIC THROTTLE CONTROL FUNCTION › Diagnostic Procedure › 14. REPLACE ELECTRIC THROTTLE CONTROL ACTUATOR — 2007 350Z service manual, Engine Control System

1. Replace the electric throttle control actuator.
2. Perform EC-77, "Throttle Valve Closed Position Learning" .
3. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**
