# [LT-18 to LT-24] HEADLAMP (FOR USA) — CONSULT-III Function (IPDM E/R) — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-18 to LT-24 (LT.pdf pages 18–24), parts group 26010, Revision: 2006 November. Part 3 of 5 of the topic “HEADLAMP (FOR USA)”.

In this file: CONSULT-III Function (IPDM E/R) (LT-18); Headlamp Does Not Change To High Beam (Both Sides) (LT-19); Headlamp Does Not Change To High Beam (One Side) (LT-21); High Beam Indicator Lamp Does Not Illuminate (LT-22); Headlamp Low Beam Does Not Illuminate (Both Sides) (LT-22).

# [LT-18] HEADLAMP (FOR USA) › CONSULT-III Function (IPDM E/R) — 2007 350Z service manual, Lighting System

CONSULT-III can display each diagnostic item using the diagnostic test mode shown following.

| Check Item, Diagnosis Mode | Description |
|---|---|
| SELF-DIAGNOSTIC RESULTS | Refer to PG-18, "SELF-DIAG RESULTS" . |
| DATA MONITOR | The input/output data of IPDM E/R is displayed in real time. |
| CAN DIAG SUPPORT MNTR | The result of transmit/receive diagnosis of CAN communication can be read. |
| ACTIVE TEST | IPDM E/R sends a drive signal to electronic components to check their operation. |

Everyday words: headlight, HID ballast, high beams.

# [LT-18] HEADLAMP (FOR USA) › CONSULT-III Function (IPDM E/R) › DATA MONITOR › All Signals, Main Signals, Selection From Menu — 2007 350Z service manual, Lighting System

| Item name | CONSULT-III screen display | Display or unit | Monitor item selection |  |  | Description |
|---|---|---|---|---|---|---|
| Item name | CONSULT-III screen display | Display or unit | ALL SIGNALS | MAIN SIGNALS | SELECTION FROM MENU | Description |
| Position lights request | TAIL & CLR REQ | ON/OFF | × | × | × | Signal status input from BCM |
| Headlamp low beam request | HL LO REQ | ON/OFF | × | × | × | Signal status input from BCM |
| Headlamp high beam request | HL HI REQ | ON/OFF | × | × | × | Signal status input from BCM |

**NOTE:**
Perform monitoring of IPDM E/R data with ignition switch ON. When ignition switch is at ACC, the display may not be correct.

Everyday words: headlight, HID ballast, high beams.

# [LT-18] HEADLAMP (FOR USA) › CONSULT-III Function (IPDM E/R) › ACTIVE TEST › Display Item List — 2007 350Z service manual, Lighting System

| Test item | CONSULT-III screen display | Description |
|---|---|---|
| Tail lamp relay output | TAIL LAMP | Allows tail lamp relay to operate by switching operation ON−OFF at your option. |
| Headlamp relay (HI, LO) output | LAMPS | Allows headlamp relay (HI, LO) to operate by switching operation (OFF, HI ON, LO ON) at your option (Headlamp high beam repeats ON−OFF every 1 second). |

Everyday words: headlight, HID ballast, high beams.

# [LT-19] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (Both Sides) › 1. CHECK COMBINATION SWITCH INPUT SIGNAL — 2007 350Z service manual, Lighting System

CONSULT-III DATA MONITOR
1. Select “HI BEAM SW” of BCM data monitor item.
2. With operating the lighting switch, check the monitor status.
        **When lighting switch is    : HI BEAM SW ON**
        **HIGH BEAM**
  CHECK THE COMBINATION SWITCH
Refer to LT-92, "Combination Switch Inspection" . OK or NG
  OK    >> GO TO 2.
  NG    >> Check combination switch (lighting switch). Refer to LT-92, "Combination Switch Inspection" .

Everyday words: headlight, HID ballast, high beams.

# [LT-19] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (Both Sides) › 2. HEADLAMP ACTIVE TEST — 2007 350Z service manual, Lighting System

CONSULT-III ACTIVE TEST
1. Select "LAMPS" of IPDM E/R active test item.
2. With operating the test item, check the headlamp high beam operation.
        **Headlamp high beam should operate. (Headlamp high beam repeats ON-OFF every 1 second).**
  IPDM E/R AUTO ACTIVE TEST
1. Start auto active test. Refer to PG-20, "Auto Active Test" .
2. Check that the headlamp high beam operation.
        **Headlamp high beam should operate.**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 4.

