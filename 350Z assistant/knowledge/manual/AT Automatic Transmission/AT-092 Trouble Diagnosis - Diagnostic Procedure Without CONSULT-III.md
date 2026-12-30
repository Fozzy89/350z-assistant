# [AT-92 to AT-93] TROUBLE DIAGNOSIS — Diagnostic Procedure Without CONSULT-III — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-92 to AT-93 (AT.pdf pages 92–93), parts group 00004, Revision: 2006 November. Part 9 of 9 of the topic “TROUBLE DIAGNOSIS”.

In this file: Diagnostic Procedure Without CONSULT-III (AT-92).

# [AT-92] TROUBLE DIAGNOSIS › Diagnostic Procedure Without CONSULT-III › OBD-II SELF-DIAGNOSTIC PROCEDURE (WITH GST) — 2007 350Z service manual, Automatic Transmission

Refer to EC-125, "Generic Scan Tool (GST) Function" .
**OBD-II SELF-DIAGNOSTIC PROCEDURE (NO TOOLS)**
Refer to EC-62, "Malfunction Indicator Lamp (MIL)" .
**TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS)**
**Description**
When the ignition switch is turned ON, the indicator lamp lights up 2 seconds. As a method for locating the suspect circuit, when the self-diagnostics start signal is input, the memory for the malfunction location is output and A/T CHECK indicator lamp flashes to display the corresponding DTC.

# [AT-92] TROUBLE DIAGNOSIS › Diagnostic Procedure Without CONSULT-III › TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS) › Diagnostic Procedure › 1. CHECK A/T CHECK INDICATOR LAMP — 2007 350Z service manual, Automatic Transmission

1. Start the engine with selector lever in “P” position. Warm engine to normal operating temperature.
2. Turn ignition switch ON and OFF at least twice, then leave it in the OFF position.
3. Wait 10 seconds.
4. Turn ignition switch ON. (Do not start engine.)
Does A/T CHECK indicator lamp come on for about 2 seconds?
  YES    >> GO TO 2.
  NO    >> Go to AT-172, "A/T Check Indicator Lamp Does Not Come On" .

# [AT-92] TROUBLE DIAGNOSIS › Diagnostic Procedure Without CONSULT-III › TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS) › Diagnostic Procedure › 2. JUDGMENT PROCEDURE — 2007 350Z service manual, Automatic Transmission

1. Turn ignition switch OFF.
2. Keep pressing shift lock release button.
3. Move selector lever from “P” to “D” position.
4. Release accelerator pedal. (Set the closed throttle position signal ON.)
5. Depress brake pedal. (Stop lamp switch signal ON.)
6. Turn ignition switch ON. (Do not start engine.)
7. Wait 3 seconds.
8. Move the selector lever to the manual shift gate side. (Manual mode switch ON.)
9. Release brake pedal. (Stop lamp switch signal OFF.)
10. Move the selector lever to “D” position. (Manual mode switch OFF.)
11. Depress brake pedal. (Stop lamp switch signal ON.)
12. Release brake pedal. (Stop lamp switch signal OFF.)
13. Depress accelerator pedal fully and release it.
        >> GO TO 3.

# [AT-92] TROUBLE DIAGNOSIS › Diagnostic Procedure Without CONSULT-III › TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS) › Diagnostic Procedure › 3. CHECK SELF-DIAGNOSIS CODE — 2007 350Z service manual, Automatic Transmission

Check A/T CHECK indicator lamp. Refer to AT-93, "Judgment Self-diagnosis Code" . If the system does not go into self-diagnostics. Refer to AT-102, "DTC P0705 PARK/NEUTRAL POSITION SWITCH" , AT-157, "DTC P1815 MANUAL MODE SWITCH" , AT-166, "CLOSED THROTTLE POSITION AND WIDE OPEN THROTTLE POSITION CIRCUIT" , AT-167, "BRAKE SIGNAL CIRCUIT" .
        **>> DIAGNOSIS END**

# [AT-93] TROUBLE DIAGNOSIS › Diagnostic Procedure Without CONSULT-III › TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS) › Judgment Self-diagnosis Code — 2007 350Z service manual, Automatic Transmission

If there is a malfunction, the lamp lights up for the time corresponding to the suspect circuit.

| No. | Malfunctioning item | No. | Malfunctioning item |
|---|---|---|---|
| 1 | Revolution sensor AT-108 | 12 | A/T interlock AT-141 |
| 2 | Direct clutch solenoid valve AT-149 | 13 | A/T 1st engine braking AT-143 |
| 3 | Torque converter clutch solenoid valve AT-125 | 14 | Start signal AT-97 |
| 4 | Line pressure solenoid valve AT-129 | 15 | Accelerator pedal position sensor AT-131 |
| 5 | Input clutch solenoid valve AT-145 | 16 | Engine speed signal AT-113 |
| 6 | Front brake solenoid valve AT-147 | 17 | CAN communication line AT-94 |
| 7 | Low coast brake solenoid valve AT-153 , AT-155 | 18 | 1st gear function AT-115 |
| 8 | High and low reverse clutch solenoid valve AT-151 | 19 | 2nd gear function AT-117 |

# [AT-93] TROUBLE DIAGNOSIS › Diagnostic Procedure Without CONSULT-III › TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS) › Judgment Self-diagnosis Code (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| No. | Malfunctioning item | No. | Malfunctioning item |
|---|---|---|---|
| 9 | PNP switch AT-102 | 20 | 3rd gear function AT-119 |
| 10 | A/T fluid temperature sensor AT-134 | 21 | 4th gear function AT-121 |
| 11 | Turbine revolution sensor AT-106 | 22 | 5th gear function AT-123 |

[Figure SCIA8153E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: All circuits that can be confirmed by self-diagnosis are OK.; AT; CHECK; Self-diagnosis; start; Start signal 22-judgment flickers; Light; Shade; 2.5; 2.01.0; 0.9; 0.1; Example: No.4 Line pressure solenoid valve; Line pressure solenoid valve; 0.6; 0.4; Unit : seconds.]

# [AT-93] TROUBLE DIAGNOSIS › Diagnostic Procedure Without CONSULT-III › TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS) › Erase Self-diagnosis — 2007 350Z service manual, Automatic Transmission

• In order to make it easier to find the cause of hard-to-duplicate malfunctions, malfunction information is stored into the control unit as necessary during use by the user. This memory is not erased no matter how many times the ignition switch is turned ON and OFF.
• However, this information is erased by turning ignition switch OFF after performing self-diagnostics or by erasing the memory using the CONSULT-III.
