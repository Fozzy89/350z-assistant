# [EC-628 to EC-632] DTC P1805 BRAKE SWITCH — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-628 to EC-632 (EC.pdf pages 628–632), parts group 25320, Revision: 2006 November.

In this file: Description (EC-628); CONSULT-III Reference Value in Data Monitor Mode (EC-628); On Board Diagnosis Logic (EC-628); DTC Confirmation Procedure (EC-628); Wiring Diagram (EC-629); Diagnostic Procedure (EC-630); Component Inspection (EC-632).

# [EC-628] DTC P1805 BRAKE SWITCH › Description — 2007 350Z service manual, Engine Control System

Brake switch signal is applied to the ECM through the stop lamp switch when the brake pedal is depressed. This signal is used mainly to decrease the engine speed when the vehicle is driving.

# [EC-628] DTC P1805 BRAKE SWITCH › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| BRAKE SW | • Ignition switch: ON | Brake pedal: Fully released | OFF |
| BRAKE SW | • Ignition switch: ON | Brake pedal: Slightly depressed | ON |

# [EC-628] DTC P1805 BRAKE SWITCH › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**The MIL will not light up for this self-diagnosis.**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1805 1805 | Brake switch | A brake switch signal is not sent to ECM for extremely long time while the vehicle is driving. | • Harness or connectors (The stop lamp switch circuit is open or shorted.) • Stop lamp switch |

# [EC-628] DTC P1805 BRAKE SWITCH › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, the ECM enters fail-safe mode.
          Engine operating condition in fail-safe mode
  ECM controls the electric throttle control actuator by regulating the throttle opening to a small range. Therefore, acceleration will be poor.

| Vehicle condition | Driving condition |
|---|---|
| When engine is idling | Normal |
| When accelerating | Poor acceleration |

# [EC-628] DTC P1805 BRAKE SWITCH › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Fully depress the brake pedal for at least 5 seconds.
3. Erase the DTC with CONSULT-III.
4. Check 1st trip DTC.
5. If 1st trip DTC is detected, go to EC-630, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-629] DTC P1805 BRAKE SWITCH › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1663E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-BRK/SW-01; BATTERY; 10A; FUSE BLOCK; REFER TO PG-POWER.; 20; (J/B); E101; 8C; 1: DETECTABLE LINE FOR DTC; R/Y; : NON-DETECTABLE LINE FOR DTC; STOP; DEPRESSED; LAMP; SWITCH; RELEASED; E111; P/L; E108; 42G; M15; 122; BRAKE; ECM; M71; REFER TO THE FOLLOWING.; 97; 101105; 109; 113; 117; 121; 125; -SUPER MULTIPLE; 98; 102; 2106; 110; 114; 118; 126; JUNCTION (SMJ); 99; 103107;
[Wiring diagram TBWT1663E, text continued: 1115; 119; 123; 127; H.S.; -FUSE BLOCK-JUNCTION; 100104108112116; 120; 124; 128; GY; BOX (J/B).]

# [EC-630] DTC P1805 BRAKE SWITCH › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 122 | P/L | Stop lamp switch | [Ignition switch: OFF] • Brake pedal: Fully released | 0V |
| 122 | P/L | Stop lamp switch | [Ignition switch: OFF] • Brake pedal: Slightly depressed | BATTERY VOLTAGE (11 - 14V) |

# [EC-630] DTC P1805 BRAKE SWITCH › Diagnostic Procedure › 1. CHECK STOP LAMP SWITCH CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check the stop lamp when depressing and releasing the brake pedal.

| Brake pedal | Stop lamp |
|---|---|
| Fully released | Not illuminated |
| Slightly depressed | Illuminated |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 2.

# [EC-630] DTC P1805 BRAKE SWITCH › Diagnostic Procedure › 2. CHECK STOP LAMP SWITCH POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect stop lamp switch harness connector.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]
2. Check voltage between stop lamp switch terminal 3 and ground with CONSULT-III or tester.
[Figure PBIB2309E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [EC-631] DTC P1805 BRAKE SWITCH › Diagnostic Procedure › 3. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• 10A fuse
• Fuse block (J/B) connector E101
• Harness for open and short between stop lamp switch and fuse
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-631] DTC P1805 BRAKE SWITCH › Diagnostic Procedure › 4. CHECK STOP LAMP SWITCH INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Disconnect stop lamp switch harness connector.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]
3. Check harness continuity between ECM terminal 122 and stop lamp switch terminal 4. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-631] DTC P1805 BRAKE SWITCH › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness for open or short between ECM and stop lamp switch
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-631] DTC P1805 BRAKE SWITCH › Diagnostic Procedure › 6. CHECK STOP LAMP SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-632, "Component Inspection" . OK or NG
  OK    >> GO TO 7.
  NG    >> Replace stop lamp switch.

# [EC-631] DTC P1805 BRAKE SWITCH › Diagnostic Procedure › 7. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-632] DTC P1805 BRAKE SWITCH › Component Inspection › STOP LAMP SWITCH — 2007 350Z service manual, Engine Control System

1. Disconnect stop lamp switch harness connector.
[Figure PBIB1282E. Text in the figure: ASCD clutch; Stop lamp]; switch; pedal; Clutch; AŚCD brake; Brake..]
2. Check continuity between stop lamp switch terminals 3 and 4 under the following conditions.
[Figure PBIB2310E. Text in the figure: DISCONNECT; T.S.]

| Conditions | Continuity |
|---|---|
| Brake pedal: Fully released | Should not exist |
| Brake pedal: Slightly depressed | Should exist |

3. If NG, adjust stop lamp switch installation, refer to BR-7, "BRAKE PEDAL" , and perform step 2 again.
