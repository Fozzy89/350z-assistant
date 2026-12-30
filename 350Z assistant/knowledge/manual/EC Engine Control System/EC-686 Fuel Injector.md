# [EC-686 to EC-690] FUEL INJECTOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-686 to EC-690 (EC.pdf pages 686–690), parts group 16600, Revision: 2006 November.

In this file: Component Description (EC-686); CONSULT-III Reference Value in Data Monitor Mode (EC-686); Wiring Diagram (EC-687); Diagnostic Procedure (EC-688); Component Inspection (EC-690); Removal and Installation (EC-690).

# [EC-686] FUEL INJECTOR › Component Description — 2007 350Z service manual, Engine Control System

The fuel injector is a small, precise solenoid valve. When the ECM supplies a ground to the fuel injector circuit, the coil in the fuel injector is energized. The energized coil pulls the ball valve back and allows fuel to flow through the fuel injector into the intake manifold. The amount of fuel injected depends upon the fuel injection pulse duration. Pulse duration is the length of time the fuel injector remains open. The ECM controls the injection pulse duration based on engine fuel needs.
[Figure SEF375Z. Text in the figure: Ball valve; O-ring.]

Everyday words: injector not firing, injector pulse.

# [EC-686] FUEL INJECTOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| B/FUEL SCHDL | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . |
| INJ PULSE-B1 INJ PULSE-B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | 2.0 - 3.0 msec |
| INJ PULSE-B1 INJ PULSE-B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,000 rpm | 1.9 - 2.9 msec |

Everyday words: injector not firing, injector pulse.

# [EC-687] FUEL INJECTOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1678E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-INJECT-01; IGNITION SWITCH; ON OR START; FUSE BLOCK; 10A; (J/B); REFER TO PG-POWER.; M4; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; 15A; M72; TH; P/L; F102; FUEL; INJECTOR; NO.1; NO.3; NO.5; NO.2; NO.4; NO.6; F52; F53; F54; F66; F67; F68; G/Y; R/B; W/B; BR; Y/R; L/R; 89; 81; 86; 85; 90; 82; INJ#1; INJ#3; INJ#5; INJ#2;

Everyday words: injector not firing, injector pulse.

# [EC-687] FUEL INJECTOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1678E, text continued: INJ#4; INJ#6; ECM; F111; REFER TO THE FOLLOWING.; GY; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); 49; 53; 57; 61; 65; 69; 73; 77; 93; 50; 54; 58; 62; 66; 70; 74; 78; 94; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; H.S.; 52; 56; 60; 64;
[Wiring diagram TBWT1678E, text continued: 68; 72; 76; 80; 84; 88; 92; 96.]

# [EC-688] FUEL INJECTOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 81 | R/B | Fuel injector No. 3 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |
| 82 | L/R | Fuel injector No. 6 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-688] FUEL INJECTOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 85 | BR | Fuel injector No. 2 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |
| 86 | W/B | Fuel injector No. 5 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-688] FUEL INJECTOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 89 | G/Y | Fuel injector No. 1 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |
| 90 | Y/R | Fuel injector No. 4 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-688] FUEL INJECTOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 81 82 85 86 89 90 | R/B L/R BR W/B G/Y Y/R | Fuel injector No. 3 Fuel injector No. 6 Fuel injector No. 2 Fuel injector No. 5 Fuel injector No. 1 Fuel injector No. 4 | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3556E] BATTERY VOLTAGE (11 - 14V)★ |

[Figure PBIB3555E. Text in the figure: 50mSec/div; 10V/div.]
[Figure PBIB3556E. Text in the figure: 50mSec/div; 10V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-688] FUEL INJECTOR › Diagnostic Procedure › 1. INSPECTION START — 2007 350Z service manual, Engine Control System

Turn ignition switch to START.
**Is any cylinder ignited?**
Yes or No
  Yes    >> GO TO 2.
  No    >> GO TO 3.

Everyday words: injector not firing, injector pulse.

# [EC-688] FUEL INJECTOR › Diagnostic Procedure › 2. CHECK OVERALL FUNCTION — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Start engine.
2. Perform “POWER BALANCE” in “ACTIVE TEST” mode with CONSULT-III.
3. Make sure that each circuit produces a momentary engine speed drop.
  **Without CONSULT-III**
1. Start engine and let it idle.
2. Listen to each fuel injector operating sound.
[Figure PBIB3332E. Text in the figure: At idle; Suitable; tool; Click.]
        **Clickng sound should be heard.**
OK or NG
  OK    >> INSPECTION END.
  NG    >> GO TO 3.

Everyday words: injector not firing, injector pulse.

# [EC-689] FUEL INJECTOR › Diagnostic Procedure › 3. CHECK FUEL INJECTOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect fuel injector harness connector.
[Figure PBIB3512E.]
        1    : Ignition coil No.5 (with power transistor)
        2    : Ignition col No.3 (with power transistor)
        3    : Ignition coil No.1 (with power transistor)
        4    : Condenser
        5    : Fuel injector No.3
        6    : Fuel injector No.1
        7    : Fuel injector No.2
        8    : Fuel injector No.4
        9    : Ignition coil No.2 (with power transistor)
        10 : Ignition coil No.4 (with power transistor)
        11 : Ignition coil No.6 (with power transistor)
        12 : Fuel injector No.6
        13 : Fuel injector No.5
3. Turn ignition switch ON.
4. Check voltage between fuel injector terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0582E. Text in the figure: 日Q酒; DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

Everyday words: injector not firing, injector pulse.

# [EC-689] FUEL INJECTOR › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors M72, F102
• Fuse block (J/B) connector M4
• 10A fuse
• Harness for open or short between fuel injector and fuse
        >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: injector not firing, injector pulse.

# [EC-689] FUEL INJECTOR › Diagnostic Procedure › 5. CHECK FUEL INJECTOR OUTPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between fuel injector terminal 2 and ECM terminals 81, 82, 85, 86, 89, 90. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 6.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: injector not firing, injector pulse.

# [EC-690] FUEL INJECTOR › Diagnostic Procedure › 6. CHECK FUEL INJECTOR — 2007 350Z service manual, Engine Control System

Refer to EC-690, "Component Inspection" . OK or NG
  OK    >> GO TO 7.
  NG    >> Replace malfunctioning fuel injector.

Everyday words: injector not firing, injector pulse.

# [EC-690] FUEL INJECTOR › Diagnostic Procedure › 7. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

Everyday words: injector not firing, injector pulse.

# [EC-690] FUEL INJECTOR › Component Inspection › FUEL INJECTOR — 2007 350Z service manual, Engine Control System

1. Disconnect fuel injector harness connector.
2. Check resistance between terminals as shown in the figure.
[Figure PBIB1727E. Text in the figure: DISCONNECT; T.S..]
        **Resistance: 11.1 - 14.3Ω [at 10 - 60°C (50 - 140°F)]**

Everyday words: injector resistance ohms test, injector not firing, injector pulse.

# [EC-690] FUEL INJECTOR › Removal and Installation › FUEL INJECTOR — 2007 350Z service manual, Engine Control System

Refer to EM-34, "FUEL INJECTOR AND FUEL TUBE" .

Everyday words: injector not firing, injector pulse.
