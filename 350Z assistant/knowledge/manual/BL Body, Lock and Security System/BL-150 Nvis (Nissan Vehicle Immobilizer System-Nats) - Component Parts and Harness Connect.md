# [BL-150 to BL-155] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) — Component Parts and Harness Connector Location — 2007 350Z service manual, Body, Lock and Security System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BL (Body, Lock and Security System), BL-150 to BL-155 (BL.pdf pages 150–155), parts group 25386, Revision: 2006 November. Part 1 of 3 of the topic “NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS)”.

In this file: Component Parts and Harness Connector Location (BL-150); System Description (BL-151); System Composition (BL-152); ECM Re-communicating Function (BL-152); Wiring Diagram — NATS — (BL-153); Terminals and Reference Value for BCM (BL-154); CONSULT-III (BL-154); Work Flow (BL-155).

# [BL-150] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Component Parts and Harness Connector Location — 2007 350Z service manual, Body, Lock and Security System

[Figure PIIB7461E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Battery; 40AF; -10A; 0000; 15A; 10A; Fuse and fusible; link box; IPDM E/R fuse layout; View with steering lower; View with instrument lower panel; column cover removed; (passenger) removed; Security indicator lamp; M34; NATS antenna amp.; M28; Instrument panel; ECM harness connector; and assembly; View with dash side LH removed; Fuse block (J/B); Front; BCM (Body; Control Module); 060; M991.]
**NOTE:**
**If customer reports a “No start” condition, request ALL KEYS to be brought to an NISSAN dealer in case of a NVIS (NATS) malfunction.**

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-151] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › System Description — 2007 350Z service manual, Body, Lock and Security System

NVIS (Nissan Vehicle Immobilizer System-NATS) has the following immobilizer functions:
• Since only NVIS (NATS) ignition keys, whose ID Nos. have been registered into the ECM and BCM, allow the engine to run, a vehicle operation without a key registered in NVIS (NATS) is prevented by NVIS (NATS). That is to say, NVIS (NATS) will immobilize the engine if someone tries to start it without the registered key of NVIS (NATS).
• All of the originally supplied ignition key IDs (except for card plate key) have been registered in NVIS (NATS). If requested by the vehicle owner, a maximum of five key IDs can be registered into the NVIS (NATS) components.
• The security indicator blinks when the ignition switch is in “OFF” or “ACC” position. Therefore, NVIS (NATS) warns outsiders that the vehicle is equipped with the anti-theft system.
• When NVIS (NATS) detects trouble, the security indicator lamp lights up while ignition key is in the “ON” position.

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-151] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › System Description (continued) — 2007 350Z service manual, Body, Lock and Security System

• NVIS (NATS) trouble diagnoses, system initialization and additional registration of other NVIS (NATS) ignition key IDs must be carried out using CONSULT-III hardware and CONSULT-III NVIS (NATS) software. When NVIS (NATS) initialization has been completed, the ID of the inserted ignition key is automatically registered in NVIS (NATS). Then, if necessary, additional registration of other NVIS (NATS) ignition key IDs can be carried out. Regarding the procedures of NVIS (NATS) initialization and NVIS (NATS) ignition key ID registration, refer to CONSULT-III Operation Manual NATS-IVIS/NVIS.
• When servicing a malfunction of the NVIS (NATS) (indicated by lighting up of Security Indicator Lamp) or registering another NVIS (NATS)  ignition key ID No., it may be necessary to re-register original key identification. Therefore, be sure to receive ALL KEYS from vehicle owner.

# [BL-152] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › System Composition — 2007 350Z service manual, Body, Lock and Security System