Everyday words: headlight, HID ballast, high beams.

# [LT-19] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (Both Sides) › 3. CHECK IPDM E/R — 2007 350Z service manual, Lighting System

CONSULT-III DATA MONITOR
1. Select "HL LO REQ" and "HL HI REQ" of IPDM E/R data monitor item.
2. With operating the lighting switch, check the monitor status
        **When lighting switch is    : HL LO REQ ON**
        **HIGH BEAM    : HL HI REQ ON**
OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .
  NG    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .

Everyday words: headlight, HID ballast, high beams.

# [LT-20] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (Both Sides) › 4. CHECK HEADLAMP INPUT SIGNAL — 2007 350Z service manual, Lighting System

CONSULT-III ACTIVE TEST
1. Turn ignition switch OFF.
[Figure PKIA4575E. Text in the figure: DISCONNECT; T.S.; Front combination lamp connector.]
2. Disconnect front combination lamp RH and LH connector.
3. Select "LAMPS" of IPDM E/R active test item
4. With operating the test item, check voltage between front combination lamp (RH and LH) harness connector and ground.
    **NOTE:**
    Headlamp high beam repeats ON–OFF every 1 second.

| Terminals |  |  |  | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  |  | (-) | Voltage (Approx.) |
| Front combination lamp connector |  | Terminal | (-) | Voltage (Approx.) |
| RH | E24 | 3 | Ground | Battery voltage |
| LH | E40 | 3 | Ground | Battery voltage |

  IPDM E/R AUTO ACTIVE TEST
1. Turn ignition switch OFF.
2. Disconnect front combination lamp RH and LH connector.

Everyday words: headlight, HID ballast, high beams.

(NOT THE END: step 3 and the rest are on [LT-20]. Search for them before giving this procedure.)

# [LT-20] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (Both Sides) › 4. CHECK HEADLAMP INPUT SIGNAL (continued) — 2007 350Z service manual, Lighting System

(Steps 1 to 2 come before this, on [LT-20].)

3. Start auto active test. Refer to PG-20, "Auto Active Test" .
4. With operating the test item, check voltage between front combination lamp (RH and LH) harness connector and ground.
    **NOTE:**
    Headlamp high beam repeats ON–OFF every 1 second.

| Terminals |  |  |  | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  |  | (-) | Voltage (Approx.) |
| Front combination lamp connector |  | Terminal | (-) | Voltage (Approx.) |
| RH | E24 | 3 | Ground | Battery voltage |
| LH | E40 | 3 | Ground | Battery voltage |

OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [LT-20] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (Both Sides) › 5. CHECK HEADLAMP CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIA4574E. Text in the figure: DISCONNECT; H.S.; T.S.; Front combination lamp; IPDM E/R; connector.]
2. Disconnect IPDM E/R connector.
3. Check continuity between IPDM E/R harness connector and front combination lamp (RH and LH) harness connector.

| Terminals |  |  |  |  | Continuity |
|---|---|---|---|---|---|
| IPDM E/R |  |  | Front combination lamp | Front combination lamp | Continuity |
| Connector |  | Terminal | Connector | Terminal | Continuity |
| RH | E7 | 27 | E24 | 3 | Yes |
| LH | E7 | 28 | E40 | 3 | Yes |

OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .
  NG    >> Repair harness or connector.

Everyday words: headlight, HID ballast, high beams.

# [LT-21] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (Both Sides) › 6. CHECK HEADLAMP GROUND — 2007 350Z service manual, Lighting System

Check continuity between front combination lamp (RH and LH) harness connector and ground.
[Figure PKIA4907E. Text in the figure: DISCONNECT; T.S.; Front combination lamp connector.]

| Front combination lamp connector |  | Terminal | Ground | Continuity |
|---|---|---|---|---|
| RH | E24 | 4 | Ground | Yes |
| LH | E40 | 4 | Ground | Yes |

OK or NG
  OK    >> Check headlamp harness, connector and bulb.
  NG    >> Repair harness or connector.

Everyday words: headlight, HID ballast, high beams.

# [LT-21] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (One Side) › 1. CHECK HEADLAMP INPUT SIGNAL — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIA4575E. Text in the figure: DISCONNECT; T.S.; Front combination lamp connector.]
2. Disconnect front combination lamp RH or LH connector.
3. Turn ignition switch ON.
4. Lighting switch is turned HIGH BEAM position.
5. Check voltage between front combination lamp RH or LH harness connector and ground.

