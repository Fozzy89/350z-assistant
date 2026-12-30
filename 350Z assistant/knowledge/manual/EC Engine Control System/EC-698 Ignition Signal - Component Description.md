# [EC-698 to EC-708] IGNITION SIGNAL — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-698 to EC-708 (EC.pdf pages 698–708), parts group 22448, Revision: 2006 November. Part 1 of 2 of the topic “IGNITION SIGNAL”.

In this file: Component Description (EC-698); Wiring Diagram (EC-699); Diagnostic Procedure (EC-704).

# [EC-698] IGNITION SIGNAL › Component Description › IGNITION COIL & POWER TRANSISTOR — 2007 350Z service manual, Engine Control System

The ignition signal from the ECM is sent to and amplified by the power transistor. The power transistor turns ON and OFF the ignition coil primary circuit. This ON/OFF operation induces the proper high voltage in the coil secondary circuit.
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

Everyday words: coil pack test, no spark, bad coil.

# [EC-699] IGNITION SIGNAL › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1680E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-IGNSYS-01; BATTERY; I: DETECTABLE LINE FOR DTC; 15A; : NON-DETECTABLE LINE FOR DTC; 77; IPDM E/R; (INTELLIGENT POWER; REFER TO PG-POWER.; DISTRIBUTION MODULE; ENGINE ROOM); ECM; RELAY; 46; 17; 18; BR/Y; W/L; E12; F3; W/L -; - W; TO EC-IGNSYS-03; E10; E108; 80G; F1; M15; CONDENSER; F16; NEXT PAGE; F23; 24; 125; SSOFF; VBR; M71; F110; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 23; 22; 21; 20;

Everyday words: coil pack test, no spark, bad coil.

# [EC-699] IGNITION SIGNAL › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1680E, text continued: 19; E7; 52; 51; 50; 49; 48; 47; 45; E9; 32; 31; 30; 29; 28; 27; 26; 25; GY; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; 13; 33; 37; 41; 97; 101105; 109; 113; 117; 121; 10; 14; 34; 38; 42; 98; 102;
[Wiring diagram TBWT1680E, text continued: 106; 110; 114; 118; 122; 126; 12; 11; 16; 15; 36; 35; 39; 40; 43; 44; 100104 108; 99; 103; 107; 112116120; 111; 115; 119; 123; 124; 127; 128.]

# [EC-700] IGNITION SIGNAL › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

# [EC-701] IGNITION SIGNAL › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1681E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-IGNSYS-02; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; ECM; F110; IGN#1; IGN#3; IGN#5; 20; 12; 15; Y/B; LG/R; PU; PRECEDING; W/L; PAGE; LOOP; WIRE; IGNITION; COIL NO.1; COIL NO.3; COIL NO.5; (WITH; POWER; 000; TRANSISTOR); F55; F56; F15; SPARK; PLUG; EHI; F23; 13; 17; 21; 25; 29; 33; 37; 41; 45; 10; 14;
[Wiring diagram TBWT1681E, text continued: 18; 22; 26; 30; 34; 38; 42; 46; 11; 19; 23; 27; 31; 35; 39; 43; 47; H.S.; GY; 16; 24; 28; 32; 36; 40; 44; 48.]

# [EC-702] IGNITION SIGNAL › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 12 | LG/R | Ignition signal No. 3 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3543E] 0 - 0.2V★ |
| 15 | PU | Ignition signal No. 5 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3543E] 0 - 0.2V★ |

# [EC-702] IGNITION SIGNAL › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 20 | Y/B | Ignition signal No. 1 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3543E] 0 - 0.2V★ |
| 12 15 20 | LG/R PU Y/B | Ignition signal No. 3 Ignition signal No. 5 Ignition signal No. 1 | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3544E] 0.1 - 0.4V★ |

[Figure PBIB3543E. Text in the figure: 50mSec/div; 2V/div.]
[Figure PBIB3544E. Text in the figure: 50mSec/div; 2V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-703] IGNITION SIGNAL › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1682E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-IGNSYS-03; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; ECM; F110; IGN#2; IGN#4; IGN#6; 16; 11; 19; G/B; GY; L/R; TO EC-; IGNSYS-01; IGNITION; COIL NO.2; COIL NO.4; COIL NO.6; (WITH; eee; TRANSISTOR); POWER; 000; F27; F28; F29; SPARK; PLUG; F61; 13; 17; 21; 25; 29; 33; 37; 41; 45; 10; 14; 18; 22; 26;
[Wiring diagram TBWT1682E, text continued: 30; 34; 38; 42; 46; 15; 23; 27; 31; 35; 39; 43; 47; H.S.; 12; 20; 24; 28; 32; 36; 40; 44; 48.]

# [EC-704] IGNITION SIGNAL › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 11 | GY | Ignition signal No. 4 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3543E] 0 - 0.2V★ |
| 16 | G/B | Ignition signal No. 2 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3543E] 0 - 0.2V★ |

# [EC-704] IGNITION SIGNAL › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 19 | L/R | Ignition signal No. 6 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3543E] 0 - 0.2V★ |
| 11 16 19 | GY G/B L/R | Ignition signal No. 4 Ignition signal No. 2 Ignition signal No. 6 | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3544E] 0.1 - 0.4V★ |

[Figure PBIB3543E. Text in the figure: 50mSec/div; 2V/div.]
[Figure PBIB3544E. Text in the figure: 50mSec/div; 2V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-704] IGNITION SIGNAL › Diagnostic Procedure › 1. CHECK ENGINE START — 2007 350Z service manual, Engine Control System

