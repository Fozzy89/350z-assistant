# [EC-571 to EC-579] DTC P1236, P2118 THROTTLE CONTROL MOTOR — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-571 to EC-579 (EC.pdf pages 571–579), parts group 16119, Revision: 2006 November. Part 1 of 2 of the topic “DTC P1236, P2118 THROTTLE CONTROL MOTOR”.

In this file: Component Description (EC-571); On Board Diagnosis Logic (EC-571); DTC Confirmation Procedure (EC-571); Wiring Diagram (EC-572); Diagnostic Procedure (EC-576); Component Inspection (EC-579).

# [EC-571] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Component Description — 2007 350Z service manual, Engine Control System

The throttle control motor is operated by the ECM and it opens and closes the throttle valve. The current opening angle of the throttle valve is detected by the throttle position sensor and it provides feedback to the ECM to control the throttle control motor to make the throttle valve opening angle properly in response to driving condition.

# [EC-571] DTC P1236, P2118 THROTTLE CONTROL MOTOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**This self-diagnosis has the one trip detection logic.**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1236 1236 (Bank 2) | Throttle control motor circuit short | ECM detects short in both circuits between ECM and throttle control motor. | • Harness or connectors (The throttle control motor circuit is shorted.) • Electric throttle control actuator (Throttle control motor) |
| P2118 2118 (Bank 1) | Throttle control motor circuit short | ECM detects short in both circuits between ECM and throttle control motor. | • Harness or connectors (The throttle control motor circuit is shorted.) • Electric throttle control actuator (Throttle control motor) |

# [EC-571] DTC P1236, P2118 THROTTLE CONTROL MOTOR › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, the ECM enters fail-safe mode and the MIL lights up.
          Engine operating condition in fail-safe mode
  ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring.

# [EC-571] DTC P1236, P2118 THROTTLE CONTROL MOTOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch ON and wait at least 2 seconds.
2. Start engine and let it idle for 5 seconds.
3. Check DTC.
4. If DTC is detected, go to EC-576, "Diagnostic Procedure" .

# [EC-571] DTC P1236, P2118 THROTTLE CONTROL MOTOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-572] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1668E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ETC3B1-01; BATTERY; : DETECTABLE LINE FOR DTC; 15A; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; 87; POWER; DISTRIBUTION; REFER TO PG-POWER.; ENGINE; MODULE; THROTTLE; ROOM); CONTROL; E8; E9; MOTOR RELAY; 47; 42; OR; R/W; ELECTRIC THROTTLE; OPENT; → CLOSE; CONTROL ACTUATOR; (BANK 1); (THROTTLE CONTROL; MOTOR); F57; E12; F1; F3; BR; 25; MOTRLY; VMOT-B1; VMOT-B2; MOTOR2-B1; MOTOR1-B1; ECM; F110; F111; 37;

# [EC-572] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1668E, text continued: 36; 35; 34; 33; 52; 51; 50; 49; 48; 46; 45; 44; 43; 41; 40; 39; 38; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; GY; 13; 17; 21; 29; 61; 65; 69; 73; 77; 81; 85; 89; 93; 10; 14; 18; 22; 26;
[Wiring diagram TBWT1668E, text continued: 30; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 19; 23; 24; 27; 31; 64; 63; 68; 67; 71; 75; 79; 80; 84; 83; 88; 91; 92; 95; 12; 16; 20; 28; 32; 72; 76; 96.]

# [EC-573] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 2 | G | Throttle control motor (Open) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | [Figure PBIB3539E] 0 - 14V★ |
| 2 | G | Throttle control motor (Open) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | [Figure PBIB3540E] 0 - 14V★ |

# [EC-573] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 3 | R/W | Throttle control motor relay power supply (bank 1) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |
| 4 | BR | Throttle control motor (Close) (bank 1) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: In the middle of releasing operation | [Figure PBIB3541E] 0 - 14V★ |

# [EC-573] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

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