The immobilizer function of the NVIS (NATS) consists of the following:
• NATS ignition key
• NATS antenna amp. located in the ignition key cylinder
• BCM
• Engine control module (ECM)
• Security indicator
**NOTE:**
**The communication between ECM and BCM uses the CAN communication system.**
[Figure PIIA1121E. Text in the figure: NATS ignition key; NATS security indicator; )))(((; BCM; ECM; (NATS C/U); NATS antenna amp..]

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-152] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › ECM Re-communicating Function — 2007 350Z service manual, Body, Lock and Security System

Performing following procedure can automatically perform re-communication of ECM and BCM,  but only when the ECM has been replaced with a new one (*1). *1: New one means a virgin ECM which has never been energized on-board. (In this step, initialization procedure by CONSULT-III is not necessary)
**NOTE:**
• When registering new Key IDs or replacing the ECM other than brand new, refer to CONSULT-III Operation Manual NATS-IVIS/NVIS.
• If multiple keys are attached to the key holder, separate them before work.
• Distinguish keys with unregistered key ID from those with registered ID.
1. Install ECM.
2. Using a registered key (*2), turn ignition switch to “ON”. *2: To perform this step, use the key (except for card plate key) that has been used before performing ECM replacement.
3. Maintain ignition switch in “ON” position for at least 5 seconds.
4. Turn ignition switch to “OFF”.
5. Start engine. If engine can be started, procedure is completed. If engine cannot be started, refer to CONSULT-III Operation Manual NATS-IVIS/NVIS and initialize control unit.

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-153] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Wiring Diagram — NATS — — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2271E. Text read from the wiring diagram (labels only, connections are in the drawing): BL-NATS-01; BATTERY; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; REFER TO PG-POWER.; 15A; POWER; DISTRIBUTION; 40A; 10A; (J/B); FUSE BLOCK; 77; MODULE; 18; 19; M4; ENGINE ROOM); 41; E8; 1A; 8A; GY; R/W; :DATA LINE; E108; 77G; 71G; M15; ■ G; TO; EC-MAIN; SECURITY; INDICATOR; W/L; LAMP; M34; G/OR; 55; 42; 23; 38; (F/L);

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-153] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Wiring Diagram — NATS — (continued) — 2007 350Z service manual, Body, Lock and Security System

[Wiring diagram TIWT2271E, text continued: BAT; (FUSE); IGN; BCM; OUTPUT; (BODY CONTROL; MODULE); M90; M91; GND; CAN-H; CAN-L; 21; 25; 52; 39; 40; G/W; BR; LAN-CAN; NATS; EP; ANTENNA; AMP.; M28; 114; 113; 14; ECM; DATA LINK; M71; CONNECTOR; M30; M66; M8; REFER TO THE FOLLOWING.; 16151413121110; 32; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; BOX (J/B); 3736; 35; 3433;
[Wiring diagram TIWT2271E, text continued: 44 43; 4241403938; H.S.; -ELECTRICAL UNITS.]

# [BL-154] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Terminals and Reference Value for BCM — 2007 350Z service manual, Body, Lock and Security System

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 21 | G/W | NATS antenna amp. | Input/ Output | Ignition switch (OFF → ON) | Just after turning ignition switch “ON”: Pointer of tester should move. |
| 23 | G/OR | Security indicator lamp | Output | Goes OFF → illuminates (Every 2.4 seconds) | Battery voltage → 0 |
| 25 | BR | NATS antenna amp. | Input/ Output | Ignition switch (OFF → ON) | Just after turning ignition switch “ON”: Pointer of tester should move. |
| 38 | W/L | Ignition switch (ON) | Input | Ignition switch (ON or START) | Battery voltage |
| 39 | L | CAN-H | Input/ Output | — | — |
| 40 | P | CAN-L | Input/ Output | — | — |
| 42 | GY | Power source (Fuse) | Input | — | Battery voltage |

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-154] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Terminals and Reference Value for BCM (continued) — 2007 350Z service manual, Body, Lock and Security System

(table continued)

| Terminal | Wire color | Item | Signal Input/ Output | Condition | Voltage (V) (Approx.) |
|---|---|---|---|---|---|
| 52 | B | Ground | — | — | 0 |
| 55 | R | Power source (Fusible link) | Input | — | Battery voltage |

# [BL-154] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › CONSULT-III › CONSULT-III INSPECTION PROCEDURE — 2007 350Z service manual, Body, Lock and Security System

Refer to “CONSULT-III Operation Manual NATS-IVIS/NVIS”.
**CONSULT-III DIAGNOSTIC TEST MODE FUNCTION**

| CONSULT-III DIAGNOSTIC TEST MODE | Description |
|---|---|
| C/U INITIALIZATION | When replacing any of the following components, C/U initialization and re-registration of all NATS ignition keys are necessary. [(NATS ignition key BCM/ ECM) |

**NOTE:**
• When any initialization is performed, all ID previously registered will be erased and all NATS ignition keys must be registered again.

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-154] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › CONSULT-III › NVIS (NATS) SELF-DIAGNOSTIC RESULTS ITEM CHART — 2007 350Z service manual, Body, Lock and Security System