| Terminals |  |  |  | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  |  | (-) | Voltage (Approx.) |
| Front combination lamp connector |  | Terminal | (-) | Voltage (Approx.) |
| RH | E24 | 3 | Ground | Battery voltage |
| LH | E40 | 3 | Ground | Battery voltage |

OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 2.

Everyday words: headlight, HID ballast, high beams.

# [LT-21] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (One Side) › 2. CHECK HEADLAMP CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIA4574E. Text in the figure: DISCONNECT; H.S.; T.S.; Front combination lamp; IPDM E/R; connector.]
2. Disconnect IPDM E/R connector.
3. Check continuity between IPDM E/R harness connector and front combination lamp RH or LH harness connector.

| Terminals |  |  |  |  | Continuity |
|---|---|---|---|---|---|
| IPDM E/R |  |  | Front combination lamp | Front combination lamp | Continuity |
| Connector |  | Terminal | Connector | Terminal | Continuity |
| RH | E7 | 27 | E24 | 3 | Yes |
| LH | E7 | 28 | E40 | 3 | Yes |

OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .
  NG    >> Repair harness or connector.

Everyday words: headlight, HID ballast, high beams.

# [LT-22] HEADLAMP (FOR USA) › Headlamp Does Not Change To High Beam (One Side) › 3. CHECK HEADLAMP GROUND — 2007 350Z service manual, Lighting System

Check continuity between front combination lamp RH or LH harness connector and ground.
[Figure PKIA4907E. Text in the figure: DISCONNECT; T.S.; Front combination lamp connector.]

| Front combination lamp connector |  | Terminal | Ground | Continuity |
|---|---|---|---|---|
| RH | E24 | 4 | Ground | Yes |
| LH | E40 | 4 | Ground | Yes |

OK or NG
  OK    >> Check headlamp harness and connector.
  NG    >> Repair harness or connector.

Everyday words: headlight, HID ballast, high beams.

# [LT-22] HEADLAMP (FOR USA) › High Beam Indicator Lamp Does Not Illuminate › 1. CHECK BULB — 2007 350Z service manual, Lighting System

Check bulb of high beam indicator lamp. OK or NG
  OK    >> Replace combination meter. Refer to DI-24, "Removal and Installation for Combination Meter" .
  NG    >> Replace indicator bulb.

Everyday words: headlight bulb change, xenon HID bulb, headlight, HID ballast, high beams.

# [LT-22] HEADLAMP (FOR USA) › Headlamp Low Beam Does Not Illuminate (Both Sides) › 1. CHECK COMBINATION SWITCH INPUT SIGNAL — 2007 350Z service manual, Lighting System

CONSULT-III DATA MONITOR
1. Select "HEAD LAMP SW1" and "HEAD LAMP SW2" of BCM data monitor item.
2. With operating the lighting switch, check the monitor status.
        **When lighting switch is 2ND : HEAD LAMP SW1 ON**
        **position    : HEAD LAMP SW2 ON**
  CHECK THE COMBINATION SWITCH
Refer to LT-92, "Combination Switch Inspection" . OK or NG
  OK    >> GO TO 2.
  NG    >> Check combination switch (lighting switch). Refer to LT-92, "Combination Switch Inspection" .

Everyday words: headlight out, HID flickers, ballast, headlight, HID ballast, high beams.

# [LT-22] HEADLAMP (FOR USA) › Headlamp Low Beam Does Not Illuminate (Both Sides) › 2. HEADLAMP ACTIVE TEST — 2007 350Z service manual, Lighting System

CONSULT-III ACTIVE TEST
1. Select "LAMPS" of IPDM E/R active test item.
2. With operating the test item, check the headlamp low beam operation.
        **Headlamp low beam should operate.**
  IPDM E/R AUTO ACTIVE TEST
1. Start auto active test. Refer to PG-20, "Auto Active Test" .
2. Check that the headlamp low beam operation.
        **Headlamp low beam should operate.**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 4.

Everyday words: headlight out, HID flickers, ballast, headlight, HID ballast, high beams.

# [LT-23] HEADLAMP (FOR USA) › Headlamp Low Beam Does Not Illuminate (Both Sides) › 3. CHECK IPDM E/R — 2007 350Z service manual, Lighting System