# [EC-574] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1669E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ETC3B2-01; BATTERY; : DETECTABLE LINE FOR DTC; 15A; IPDM E/R; (INTELLIGENT; : NON-DETECTABLE LINE FOR DTC; 87; POWER; DISTRIBUTION; REFER TO PG-POWER.; ENGINE; MODULE; THROTTLE; ROOM); CONTROL; E8; E9; MOTOR RELAY; 47; 42; OR; R/W; ELECTRIC THROTTLE; OPENT; → CLOSE; CONTROL ACTUATOR; (BANK 2); (THROTTLE CONTROL; MOTOR); F65; E12; F1; F3; L/B; PU/W; 25; 49; 50; MOTRLY; VMOT-B1; VMOT-B2; MOTOR2-B2; MOTOR1-B2; ECM;

# [EC-574] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1669E, text continued: F110; F111; 37; 36; 35; 34; 33; 52; 51; 48; 46; 45; 44; 43; 41; 40; 39; 38; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; GY; 13; 17; 21; 29; 61; 65; 69; 73; 77; 81; 85; 89; 93; 10; 14; 18; 23;
[Wiring diagram TBWT1669E, text continued: 22; 26; 30; 62; 66; 70; 74; 78; 82; 86; 90; 94; 11; 15; 19; 24; 27; 31; 64; 63; 68; 67; 71; 75; 79; 80; 84; 83; 88; 91; 92; 95; BR; 12; 16; 20; 28; 32; 72; 76; 96.]

# [EC-575] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 3 | R/W | Throttle control motor relay power supply (bank 1) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |
| 25 | OR | Throttle control motor relay | [Ignition switch: OFF] | BATTERY VOLTAGE (11 - 14V) |
| 25 | OR | Throttle control motor relay | [Ignition switch: ON] | 0 - 1.0V |

# [EC-575] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 49 | L/B | Throttle control motor (Close) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: In the middle of releasing operation | [Figure PBIB3541E] 0 - 14V★ |

# [EC-575] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 50 | PU/W | Throttle control motor (Open) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully depressed | [Figure PBIB3539E] 0 - 14V★ |
| 50 | PU/W | Throttle control motor (Open) (bank 2) | [Ignition switch: ON] • Engine stopped • Shift lever: D (A/T) or 1st (M/T) • Accelerator pedal: Fully released | [Figure PBIB3540E] 0 - 14V★ |

# [EC-575] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 52 | R/W | Throttle control motor relay power supply (bank 2) | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3541E. Text in the figure: 500μSec/div; 5V/div.]
[Figure PBIB3539E. Text in the figure: 500μSec/div; 5V/div.]
[Figure PBIB3540E. Text in the figure: 500μSec/div; 5V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-576] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"    .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"    .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

# [EC-577] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Diagnostic Procedure › 2. CHECK THROTTLE CONTROL MOTOR OUTPUT SIGNAL CIRCUIT FOR OPEN OR SHORT — 2007 350Z service manual, Engine Control System

1. Disconnect electric throttle control actuator harness connector.
[Figure PBIB3504E.]
    1. Electric throttle control acutator    2. Electric throttle control acutator
        (bank 1)    (bank 2)
2. Disconnect ECM harness connector.
3. Check harness continuity between the following terminals. Refer to Wiring Diagram.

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

4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace.

# [EC-577] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Diagnostic Procedure › 3. CHECK THROTTLE CONTROL MOTOR — 2007 350Z service manual, Engine Control System

Refer to EC-579, "Component Inspection" . OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 5.

# [EC-577] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Diagnostic Procedure › 4. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> GO TO 5.
  NG    >> Repair or replace harness or connectors.

# [EC-578] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Diagnostic Procedure › 5. REPLACE ELECTRIC THROTTLE CONTROL ACTUATOR — 2007 350Z service manual, Engine Control System

1. Replace the electric throttle control actuator.
2. Perform EC-77, "Throttle Valve Closed Position Learning" .
3. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

# [EC-579] DTC P1236, P2118 THROTTLE CONTROL MOTOR › Component Inspection › THROTTLE CONTROL MOTOR — 2007 350Z service manual, Engine Control System

1. Disconnect electric throttle control actuator harness connector.
2. Check resistance between terminals 1 and 2.
[Figure PBIB3581E. Text in the figure: COFF; LOFF; T.S.; 123456; 321; Bank 1; Bank 2.]
        **Resistance: Approximately 1 - 15 Ω [at 25 °C (77°F)]**
3. If NG, replace electric throttle control actuator and go to next step.
4. Perform EC-77, "Throttle Valve Closed Position Learning"  .
5. Perform EC-77, "Idle Air Volume Learning"  .