| Detected items [NVIS (NATS) program card screen terms] | P No. Code (Self-diagnostic result of “ENGINE”) | Malfunction is detected when..... | Reference page |
|---|---|---|---|
| CHAIN OF ECM-IMMU [P1612] | NATS MAL- FUNCTION P1612 | Communication impossible between ECM and BCM In rare case, “CHAIN OF ECM-IMMU” might be stored during key registration procedure, even if the system is not malfunctioning. | Refer to BL-158, "Diagnostic Procedure 1" . |
| DIFFERENCE OF KEY [P1615] | NATS MAL- FUNCTION P1615 | BCM can receive the key ID signal but the result of ID verification between key ID and BCM is NG. | Refer to BL-159, "Diagnostic Procedure 2" . |
| CHAIN OF IMMU-KEY [P1614] | NATS MAL- FUNCTION P1614 | BCM cannot receive the key ID signal. | Refer to BL-160, "Diagnostic Procedure 3" . |

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-155] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › CONSULT-III › NVIS (NATS) SELF-DIAGNOSTIC RESULTS ITEM CHART (continued) — 2007 350Z service manual, Body, Lock and Security System

| Detected items [NVIS (NATS) program card screen terms] | P No. Code (Self-diagnostic result of “ENGINE”) | Malfunction is detected when..... | Reference page |
|---|---|---|---|
| ID DISCORD, IMM-ECM [P1611] | NATS MAL- FUNCTION P1611 | The result of ID verification between BCM and ECM is NG. System initialization is required. | Refer to BL-161, "Diagnostic Procedure 4" . |
| LOCK MODE [P1610] | NATS MAL- FUNCTION P1610 | When the starting operation is carried out five or more times consecutively under the following conditions, NVIS (NATS) will shift the mode to one which prevents the engine from being started. • Unregistered ignition key is used. • BCM or ECM’s malfunctioning. | Refer to BL-165, "Diagnostic Procedure 6" . |
| DON'T ERASE BEFORE CHECK- ING ENG DIAG | — | All engine trouble codes except NVIS (NATS) trouble code has been detected in ECM. | Refer to BL-155, "Work Flow" . |

# [BL-155] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Work Flow › 1. LISTEN TO CUSTOMER COMPLAINT OR REQUEST — 2007 350Z service manual, Body, Lock and Security System

Get symptoms or listen to customer complaints or request.
**NOTE:**
In case of request for NVIS (NATS) system repair, the key ID re-registration might be necessary. Keep all the ignition keys before work for the re-registration.
  Key ID registration request>>Register ignition key by referring to CONSULT-III Operation Manual NATS-
          IVIS/NVIS.
  Request for malfunction repair.>>GO TO 2.

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-155] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Work Flow › 2. CONFIRM SELF DIAGNOSIS 1 — 2007 350Z service manual, Body, Lock and Security System

Start CONSULT-III with ignition switch in ON position and confirm “SELF DIAG RESULT” with “ENGINE”. Is DTC detected?
  No malfunction>>GO TO 3. If the codes detected are between the interval P1610 to P1615.>> Refer to BL-154, "NVIS (NATS) SELF-
          DIAGNOSTIC RESULTS ITEM CHART" .
  If the codes detected are between the interval P1610 to P1615 and others.>> GO TO 4.

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-155] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Work Flow › 3. CHECK SECURITY INDICATOR FUNCTION — 2007 350Z service manual, Body, Lock and Security System

Check that security indicator for lighting up fulfill the two conditions below.
• Security indicator lights off when ignition switch is ON position.
• Security indicator blinks when ignition switch is in any position except ON.
  Lighting up condition is normal.>>Inspection END. Lighting up condition is malfunctioning.>>Perform security indicator Inspection. Refer to BL-163, "Diagnostic
          Procedure 5" .

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.

# [BL-155] NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS) › Work Flow › 4. TROUBLE DIAGNOSIS — 2007 350Z service manual, Body, Lock and Security System

Perform by priority the trouble diagnosis for the codes which are not included in the interval P1610 to P1615. Is DTC detected?
  No malfunction>>Inspection END. If the codes detected are between the interval P1610 to P1615.>>BL-154, "NVIS (NATS) SELF-DIAGNOS-
          TIC RESULTS ITEM CHART".

Everyday words: immobilizer, key not recognized, security light on, car won't start with new key, NATS.