CONSULT-III DATA MONITOR
1. Select "HL LO REQ" of IPDM E/R data monitor item.
2. With operating the lighting switch, check the monitor status.
        **When lighting switch is 2ND : HL LO REQ ON position**
OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .
  NG    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .

Everyday words: headlight out, HID flickers, ballast, headlight, HID ballast, high beams.

# [LT-23] HEADLAMP (FOR USA) › Headlamp Low Beam Does Not Illuminate (Both Sides) › 4. CHECK HEADLAMP INPUT SIGNAL — 2007 350Z service manual, Lighting System

CONSULT-III ACTIVE TEST
1. Turn ignition switch OFF.
[Figure PKIA7010E. Text in the figure: DISCONNECT; T.S.; Front combination lamp connector.]
2. Disconnect front combination lamp RH and LH connector.
3. Select "LAMPS" of IPDM E/R active test item.
4. With operating the test item, check voltage between front combination lamp (RH and LH) harness connector and ground.

| Terminals |  |  |  | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  |  | (-) | Voltage (Approx.) |
| Front combination lamp connector |  | Terminal | (-) | Voltage (Approx.) |
| RH | E24 | 7 | Ground | Battery voltage |
| LH | E40 | 7 | Ground | Battery voltage |

  IPDM E/R AUTO ACTIVE TEST
1. Turn ignition switch OFF.
2. Disconnect front combination lamp RH and LH connector.
3. Start auto active test. Refer to PG-20, "Auto Active Test" .

Everyday words: headlight out, HID flickers, ballast, headlight, HID ballast, high beams.

(NOT THE END: step 4 and the rest are on [LT-23]. Search for them before giving this procedure.)

# [LT-23] HEADLAMP (FOR USA) › Headlamp Low Beam Does Not Illuminate (Both Sides) › 4. CHECK HEADLAMP INPUT SIGNAL (continued) — 2007 350Z service manual, Lighting System

(Steps 1 to 3 come before this, on [LT-23].)

4. With operating the test item, check voltage between front combination lamp (RH and LH) harness connector and ground.

| Terminals |  |  |  | Voltage (Approx.) |
|---|---|---|---|---|
| (+) |  |  | (-) | Voltage (Approx.) |
| Front combination lamp connector |  | Terminal | (-) | Voltage (Approx.) |
| RH | E24 | 7 | Ground | Battery voltage |
| LH | E40 | 7 | Ground | Battery voltage |

OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [LT-24] HEADLAMP (FOR USA) › Headlamp Low Beam Does Not Illuminate (Both Sides) › 5. CHECK HEADLAMP CIRCUIT — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure SKIA8670E. Text in the figure: DISCONNECT; H.S.; T.S.; IPDM E/R; Front combination lamp; connector.]
2. Disconnect IPDM E/R connector.
3. Check continuity between IPDM E/R harness connector and front combination lamp (RH and LH) harness connector.

| Terminals |  |  |  |  | Continuity |
|---|---|---|---|---|---|
| IPDM E/R |  |  | Front combination lamp | Front combination lamp | Continuity |
| Connector |  | Terminal | Connector | Terminal | Continuity |
| RH | E7 | 20 | E24 | 7 | Yes |
| LH | E7 | 30 | E40 | 7 | Yes |

OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-26, "Removal and Installation of IPDM E/R" .
  NG    >> Repair harness or connector.

Everyday words: headlight out, HID flickers, ballast, headlight, HID ballast, high beams.

# [LT-24] HEADLAMP (FOR USA) › Headlamp Low Beam Does Not Illuminate (Both Sides) › 6. CHECK HEADLAMP GROUND — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
[Figure PKIA4907E. Text in the figure: DISCONNECT; T.S.; Front combination lamp connector.]
2. Check continuity between front combination lamp (RH and LH) harness connector and ground.

| Front combination lamp connector |  | Terminal | Ground | Continuity |
|---|---|---|---|---|
| RH | E24 | 4 | Ground | Yes |
| LH | E40 | 4 | Ground | Yes |

OK or NG
  OK    >> Check headlamp harness and connectors, ballasts (HID
          control unit), and xenon bulbs. Refer to LT-27, "Xenon Headlamp Trouble Diagnosis" .
  NG    >> Repair harness or connector.

Everyday words: headlight out, HID flickers, ballast, headlight, HID ballast, high beams.
