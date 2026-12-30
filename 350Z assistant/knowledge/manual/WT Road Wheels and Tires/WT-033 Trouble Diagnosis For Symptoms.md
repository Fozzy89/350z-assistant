# [WT-33 to WT-36] TROUBLE DIAGNOSIS FOR SYMPTOMS — 2007 350Z service manual, Road Wheels and Tires — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section WT (Road Wheels and Tires), WT-33 to WT-36 (WT.pdf pages 33–36), parts group 00007, Revision: 2006 November.

In this file: Warning Lamp Does Not Come On When Ignition Switch Is Turned On (WT-33); Warning Lamp Stays On When Ignition Switch Is Turned On (WT-33); Warning Lamp Blinks When Ignition Switch Is Turned On (WT-35); Turn Signal Lamp Blinks When Ignition Switch Is Turned On (WT-36); ID Registration Can Not Be Completed (WT-36).

# [WT-33] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Does Not Come On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 1. CHECK SELF-DIAGNOSTIC RESULTS — 2007 350Z service manual, Road Wheels and Tires

1. Perform “CONSULT-III Start Procedure”.
2. Touch “BCM” on “SELECT SYSTEM” screen.
3. Touch “SELF-DIAG RESULTS” on “SELECT DIAG MODE” screen.
4. Check display contents in self-diagnostic results.
Is the “CAN COMM CIRCUIT” displayed in the self-diagnosis display items?
  YES    >> Perform trouble diagnosis for CAN communication system.
  NO    >> GO TO 2.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-33] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Does Not Come On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 2. CHECK COMBINATION METER — 2007 350Z service manual, Road Wheels and Tires

Check combination meter function. OK or NG
  OK    >> GO TO 3.
  NG    >> Check combination meter. Refer to DI-47, "SELF-DIAGNOSTIC RESULTS" .

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-33] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Does Not Come On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 3. CHECK LOW TIRE PRESSURE WARNING LAMP — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch OFF.
2. Disconnect BCM harness connectors M90 and M91.
Does the warning lamp activate?
  YES    >> Replace BCM. Refer to BCS-17, "Removal and Installation of BCM" .
  NO    >> Check combination meter and repair or replace.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-33] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Stays On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 1. PERFORM SELF-DIAGNOSIS — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch ON. (Do not start engine.)
2. Select “SELF-DIAG RESULTS” mode for “AIR PRESSURE MONITOR” with CONSULT-III.
3. Touch “ERASE”.
4. Turn ignition switch OFF.
5. Start engine.
Does low tire pressure warning lamp turn OFF?
  YES    >> INSPECTION END
  NO    >> GO TO 2.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-33] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Stays On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 2. PERFORM ID REGISTRATION — 2007 350Z service manual, Road Wheels and Tires

Perform ID registration all transmitters. Refer to WT-21, "ID Registration Procedure" . Does low tire pressure warning lamp turn OFF?
  YES    >> INSPECTION END
  NO    >> GO TO 3.

Everyday words: program TPMS sensors, relearn tire sensors after new wheels, tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-34] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Stays On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 3. CHECK CONNECTOR — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch OFF.
2. Disconnect BCM harness connectors M90 and M91.
3. Check terminals for damage or loose connections.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace damaged parts.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-34] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Stays On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 4. CHECK POWER SUPPLY CIRCUIT (BATTERY) — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch OFF.
2. Disconnect BCM harness connector.
3. Check voltage between BCM harness connector M91 terminals 42, 55 and ground.
[Figure SEIA0435E. Text in the figure: DISCONNECT; H.S.; BCM connector; (BLACK).]

| Connector | Terminal | Voltage (Approx.) |
|---|---|---|
| M91 | 42 - Ground | Battery voltage |
| M91 | 55 - Ground | Battery voltage |

OK or NG
  OK    >> GO TO 5.
  NG    >> Check BCM power supply circuit for open or short.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-34] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Stays On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 5. CHECK POWER SUPPLY CIRCUIT (IGN) — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch OFF.