Turn ignition switch OFF and restart engine.
**Is engine running?**
Yes or No
  Yes (With CONSULT-III)>>GO TO 2. Yes (Without CONSULT-III)>>GO TO 3.
  No    >> GO TO 4.

Everyday words: coil pack test, no spark, bad coil.

# [EC-704] IGNITION SIGNAL › Diagnostic Procedure › 2. CHECK OVERALL FUNCTION — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Perform “POWER BALANCE” in “ACTIVE TEST” mode with CONSULT-III.
2. Make sure that each circuit produces a momentary engine speed drop.
OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 10.

Everyday words: coil pack test, no spark, bad coil.

# [EC-705] IGNITION SIGNAL › Diagnostic Procedure › 3. CHECK OVERALL FUNCTION — 2007 350Z service manual, Engine Control System

**Without CONSULT-III**
1. Let engine idle.
2. Read the voltage signal between ECM terminals 11, 12, 15, 16, 19, 20 and ground with an oscilloscope.
[Figure PBIB3584E. Text in the figure: H.S.; 11, 12, 15, 16, 19, 20.]
3. Verify that the oscilloscope screen shows the signal wave as shown below.
    **NOTE:**
    The pulse cycle changes depending on rpm at idle.
[Figure PBIB3543E. Text in the figure: 50mSec/div; 2V/div.]
OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 10.

Everyday words: coil pack test, no spark, bad coil.

# [EC-705] IGNITION SIGNAL › Diagnostic Procedure › 4. CHECK IGNITION COIL POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF, wait at least 10 seconds and then turn ON.
2. Check voltage between ECM terminals 125 and ground with CONSULT-III or tester.
[Figure PBIB3585E. Text in the figure: H.S.; 125.]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 5.
  NG    >> Go to EC-142, "POWER SUPPLY AND GROUND CIR-
          CUIT" .

Everyday words: coil pack test, no spark, bad coil.

# [EC-706] IGNITION SIGNAL › Diagnostic Procedure › 5. CHECK IGNITION COIL POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect condenser harness connector.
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
4. Check voltage between condenser terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0624E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 6.

Everyday words: coil pack test, no spark, bad coil.

# [EC-706] IGNITION SIGNAL › Diagnostic Procedure › 6. CHECK IGNITION COIL POWER SUPPLY CIRCUIT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect IPDM E/R harness connector E7.
3. Check harness continuity between IPDM E/R terminal 17 and condenser terminal 1. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 14.
  NG    >> GO TO 7.

Everyday words: coil pack test, no spark, bad coil.

# [EC-706] IGNITION SIGNAL › Diagnostic Procedure › 7. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E12, F3
• Harness for open or short between IPDM E/R and condenser
        >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: coil pack test, no spark, bad coil.

# [EC-707] IGNITION SIGNAL › Diagnostic Procedure › 8. CHECK CONDENSER GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check harness continuity between condenser terminal 2 and ground. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to power.
OK or NG
  OK    >> GO TO 9.
  NG    >> Repair open circuit or short to power in harness or connectors.

Everyday words: coil pack test, no spark, bad coil.

# [EC-707] IGNITION SIGNAL › Diagnostic Procedure › 9. CHECK CONDENSER — 2007 350Z service manual, Engine Control System

Refer to EC-708, "Component Inspection" . OK or NG
  OK    >> GO TO 10.
  NG    >> Replace condenser.

Everyday words: coil pack test, no spark, bad coil.

# [EC-707] IGNITION SIGNAL › Diagnostic Procedure › 10. CHECK IGNITION COIL POWER SUPPLY CIRCUIT-IV — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Reconnect all harness connectors disconnected.
3. Disconnect ignition coil harness connector.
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
4. Turn ignition switch ON.
5. Check voltage between ignition coil terminal 3 and ground with CONSULT-III or tester.
[Figure PBIB0138E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 11.
  NG    >> Repair open circuit or short to ground or short to power

Everyday words: coil pack test, no spark, bad coil.

# [EC-707] IGNITION SIGNAL › Diagnostic Procedure › 10. CHECK IGNITION COIL POWER SUPPLY CIRCUIT-IV (continued) — 2007 350Z service manual, Engine Control System

in harness or connectors.

# [EC-708] IGNITION SIGNAL › Diagnostic Procedure › 11. CHECK IGNITION COIL GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check harness continuity between ignition coil terminal 2 and ground. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to power.
OK or NG
  OK    >> GO TO 12.
  NG    >> Repair open circuit or short to power in harness or connectors.

Everyday words: coil pack test, no spark, bad coil.

# [EC-708] IGNITION SIGNAL › Diagnostic Procedure › 12. CHECK IGNITION COIL OUTPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Disconnect ECM harness connector.
2. Check harness continuity between ECM terminals 11, 12, 15, 16, 19, 20 and ignition coil terminal 1. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 13.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: coil pack test, no spark, bad coil.

# [EC-708] IGNITION SIGNAL › Diagnostic Procedure › 13. CHECK IGNITION COIL WITH POWER TRANSISTOR — 2007 350Z service manual, Engine Control System

Refer to EC-708, "Component Inspection" . OK or NG
  OK    >> GO TO 14.
  NG    >> Replace malfunctioning ignition coil with power transistor.

Everyday words: coil pack test, no spark, bad coil.

# [EC-708] IGNITION SIGNAL › Diagnostic Procedure › 14. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> Replace IPDM E/R.
  NG    >> Repair open circuit or short to ground or short to power in harness connectors.

Everyday words: coil pack test, no spark, bad coil.
