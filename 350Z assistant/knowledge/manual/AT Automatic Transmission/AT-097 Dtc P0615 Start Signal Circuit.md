# [AT-97 to AT-100] DTC P0615 START SIGNAL CIRCUIT — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-97 to AT-100 (AT.pdf pages 97–100), parts group 25230, Revision: 2006 November.

In this file: Description (AT-97); CONSULT-III Reference Value (AT-97); On Board Diagnosis Logic (AT-97); Possible Cause (AT-97); DTC Confirmation Procedure (AT-97); Wiring Diagram — AT — STSIG (AT-98); Diagnostic Procedure (AT-99).

# [AT-97] DTC P0615 START SIGNAL CIRCUIT › Description — 2007 350Z service manual, Automatic Transmission

Prohibits cranking other at “P” or “N” position.

# [AT-97] DTC P0615 START SIGNAL CIRCUIT › CONSULT-III Reference Value — 2007 350Z service manual, Automatic Transmission

| Item name | Condition | Display value |
|---|---|---|
| STARTER RELAY | Selector lever in “N” and “P” positions. | ON |
| STARTER RELAY | Selector lever in other positions. | OFF |

# [AT-97] DTC P0615 START SIGNAL CIRCUIT › On Board Diagnosis Logic — 2007 350Z service manual, Automatic Transmission

• This is not an OBD-II self-diagnostic item.
• Diagnostic trouble code “P0615 STARTER RELAY/CIRC” with CONSULT-III or 14th judgment flicker without CONSULT-III is detected when starter relay is switched ON other than at “P” or “N” position. (Or when switched OFF at “P” or “N” position.)

# [AT-97] DTC P0615 START SIGNAL CIRCUIT › Possible Cause — 2007 350Z service manual, Automatic Transmission

• Harness or connectors (Starter relay and TCM circuit is open or shorted.)
• Starter relay circuit

# [AT-97] DTC P0615 START SIGNAL CIRCUIT › DTC Confirmation Procedure — 2007 350Z service manual, Automatic Transmission

**NOTE:**
**If “DTC Confirmation Procedure” has been previously performed, always turn ignition switch OFF and wait at least 10 seconds before performing the next test.**
After the repair, perform the following procedure to confirm the malfunction is eliminated.
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Select “ECU INPUT SIGNALS” or “MAIN SIGNALS” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III.
3. Touch “START”.
4. Start engine.
5. Vehicle start for at least 2 consecutive seconds.
6. If DTC is detected, go to AT-99, "Diagnostic Procedure" .

# [AT-98] DTC P0615 START SIGNAL CIRCUIT › Wiring Diagram — AT — STSIG — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0438E. Text read from the wiring diagram (labels only, connections are in the drawing): AT-STSIG-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; : WITH VDC SYSTEM, NAVIGATION SYSTEM OR TELEPHONE; : WITHOUT VDC SYSTEM, NAVIGATION SYSTEM AND TELEPHONE; CPU; IPDM E/R; PNP SW; OR; (INTELLIGENT; GND; STARTER; POWER; DISTRIBUTION; MODULE; REFER TO; ENGINE ROOM); PG-POWER.; RELAY; E4; E9; 50; 53; GY/R; B/Y; W/R; TO SC-START; E10; F1; F3; F103; F151; A/T; B113; START; TCM; (TRANSMISSION; ASSEMBLY; -RLY; CONTROL; F6; MODULE); F502; F152; E43;

# [AT-98] DTC P0615 START SIGNAL CIRCUIT › Wiring Diagram — AT — STSIG (continued) — 2007 350Z service manual, Automatic Transmission

[Wiring diagram TCWT0438E, text continued: B102; NT; 52; 51; 49; 48; 47; 46; 45; 60; 59; 58; 57; 56; 55; 54; H.S.; GY; 10; *: THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION..]

# [AT-99] DTC P0615 START SIGNAL CIRCUIT › Wiring Diagram — AT — STSIG (continued) — 2007 350Z service manual, Automatic Transmission

TCM terminals and data are reference value. Measured between each terminal and ground.

| Terminal | Wire color | Item | Condition |  | Data (Approx.) |
|---|---|---|---|---|---|
| 9 | GY/R | Starter relay |  | Selector lever in “N” and “P” positions. | Battery voltage |
| 9 | GY/R | Starter relay |  | Selector lever in other positions. | 0 V |

