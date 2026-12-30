# [DI-49 to DI-54] UNIFIED METER AND A/C AMP — Power Supply and Ground Circuit Inspection — 2007 350Z service manual, Driver Information System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section DI (Driver Information System), DI-49 to DI-54 (DI.pdf pages 49–54), parts group 27760, Revision: 2006 November. Part 2 of 3 of the topic “UNIFIED METER AND A/C AMP”.

In this file: Power Supply and Ground Circuit Inspection (DI-49); DTC [U1000] CAN Communication Circuit (DI-50); DTC [B2201] Triple Meter Communication Circuit (DI-50); DTC [B2202] Meter Communication Circuit (DI-52).

# [DI-49] UNIFIED METER AND A/C AMP › Power Supply and Ground Circuit Inspection › 1. CHECK FUSE — 2007 350Z service manual, Driver Information System

Check for blown fuses.

| Power source | Fuse No. |
|---|---|
| Battery | 19 |
| Ignition switch ACC or ON | 10,11 |
| Ignition switch ON or START | 12 |

OK or NG
  OK    >> GO TO 2.
  NG    >> Be sure to eliminate cause of malfunction before installing new fuse. Refer to PG-4, "POWER
          SUPPLY ROUTING CIRCUIT" .

# [DI-49] UNIFIED METER AND A/C AMP › Power Supply and Ground Circuit Inspection › 2. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Driver Information System

Check voltage between unified meter and A/C amp. harness connector terminals and ground.
[Figure SKIB1154E. Text in the figure: CONNECT; H.S.; Unified meter and A/C amp. connector.]

| Terminals |  |  | Ignition switch position |  |  |
|---|---|---|---|---|---|
| (+) |  | (–) | OFF | ACC | ON |
| Connector | Terminal | (–) | OFF | ACC | ON |
| M49 | 21 | Ground | Battery voltage | Battery voltage | Battery voltage |
| M50 | 46 | Ground | 0 V | Battery voltage | Battery voltage |
| M49 | 22 | Ground | 0 V | 0 V | Battery voltage |

OK or NG
  OK    >> GO TO 3.
  NG    >> Check harness between unified meter and A/C amp. and fuse.

# [DI-49] UNIFIED METER AND A/C AMP › Power Supply and Ground Circuit Inspection › 3. CHECK GROUND CIRCUIT — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Disconnect unified meter and A/C amp. connector.
3. Check continuity between unified meter and A/C amp. harness connector and ground.
[Figure SKIA5202E. Text in the figure: DISCONNECT; H.S.; Unified meter and A/C amp. connector.]

| Connector | Terminal | Ground | Continuity |
|---|---|---|---|
| M49 | 29 | Ground | Yes |
| M49 | 30 | Ground | Yes |

OK or NG
  OK    >> INSPECTION END
  NG    >> Repair harness or connector.

# [DI-50] UNIFIED METER AND A/C AMP › DTC [U1000] CAN Communication Circuit — 2007 350Z service manual, Driver Information System

Symptom: Display CAN COMM CIRC [U1000] at the result of self-diagnosis for unified meter and A/C amp.

# [DI-50] UNIFIED METER AND A/C AMP › DTC [U1000] CAN Communication Circuit › 1. CHECK CAN COMMUNICATION — 2007 350Z service manual, Driver Information System

1. Select “SELF-DIAG RESULTS” mode for “METER A/C AMP” with CONSULT-III.
        >> Go to “LAN system”. Refer to LAN-48, "CAN System Specification Chart"  .

# [DI-50] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit — 2007 350Z service manual, Driver Information System

Symptom: Display T/METER COMM CIRC [B2201] at the result of self-diagnosis for unified meter and A/C amp.
**NOTE:**
For the wiring diagram, refer to DI-31, "Wiring Diagram — 3METER —" .

# [DI-50] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit › 1. CHECK CONNECTOR — 2007 350Z service manual, Driver Information System

Check triple meter, unified meter and A/C amp. and terminals (triple meter side, unified meter and A/C amp. side, and harness side) for looseness or bent terminals. OK or NG
  OK    >> GO TO 2.
  NG    >> Repair terminal or connector.