2. Disconnect BCM harness connector.
3. Turn ignition switch ON.
4. Check voltage between BCM harness connector M90 terminal 38 and ground.
[Figure SEIA0436E. Text in the figure: DISCONNECT; H.S.; BCM connector.]

| Connector | Terminal | Voltage (Approx.) |
|---|---|---|
| M90 | 38 - Ground | Battery voltage |

OK or NG
  OK    >> GO TO 6.
  NG    >> Check BCM power supply circuit for open or short.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-35] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Stays On When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 6. CHECK GROUND CIRCUIT — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch OFF.
2. Disconnect BCM harness connector.
3. Check continuity between BCM harness connector M91 terminal 52 and ground.
[Figure SEIA0437E. Text in the figure: DISCONNECT; H.S.; BCM connector; (BLACK).]
        **Continuity should exist.**
OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installa-
          tion of BCM" .
  NG    >> Repair or replace BCM ground circuit.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-35] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Blinks When Ignition Switch Is Turned On — 2007 350Z service manual, Road Wheels and Tires

**NOTE:**
If warning lamp blinks below, the system is normal. Blink Mode A
• This mode shows transmitter status is OFF-mode. Perform transmitter wake up operation. Refer to WT-22, "Transmitter Wake Up Operation" .
[Figure SEIA0347E. Text in the figure: Mode A; Warning; lamp; ON; 2sec; OFF; 0.2sec.]
**DIAGNOSTIC PROCEDURE**

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-35] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Blinks When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 1. CHECK CONNECTOR — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch OFF.
2. Disconnect BCM harness connector M90.
3. Check terminals for damage or loose connections.
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace damaged parts.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-36] TROUBLE DIAGNOSIS FOR SYMPTOMS › Warning Lamp Blinks When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 2. CHECK TIRE PRESSURE WARNING CHECK SWITCH CIRCUIT — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch OFF.
2. Disconnect BCM harness connector.
3. Check continuity between BCM harness connector M90 terminal 15 and ground.
[Figure SEIA0438E. Text in the figure: DISCONNECT; H.S.; BCM connector.]
        **Continuity should exist.**
OK or NG
  OK    >> Replace BCM. Refer to BCS-17, "Removal and Installa-
          tion of BCM" .
  NG    >> Repair or replace harness connector.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-36] TROUBLE DIAGNOSIS FOR SYMPTOMS › Turn Signal Lamp Blinks When Ignition Switch Is Turned On › DIAGNOSTIC PROCEDURE › 1. CHECK TIRE PRESSURE WARNING CHECK SWITCH CIRCUIT — 2007 350Z service manual, Road Wheels and Tires

1. Turn ignition switch OFF.
2. Disconnect BCM harness connector.
3. Check continuity between BCM harness connector M90 terminal 15 and ground.
[Figure SEIA0438E. Text in the figure: DISCONNECT; H.S.; BCM connector.]
        **Continuity should exist.**
OK or NG
  OK    >> Check turn signal lamp operation. Refer to LT-65,
          "TURN SIGNAL AND HAZARD WARNING LAMPS" .
  NG    >> Repair or replace harness connector.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-36] TROUBLE DIAGNOSIS FOR SYMPTOMS › ID Registration Can Not Be Completed › DIAGNOSTIC PROCEDURE › 1. ID REGISTRATION (ALL) — 2007 350Z service manual, Road Wheels and Tires

• Perform ID registration of all transmitters.
Can ID registration of all transmitters be completed?
  YES    >> INSPECTION END
  NO    >> GO TO WT-30, "TROUBLE DIAGNOSIS FOR SELF-DIAGNOSTIC ITEMS" .

Everyday words: program TPMS sensors, relearn tire sensors after new wheels, tire pressure light flashing for a minute then stays on, TPMS fault.
