# [AT-162 to AT-165] MAIN POWER SUPPLY AND GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-162 to AT-165 (AT.pdf pages 162–165), parts group 00100, Revision: 2006 November.

In this file: Wiring Diagram — AT — MAIN (AT-162); Diagnostic Procedure (AT-163).

# [AT-162] MAIN POWER SUPPLY AND GROUND CIRCUIT › Wiring Diagram — AT — MAIN — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0440E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-MAIN-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; BATTERY; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; 10A; POWER; DISTRIBUTION; REFER TO PG-POWER.; 32; 83; MODULE; ENGINE ROOM); 26; E7; Y/R; E12; E10; F3; F1; GY; 10; STANDBY; VIGN; TCM; SUPPLY-1; SUPPLY-2; (TRANSMISSION; A/T ASSEMBLY; CONTROL MODULE); F6; GND-1; GND-2; F502; F504; 21; 22; F23; F61; 23; 20; 19;
[Wiring diagram TCWT0440E, text continued: 18; 17; 31; 30; 29; 2827; 25; 24; H.S.; 2122; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-163] MAIN POWER SUPPLY AND GROUND CIRCUIT › Wiring Diagram — AT — MAIN (continued) — 2007 350Z service manual, Automatic Transmission

TCM terminals and data are reference value. Measured between each terminal and ground.

| Terminal | Wire color | Item | Condition |  | Data (Approx.) |
|---|---|---|---|---|---|
| 1 | G | Power supply (Memory back-up) | Always |  | Battery voltage |
| 2 | G | Power supply (Memory back-up) | Always |  | Battery voltage |
| 5 | B | Ground | Always |  | 0 V |
| 6 | Y/R | Power supply |  | — | Battery voltage |
| 6 | Y/R | Power supply |  | — | 0 V |
| 10 | B | Ground | Always |  | 0 V |

# [AT-163] MAIN POWER SUPPLY AND GROUND CIRCUIT › Diagnostic Procedure › 1. CHECK TCM POWER SOURCE STEP 1 — 2007 350Z service manual, Automatic Transmission

1. Turn ignition switch OFF.
[Figure SCIA2104E. Text in the figure: DISCONNECT; A/T assembly harness; connector; T.S.; (Vehicle side); 1,2,6.]
2. Disconnect A/T assembly harness connector.
3. Check voltage between A/T assembly harness connector and ground.

| Item | Connector | Terminal | Voltage (Approx.) |
|---|---|---|---|
| TCM | F6 | 1 – Ground | Battery voltage |
| TCM | F6 | 2 – Ground | Battery voltage |
| TCM | F6 | 6 – Ground | 0 V |

OK or NG
  OK    >> GO TO 2.
  NG    >> GO TO 3.

# [AT-163] MAIN POWER SUPPLY AND GROUND CIRCUIT › Diagnostic Procedure › 2. CHECK TCM POWER SOURCE STEP 2 — 2007 350Z service manual, Automatic Transmission

1. Disconnect A/T assembly harness connector.
[Figure SCIA2105E. Text in the figure: A/T assembly; DISCONNECT; harness conñector]; T.S.; (Vehiclę side); 1,2,6.]
2. Turn ignition switch ON.
3. Check voltage between A/T assembly harness connector and ground.

| Item | Connector | Terminal | Voltage (Approx.) |
|---|---|---|---|
| TCM | F6 | 1 – Ground | Battery voltage |
| TCM | F6 | 2 – Ground | Battery voltage |
| TCM | F6 | 6 – Ground | Battery voltage |

OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 3.

# [AT-164] MAIN POWER SUPPLY AND GROUND CIRCUIT › Diagnostic Procedure › 3. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check the following.
• Harness for short or open between battery and A/T assembly harness connector terminals 1, 2
• Harness for short or open between ignition switch and A/T assembly harness connector terminal 6
• 10 A fuse (No. 32, located in the fuse and fusible link block) and 10 A fuse (No. 83, located in the IPDM E/ R)
• Ignition switch, Refer to PG-4, "POWER SUPPLY ROUTING CIRCUIT" .
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace damaged parts.

# [AT-164] MAIN POWER SUPPLY AND GROUND CIRCUIT › Diagnostic Procedure › 4. CHECK TCM GROUND CIRCUIT — 2007 350Z service manual, Automatic Transmission

1. Turn ignition switch OFF.
2. Disconnect A/T assembly harness connector.
3. Check continuity between A/T assembly harness connector terminals and ground.
[Figure SCIA2106E. Text in the figure: DISCONNECT; COFF; A/T assembly harness; T.S.; connector (Vęhicle side); 5,10.]

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| TCM | F6 | 5, 10 – Ground | Yes |

    If OK, check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 5.
  NG    >> Repair open circuit or short to ground or short to power
          in harness or connectors.

# [AT-164] MAIN POWER SUPPLY AND GROUND CIRCUIT › Diagnostic Procedure › 5. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check A/T assembly harness connector pin terminals for damage or loose connection with harness connector. OK or NG
  OK    >> GO TO 6.
  NG    >> Repair or replace damaged parts.

# [AT-164] MAIN POWER SUPPLY AND GROUND CIRCUIT › Diagnostic Procedure › 6. PERFORM SELF-DIAGNOSIS — 2007 350Z service manual, Automatic Transmission

Perform self-diagnosis. Refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" . OK or NG
  **OK    >> INSPECTION END**
  NG-1 >> Self-diagnosis does not activate: GO TO 7. NG-2 >> DTC is displayed: Check the malfunctioning system. Refer to AT-86, "SELF-DIAGNOSTIC
          RESULT MODE" .

# [AT-165] MAIN POWER SUPPLY AND GROUND CIRCUIT › Diagnostic Procedure › 7. CHECK TERMINAL CORD ASSEMBLY — 2007 350Z service manual, Automatic Transmission

1. Remove control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Disconnect A/T assembly harness connector and TCM connector.
3. Check continuity between A/T assembly harness connector terminals and TCM connector terminals.
[Figure SCIA5464E. Text in the figure: DISCONNECT; COFF; T.S.; A/T assembly harness; TCM connector; connector (Unit side); (Terminal cord side); 910; 1,2,6; 4,9,10.]

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| A/T assembly harness connector | F6 | 1 | Yes |
| TCM connector | F502 | 9 | Yes |
| A/T assembly harness connector | F6 | 2 | Yes |
| TCM connector | F502 | 10 | Yes |
| A/T assembly harness connector | F6 | 6 | Yes |
| TCM connector | F502 | 4 | Yes |

(NOT THE END: step 4 and the rest are on [AT-165]. Search for them before giving this procedure.)

# [AT-165] MAIN POWER SUPPLY AND GROUND CIRCUIT › Diagnostic Procedure › 7. CHECK TERMINAL CORD ASSEMBLY (continued) — 2007 350Z service manual, Automatic Transmission

(Steps 1 to 3 come before this, on [AT-165].)

4. Check continuity between A/T assembly harness connector terminals and TCM connector terminals.
[Figure SCIA5465E. Text in the figure: DISCONNECT; T.S.; A/T assembly harness; TCM connector; connector (Unit side); (Terminal cord side); 2122.]

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| A/T assembly harness connector | F6 | 5 | Yes |
| TCM connector | F504 | 21 | Yes |
| A/T assembly harness connector | F6 | 10 | Yes |
| TCM connector | F504 | 22 | Yes |

5. If OK, check harness for short to ground and short to power.
OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Replace open circuit or short to ground and short to power in harness or connectors.