# [DI-50] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit › 2. CHECK METER/GAUGES VISUALLY — 2007 350Z service manual, Driver Information System

Does the pointer on the meter/gauges fluctuate at the engine start? Is the fluctuation acceptable?
  YES    >> GO TO 3.
  NO    >> GO TO 6.

# [DI-50] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit › 3. CHECK CONTINUITY COMMUNICATION CIRCUIT (TX: TRIPLE METER) — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Disconnect triple meter connector and unified meter and A/C amp. connector.
3. Check continuity between triple meter harness connector M44 terminal 4 and unified meter and A/C amp. harness connector M48 terminal 20.
[Figure SKIB1172E. Text in the figure: DISCONNECT; H.S.; Unified meter and; Triple meter connector; A/C amp. connector.]
        **4 – 20    : Continuity should exist.**
4. Check continuity between triple meter harness connector M44 terminal 4 (P) and ground.
        **4 – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair harness or connector.

# [DI-51] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit › 4. CHECK VOLTAGE OF UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Driver Information System

1. Connect unified meter and A/C amp. connector.
2. Turn ignition switch ON.
3. Check voltage between triple meter harness connector M44 terminal 4 and ground.
[Figure SKIB1173E. Text in the figure: DISCONNECT; H.S.; Triple meter connector.]
        **4 – Ground    : Approx. 5 V**
OK or NG
  OK    >> GO TO 5.
  NG    >> Replace unified meter and A/C amp.

# [DI-51] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit › 5. CHECK VOLTAGE SIGNAL OF COMBINATION METER — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Connect triple meter connector.
3. Turn ignition switch ON.
4. Check voltage signal between triple meter harness connector M44 terminal 4 and ground.
[Figure SKIB1174E. Text in the figure: CONNECT; H.S.; Triple meter connector.]
[Figure SKIA3364E. Text in the figure: (V); 420; 1ms.]
        **4 – Ground:**
OK or NG
  OK    >> Replace unified meter and A/C amp.
  NG    >> Replace triple meter.

# [DI-51] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit › 6. CHECK CONTINUITY COMMUNICATION CIRCUIT (RX: TRIPLE METER) — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Disconnect triple meter connector and unified meter and A/C amp. connector.
3. Check continuity between triple meter harness connector M44 terminal 5 and unified meter and A/C amp. harness connector M48 terminal 10.
[Figure SKIB1175E. Text in the figure: DISCONNECT; H.S.; Unified meter and; Triple meter connector; A/C amp. connector.]
        **5 – 10    : Continuity should exist.**
4. Check continuity between triple meter harness connector M44 terminal 5 and ground.
        **5 – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 7.
  NG    >> Repair harness or connector.

# [DI-52] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit › 7. CHECK VOLTAGE OF COMBINATION METER — 2007 350Z service manual, Driver Information System

1. Connect triple meter connector.
2. Turn ignition switch ON.
3. Check voltage between unified meter and A/C amp. harness connector M48 terminal 10 and ground.
[Figure SKIB1176E. Text in the figure: DISCONNECT; H.S.; Unified meter and; A/C amp. connector.]
        **10 – Ground    : Approx. 5 V**
OK or NG
  OK    >> GO TO 8.
  NG    >> Replace triple meter.

# [DI-52] UNIFIED METER AND A/C AMP › DTC [B2201] Triple Meter Communication Circuit › 8. CHECK VOLTAGE SIGNAL OF UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Connect triple meter connector and unified meter and A/C amp. connector.
3. Turn ignition switch ON.
4. Check voltage signal between triple meter harness connector M44 terminal 5 and ground.
[Figure SKIB1177E. Text in the figure: CONNECT; H.S.; Triple meter connector.]
[Figure SKIA3363E. Text in the figure: (V); 6420; 1ms.]
        **5 – Ground :**
OK or NG
  OK    >> Replace triple meter.
  NG    >> Replace unified meter and A/C amp.

# [DI-52] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit — 2007 350Z service manual, Driver Information System

Symptom: Display METER COMM CIRC [B2202] at the result of self-diagnosis for unified meter and A/C amp.
**NOTE:**
For the wiring diagram, refer to DI-11, "Wiring Diagram — METER —" .

# [DI-52] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit › 1. CHECK CONNECTOR — 2007 350Z service manual, Driver Information System

