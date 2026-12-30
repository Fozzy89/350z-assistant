# [LT-92 to LT-94] COMBINATION SWITCH — Combination Switch Inspection — 2007 350Z service manual, Lighting System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section LT (Lighting System), LT-92 to LT-94 (LT.pdf pages 92–94), parts group 25567, Revision: 2006 November. Part 2 of 2 of the topic “COMBINATION SWITCH”.

In this file: Combination Switch Inspection (LT-92); Removal and Installation (LT-94).

# [LT-92] COMBINATION SWITCH › Combination Switch Inspection › 1. SYSTEM CHECK — 2007 350Z service manual, Lighting System

Referring to table below, check which system malfunctioning switch belongs to.

| System 1 | System 2 | System 3 | System 4 | System 5 |
|---|---|---|---|---|
| — | FR WASHER | FR WIPER LO | TURN LH | TURN RH |
| FR WIPER HI | — | FR WIPER INT | PASSING | HEAD LAMP 1 |
| INT VOLUME 1 | RR WASHER | — | HEAD LAMP 2 | HI BEAM |
| RR WIPER INT | INT VOLUME 3 | — | — | LIGHT SW 1ST |
| INT VOLUME 2 | RR WIPER ON | — | — | — |

        >> Check the system to which malfunctioning switch belongs, and GO TO 2.

Everyday words: headlight stalk, turn signal lever.

# [LT-92] COMBINATION SWITCH › Combination Switch Inspection › 2. SYSTEM CHECK — 2007 350Z service manual, Lighting System

With CONSULT-III
1. Select "COMBI SW" of BCM data monitor item.
2. Confirm that other switches in malfunctioning system operate normally. Example: When the HI BEAM switch is malfunctioning, confirm that “TURN RH”, “HEAD LAMP 1” and “LIGHT SW 1 ST” in System 5, to which the HI BEAM switch belongs, turn ON-OFF normally.
  Without CONSULT-III
Operating combination switch, and confirm that other switches in malfunctioning system operate normally. Example: When the HI BEAM switch is malfunctioning, confirm that “TURN RH”, “HEAD LAMP 1” and “LIGHT SW 1 ST” in System 5, to which HI BEAM switch belongs, turn ON-OFF normally. Check results
  Other switches in malfunctioning system operate normally.>>Replace lighting switch or wiper switch. Other switches in malfunctioning system do not operate normally.>>GO TO 3.

Everyday words: headlight stalk, turn signal lever.

# [LT-93] COMBINATION SWITCH › Combination Switch Inspection › 3. HARNESS INSPECTION — 2007 350Z service manual, Lighting System

1. Turn ignition switch OFF.
2. Disconnect BCM and combination switch connectors.
3. Check for continuity between BCM harness connector of the suspect system and the corresponding combination switch harness connector.
[Figure PKIB6168E. Text in the figure: COFF; Combination switch connector; H.S.; BCM connector; 1,2,3,4,5,6,7,8,9,10; 23456; 3233343536; 2,3,4,5,6,32,33,34,35,36.]

Everyday words: headlight stalk, turn signal lever.

(NOT THE END: step 4 and the rest are on [LT-93]. Search for them before giving this procedure.)

# [LT-93] COMBINATION SWITCH › Combination Switch Inspection › 3. HARNESS INSPECTION (continued) — 2007 350Z service manual, Lighting System

(Steps 1 to 3 come before this, on [LT-93].)

| Suspect system | BCM |  |  | Combination switch |  | Continuity |
|---|---|---|---|---|---|---|
| Suspect system | Connector | Terminal |  | Connector | Terminal | Continuity |
| 1 | M90 | Input 1 | 6 | M29 | 6 | Yes |
| 1 | M90 | Output 1 | 36 | M29 | 1 | Yes |
| 2 | M90 | Input 2 | 5 | M29 | 7 | Yes |
| 2 | M90 | Output 2 | 35 | M29 | 2 | Yes |
| 3 | M90 | Input 3 | 4 | M29 | 10 | Yes |
| 3 | M90 | Output 3 | 34 | M29 | 3 | Yes |
| 4 | M90 | Input 4 | 3 | M29 | 9 | Yes |
| 4 | M90 | Output 4 | 33 | M29 | 4 | Yes |
| 5 | M90 | Input 5 | 2 | M29 | 8 | Yes |
| 5 | M90 | Output 5 | 32 | M29 | 5 | Yes |