# [AT-99] DTC P0615 START SIGNAL CIRCUIT › Diagnostic Procedure › 1. CHECK STARTER RELAY — 2007 350Z service manual, Automatic Transmission

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELECTION FROM MENU” in “DATA MONITOR” mode for “TRANSMISSION” with CONSULT-III and check monitor “STARTER RELAY” ON/OFF.

| Item name | Condition | Display value |
|---|---|---|
| STARTER RELAY | Selector lever in “N” and “P” positions. | ON |
| STARTER RELAY | Selector lever in other positions. | OFF |

    **Without CONSULT-III**
1. Turn ignition switch ON.
2. Check voltage between the IPDM E/R connector and ground.
[Figure SCIA2103E. Text in the figure: CONNECT; IPDM E/R; connector; H.S.; (Vehicle side).]

| Item | Connector | Terminal | Shift position | Voltage (Approx.) |
|---|---|---|---|---|
| Starter relay | E9 | 53 – Ground | “N”, “P” | Battery voltage |
| Starter relay | E9 | 53 – Ground | Other positions | 0 V |

OK or NG

# [AT-99] DTC P0615 START SIGNAL CIRCUIT › Diagnostic Procedure › 1. CHECK STARTER RELAY (continued) — 2007 350Z service manual, Automatic Transmission

OK    >> GO TO 5.
  NG    >> GO TO 2.

# [AT-99] DTC P0615 START SIGNAL CIRCUIT › Diagnostic Procedure › 2.  CHECK HARNESS BETWEEN A/T ASSEMBLY HARNESS CONNECTOR AND IPDM E/R CONNEC- TOR — 2007 350Z service manual, Automatic Transmission

1. Turn ignition switch OFF.
2. Disconnect A/T assembly harness connector and IPDM E/R connector.
3. Check continuity between A/T assembly harness connector and IPDM E/R connector.
[Figure SCIA5439E. Text in the figure: DISCONNECT; COFF; T.S.; A/T assembly harness; connector; IPDM E/R connector; (Vehicle side).]

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| A/T assembly harness connector | F6 | 9 | Yes |
| IPDM E/R connector | E9 | 53 | Yes |

4. If OK, check harness for short to ground and short to power.
5. Reinstall any part removed.
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair open circuit or short to ground or short to power
          in harness or connectors.

# [AT-100] DTC P0615 START SIGNAL CIRCUIT › Diagnostic Procedure › 3. CHECK TERMINAL CORD ASSEMBLY — 2007 350Z service manual, Automatic Transmission

1. Remove control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temperature Sensor 2" .
2. Disconnect A/T assembly harness connector and TCM connector.
3. Check continuity between A/T assembly harness connector terminal and TCM connector terminal.
[Figure SCIA5440E. Text in the figure: DISCONNECT; T.S.; A/T assembly harness; TCM connector; connector; (Unit side); (Terminal cord side).]

| Item | Connector | Terminal | Continuity |
|---|---|---|---|
| A/T assembly harness connector | F6 | 9 | Yes |
| TCM connector | F502 | 8 | Yes |

4. If OK, check harness for short to ground and short to power.
5. Reinstall any part removed.
OK or NG
  OK    >> GO TO 4.
  NG    >> Replace open circuit or short to ground and short to
          power in harness or connectors.

# [AT-100] DTC P0615 START SIGNAL CIRCUIT › Diagnostic Procedure › 4. DETECT MALFUNCTIONING ITEM — 2007 350Z service manual, Automatic Transmission

Check the following.
• Starter relay, Refer to SC-8, "STARTING SYSTEM" .
• IPDM E/R, Refer to PG-16, "IPDM E/R (INTELLIGENT POWER DISTRIBUTION MODULE ENGINE ROOM)" .
OK or NG
  OK    >> Replace control valve with TCM. Refer to AT-215, "Control Valve with TCM and A/T Fluid Temper-
          ature Sensor 2" .
  NG    >> Repair or replace damaged parts.

# [AT-100] DTC P0615 START SIGNAL CIRCUIT › Diagnostic Procedure › 5. CHECK DTC — 2007 350Z service manual, Automatic Transmission

Perform AT-97, "DTC Confirmation Procedure" . OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.