Check combination meter, unified meter and A/C amp. and terminals (combination meter side, unified meter and A/C amp. side, and harness side) for looseness or bent terminals. OK or NG
  OK    >> GO TO 2.
  NG    >> Repair terminal or connector.

# [DI-52] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit › 2. CHECK METER/GAUGES VISUALLY — 2007 350Z service manual, Driver Information System

Does the pointer on the meter/gauges fluctuate at the engine start? Is the fluctuation acceptable?
  YES    >> GO TO 3.
  NO    >> GO TO 6.

# [DI-53] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit › 3. CHECK CONTINUITY COMMUNICATION CIRCUIT (TX: COMBINATION METER) — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Disconnect combination meter connector and unified meter and A/C amp. connector.
3. Check continuity between combination meter harness connector M19 terminal 21 and unified meter and A/C amp. harness connector M48 terminal 19.
[Figure SKIB1157E. Text in the figure: DISCONNECT; H.S.; Unified meter and; Combination meter connector; A/C amp. connector.]
        **21 – 19    : Continuity should exist.**
4. Check continuity between combination meter harness connector M19 terminal 21 and ground.
        **21 – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair harness or connector.

# [DI-53] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit › 4. CHECK VOLTAGE OF UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Driver Information System

1. Connect unified meter and A/C amp. connector.
2. Turn ignition switch ON.
3. Check voltage between combination meter harness connector M19 terminal 21 and ground.
[Figure SKIB1158E. Text in the figure: DISCONNECT; H.S.; Combination meter connector.]
        **21 – Ground    : Approx. 5 V**
OK or NG
  OK    >> GO TO 5.
  NG    >> Replace unified meter and A/C amp.

# [DI-53] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit › 5. CHECK VOLTAGE SIGNAL OF COMBINATION METER — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Connect combination meter connector.
3. Turn ignition switch ON.
4. Check voltage signal between combination meter harness connector M19 terminal 21 and ground.
[Figure SKIB1159E. Text in the figure: CONNECT; H.S.; Combination meter connector.]
[Figure SKIA3361E. Text in the figure: (V); 6420; mm; 1ms.]
        **21 – Ground:**
OK or NG
  OK    >> Replace unified meter and A/C amp.
  NG    >> Replace combination meter.

# [DI-54] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit › 6. CHECK CONTINUITY COMMUNICATION CIRCUIT (RX: COMBINATION METER) — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Disconnect combination meter connector and unified meter and A/C amp. connector.
3. Check continuity between combination meter harness connector M19 terminal 22 and unified meter and A/C amp. harness connector M48 terminal 9.
[Figure SKIB1160E. Text in the figure: DISCONNECT; H.S.; Unified meter and; Combination meter connector; A/C amp. connector.]
        **22 – 9    : Continuity should exist.**
4. Check continuity between combination meter harness connector M19 terminal 22 (L/OR) and ground.
        **22 – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 7.
  NG    >> Repair harness or connector.

# [DI-54] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit › 7. CHECK VOLTAGE OF COMBINATION METER — 2007 350Z service manual, Driver Information System

1. Connect combination meter connector.
2. Turn ignition switch ON.
3. Check voltage between unified meter and A/C amp. harness connector M48 terminal 9 and ground.
[Figure SKIB1050E. Text in the figure: DISCONNECT; CON; H.S.; A/C amp. connector; Unified meter and.]
        **9 – Ground    : Approx. 5 V**
OK or NG
  OK    >> GO TO 8.
  NG    >> Replace combination meter.

# [DI-54] UNIFIED METER AND A/C AMP › DTC [B2202] Meter Communication Circuit › 8. CHECK VOLTAGE SIGNAL OF UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Connect unified meter and A/C amp. connector.
3. Turn ignition switch ON.
4. Check voltage signal between combination meter harness connector M19 terminal 22 and ground.
[Figure SKIB1161E. Text in the figure: CONNECT; H.S.; Combination meter connector.]
[Figure SKIA3362E. Text in the figure: (V); 6420; 1ms.]
        **22 – Ground:**
OK or NG
  OK    >> Replace combination meter.
  NG    >> Replace unified meter and A/C amp.