4. Check for continuity between BCM harness connector in suspect malfunctioning system and ground.

# [LT-93] COMBINATION SWITCH › Combination Switch Inspection › 3. HARNESS INSPECTION (continued) — 2007 350Z service manual, Lighting System

[Figure PKIA7506E. Text in the figure: DISCONNECT; H.S.; BCM connector; 23456; 3233343536; 2,3,4,5,6,32,33,34,35,36.]

| Suspect system | BCM |  |  | Ground | Continuity |
|---|---|---|---|---|---|
| Suspect system | Connector | Terminal | Terminal | Ground | Continuity |
| 1 | M90 | Input 1 | 6 | Ground | No |
| 1 | M90 | Output 1 | 36 | Ground | No |
| 2 | M90 | Input 2 | 5 | Ground | No |
| 2 | M90 | Output 2 | 35 | Ground | No |
| 3 | M90 | Input 3 | 4 | Ground | No |
| 3 | M90 | Output 3 | 34 | Ground | No |
| 4 | M90 | Input 4 | 3 | Ground | No |
| 4 | M90 | Output 4 | 33 | Ground | No |
| 5 | M90 | Input 5 | 2 | Ground | No |
| 5 | M90 | Output 5 | 32 | Ground | No |

OK or NG

# [LT-93] COMBINATION SWITCH › Combination Switch Inspection › 3. HARNESS INSPECTION (continued) — 2007 350Z service manual, Lighting System

OK    >> GO TO 4.
  NG    >> Check harness between BCM and combination switch for open or short circuit.

# [LT-94] COMBINATION SWITCH › Combination Switch Inspection › 4. BCM OUTPUT TERMINAL INSPECTION — 2007 350Z service manual, Lighting System

1. Connect BCM and combination switch connectors.
[Figure PKIC1020E. Text in the figure: H.S.; 1,2,3,4,5.]
2. Set wiper intermittent dial position 4.
3. Turn ignition switch ON.
4. Check BCM output terminal voltage waveform of suspect malfunctioning system.

| Suspect system | Terminals |  |  | Reference value (Approx.) |
|---|---|---|---|---|
| Suspect system | (+) |  | (-) | Reference value (Approx.) |
| Suspect system | Combination switch connector | Terminal | (-) | Reference value (Approx.) |
| 1 | M29 | 1 | Ground | [Figure PKIB4960J] 7.2 V |
| 2 | M29 | 2 | Ground | [Figure PKIB4960J] 7.2 V |
| 3 | M29 | 3 | Ground | [Figure PKIB4960J] 7.2 V |
| 4 | M29 | 4 | Ground | [Figure PKIB4960J] 7.2 V |

Everyday words: headlight stalk, turn signal lever.

# [LT-94] COMBINATION SWITCH › Combination Switch Inspection › 4. BCM OUTPUT TERMINAL INSPECTION (continued) — 2007 350Z service manual, Lighting System

(table continued)

| Suspect system | Terminals |  |  | Reference value (Approx.) |
|---|---|---|---|---|
| 5 | M29 | 5 | Ground | [Figure PKIB4960J] 7.2 V |

[Figure PKIB4960J. Text in the figure: (V); 105; 10ms.]
OK or NG
  OK    >> Open circuit in combination switch, GO TO 5.
  NG    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .

# [LT-94] COMBINATION SWITCH › Combination Switch Inspection › 5. COMBINATION SWITCH INSPECTION — 2007 350Z service manual, Lighting System

Referring to table below, perform combination switch inspection.
          Procedure

|  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 |  | 3 | 4 |  | 5 | 6 |  | 7 |
| Replace lighting switch | Confirm check results | OK | INSPECTION END | Confirm check results | OK | INSPECTION END | Confirm check results | OK | INSPECTION END |
| Replace lighting switch | Confirm check results | NG | Replace wiper switch | Confirm check results | NG | Replace switch base | Confirm check results | NG | Confirm symptom again |

        >> INSPECTION END

Everyday words: headlight stalk, turn signal lever.

# [LT-94] COMBINATION SWITCH › Removal and Installation — 2007 350Z service manual, Lighting System

Refer to LT-84, "LIGHTING AND TURN SIGNAL SWITCH" .

Everyday words: headlight stalk, turn signal lever.
