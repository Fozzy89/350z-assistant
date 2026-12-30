# [EC-684 to EC-685] ELECTRICAL LOAD SIGNAL — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-684 to EC-685 (EC.pdf pages 684–685), parts group 25350, Revision: 2006 November.

In this file: Description (EC-684); CONSULT-III Reference Value in Data Monitor Mode (EC-684); Diagnostic Procedure (EC-684).

# [EC-684] ELECTRICAL LOAD SIGNAL › Description — 2007 350Z service manual, Engine Control System

The electrical load signal (Headlamp switch signal, rear window defogger switch signal, etc.) is transferred through the CAN communication line from BCM to ECM via IPDM E/R.

# [EC-684] ELECTRICAL LOAD SIGNAL › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| LOAD SIGNAL | • Ignition switch: ON | Rear window defogger switch: ON and/ or lighting switch: 2nd position | ON |
| LOAD SIGNAL | • Ignition switch: ON | Rear window defogger switch and lighting switch: OFF | OFF |
| HEATER FAN SW | • Engine: After warming up, idle the engine | Heater fan switch: ON | ON |
| HEATER FAN SW | • Engine: After warming up, idle the engine | Heater fan switch: OFF | OFF |

# [EC-684] ELECTRICAL LOAD SIGNAL › Diagnostic Procedure › 1. CHECK LOAD SIGNAL CIRCUIT OVERALL FUNCTION-I — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Connect CONSULT-III and select “DATA MONITOR” mode.
3. Select “LOAD SIGNAL” and check indication under the following conditions.

| Condition | Indication |
|---|---|
| Rear window defogger switch: ON | ON |
| Rear window defogger switch: OFF | OFF |

OK or NG
  OK    >> GO TO 2.
  NG    >> GO TO 4.

# [EC-684] ELECTRICAL LOAD SIGNAL › Diagnostic Procedure › 2. CHECK LOAD SIGNAL CIRCUIT OVERALL FUNCTION-II — 2007 350Z service manual, Engine Control System

Check “LOAD SIGNAL” indication under the following conditions.

| Condition | Indication |
|---|---|
| Lighting switch: ON at 2nd position | ON |
| Lighting switch: OFF | OFF |

OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 5.

# [EC-684] ELECTRICAL LOAD SIGNAL › Diagnostic Procedure › 3. CHECK HEATER FAN SIGNAL CIRCUIT OVERALL FUNCTION — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
Check “HEATER FAN SW” in “DATA MONITOR” mode with CONSULT-III under the following conditions.

| Condition | Indication |
|---|---|
| Heater fan: Operating | ON |
| Heater fan: Not operating | OFF |

OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 6.

# [EC-685] ELECTRICAL LOAD SIGNAL › Diagnostic Procedure › 4. CHECK REAR WINDOW DEFOGGER SYSTEM — 2007 350Z service manual, Engine Control System

Refer to GW-56, "REAR WINDOW DEFOGGER" .
        **>> INSPECTION END**

# [EC-685] ELECTRICAL LOAD SIGNAL › Diagnostic Procedure › 5. CHECK HEADLAMP SYSTEM — 2007 350Z service manual, Engine Control System

Refer to LT-5, "HEADLAMP (FOR USA)"  or LT-32, "HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYS- TEM -" .
        **>> INSPECTION END**

# [EC-685] ELECTRICAL LOAD SIGNAL › Diagnostic Procedure › 6. CHECK HEATER FAN CONTROL SYSTEM — 2007 350Z service manual, Engine Control System

Refer to ATC-33, "TROUBLE DIAGNOSIS" .
        **>> INSPECTION END**
