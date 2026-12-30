# [DI-18 to DI-22] COMBINATION METERS — Vehicle Speed Signal Inspection — 2007 350Z service manual, Driver Information System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section DI (Driver Information System), DI-18 to DI-22 (DI.pdf pages 18–22), parts group 24814, Revision: 2006 November. Part 3 of 4 of the topic “COMBINATION METERS”.

In this file: Vehicle Speed Signal Inspection (DI-18); Engine Speed Signal Inspection (DI-19); Engine Coolant Temperature Signal Inspection (DI-19); Fuel Level Sensor Signal Inspection (DI-19); Illumination Control Switch Inspection (DI-21); Fuel Gauge Pointer Fluctuates, Indicator Wrong Value or Varies (DI-22).

# [DI-18] COMBINATION METERS › Vehicle Speed Signal Inspection — 2007 350Z service manual, Driver Information System

Symptom: Indication is irregular for the Speedometer and odo/trip meter.

# [DI-18] COMBINATION METERS › Vehicle Speed Signal Inspection › 1. CHECK VDC/TCS/ABS CONTROL UNIT OR ABS ACTUATOR AND ELECTRIC UNIT (CONTROL UNIT) — 2007 350Z service manual, Driver Information System

Perform the following units self-diagnosis.
• VDC/TCS/ABS control unit [with VDC]. Refer to BRC-96, "CONSULT-III Functions (ABS)" .
• ABS actuator and electric unit (control unit) [without VDC (with TCS)]. Refer to BRC-52, "CONSULT-III MAIN FUNCTION" .
• ABS actuator and electric unit (control unit) [without VDC (without TCS)]. Refer to BRC-19, "CONSULT-III MAIN FUNCTION" .
Self-diagnostic results
  No malfunction detected >> GO TO 2. Malfunction detected >> Check applicable parts, and repair or replace corresponding parts.

# [DI-18] COMBINATION METERS › Vehicle Speed Signal Inspection › 2. CHECK UNIFIED METER AND A/C AMP. OUTPUT SIGNAL — 2007 350Z service manual, Driver Information System

1. Start engine and drive vehicle at approximately 40 km/h (25 MPH).
2. Check voltage signal between unified meter and A/C amp. harness connector M49 terminal 26 and ground.
[Figure SKIB0338E. Text in the figure: CONNECT; H.S.; Unified meter and; A/C amp. connector.]
          **NOTE:**
          **Maximum voltage may be 5 V due to specifications (connected units).**
[Figure PKIA1935E. Text in the figure: M5 10 50; 20ms.]
        **26 – Ground:**
OK or NG
  OK    >> GO TO 3.
  NG    >> • If monitor indicates “0 V” constantly, repair or replace malfunctioning parts after checking each
          unit inputting vehicle speed signal (8 pulse), harness and connector between each unit and unified meter and A/C amp.
          • If monitor indicates “5 V” or “12 V” constantly, replace unified meter and A/C amp.

# [DI-18] COMBINATION METERS › Vehicle Speed Signal Inspection › 3. CHECK CONTINUITY BETWEEN COMBINATION METER AND UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Disconnect combination meter connector and unified meter and A/C amp. connector.
3. Check continuity between combination meter harness connector M19 terminal 20 and unified meter and A/C amp. harness connector M49 terminal 26.
[Figure SKIB0339E. Text in the figure: DISCONNECT; Unified meter and; H.S.; A/C amp. connector; Combination meter; connector.]
        **20 – 26    : Continuity should exist.**
OK or NG
  OK    >> Replace combination meter.
  NG    >> Repair harness or connector.

# [DI-19] COMBINATION METERS › Engine Speed Signal Inspection — 2007 350Z service manual, Driver Information System

Symptom: Tachometer indication is malfunction.

# [DI-19] COMBINATION METERS › Engine Speed Signal Inspection › 1. CHECK UNIFIED METER AND A/C AMP. OUTPUT SIGNAL — 2007 350Z service manual, Driver Information System

1. Start engine and select “METER A/C AMP” on CONSULT-III.
2. Using “TACHO METER” on “DATA MONITOR”, compare the value of “DATA MONITOR” with tachometer pointer of combination meter.
OK or NG
  OK    >> GO TO 2.
  NG    >> Replace combination meter.

# [DI-19] COMBINATION METERS › Engine Speed Signal Inspection › 2. CHECK UNIFIED METER AND A/C AMP. INPUT SIGNAL — 2007 350Z service manual, Driver Information System

1. Select “ENGINE” on CONSULT-III.
2. Using “ENG SPEED” on “DATA MONITOR”, check the CONSULT-III screen when the engine is idling.
3. Select “METER A/C AMP” on CONSULT-III.
4. Using “TACHO METER” on “DATA MONITOR”, compare the value of “DATA MONITOR” of the idling speed with that of the “ENG SPEED”.
OK or NG
  OK    >> Perform ECM self-diagnosis. Refer to EC-116, "CONSULT-III Function (ENGINE)" .
  NG    >> Replace unified meter and A/C amp.

# [DI-19] COMBINATION METERS › Engine Coolant Temperature Signal Inspection — 2007 350Z service manual, Driver Information System

Symptom: Water temperature gauge indication is malfunction.

# [DI-19] COMBINATION METERS › Engine Coolant Temperature Signal Inspection › 1. CHECK UNIFIED METER AND A/C AMP. OUTPUT SIGNAL — 2007 350Z service manual, Driver Information System

1. Start engine and select “METER A/C AMP” on CONSULT-III.
2. Using “W TEMP METER” on the “DATA MONITOR”, compare the value of “DATA MONITOR” with water temperature gauge pointer of combination meter.

| Water temperature gauge pointer | Reference value of data monitor [°C (°F)] |
|---|---|
| Hot | Approx. 130 (266) |
| Middle | Approx. 70 - 105 (158 - 221) |
| Cold | Approx. 50 (122) |

OK or NG
  OK    >> GO TO 2.
  NG    >> Replace combination meter.

# [DI-19] COMBINATION METERS › Engine Coolant Temperature Signal Inspection › 2. CHECK UNIFIED METER AND A/C AMP. INPUT SIGNAL — 2007 350Z service manual, Driver Information System

1. Select “ENGINE” on CONSULT-III.
2. Using “COOLAN TEMP/S” on “DATA MONITOR”, check the CONSULT-III screen.
3. Select “METER A/C AMP” on CONSULT-III.
4. Using “W TEMP METER” on, compare the value of “DATA MONITOR” with that of the “COOLAN TEMP/ S”.
OK or NG
  OK    >> Perform ECM self-diagnosis. Refer to EC-116, "CONSULT-III Function (ENGINE)" .
  NG    >> Replace unified meter and A/C amp.

# [DI-19] COMBINATION METERS › Fuel Level Sensor Signal Inspection — 2007 350Z service manual, Driver Information System

Symptom:
• Fuel gauge indication is malfunction.
• Low-fuel warning lamp indication is irregular.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light, fuel sending unit resistance ohms, test fuel sender in tank.

# [DI-20] COMBINATION METERS › Fuel Level Sensor Signal Inspection (continued) — 2007 350Z service manual, Driver Information System

**NOTE:**
The following symptoms are not malfunction. Fuel level sensor unit
• Depending on vehicle position or driving circumstance, the fuel level in the tank varies, and the pointer may fluctuate.
• If the vehicle is fueled with the ignition switch ON, the pointer will move slowly.
Low-fuel warning lamp
• Depending on vehicle position or driving circumstance, the fuel in the tank flows and the warning lamp ON timing may change.

# [DI-20] COMBINATION METERS › Fuel Level Sensor Signal Inspection › 1. CHECK UNIFIED METER AND A/C AMP. INPUT SIGNAL — 2007 350Z service manual, Driver Information System

1. Select “METER A/C AMP” on CONSULT-III.
2. Using “FUEL METER” on “DATA MONITOR”, compare the value of “DATA MONITOR” with fuel gauge pointer of combination meter.

| Fuel gauge indication | Value on monitor [lit.] |
|---|---|
| Full | Approx. 74 |
| Three quarters | Approx. 61 |
| Half | Approx. 42 |
| A quarter | Approx. 22 |
| Empty | Approx. 8 |

OK or NG
  OK    >> GO TO 2.
  NG    >> Replace combination meter.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light, fuel sending unit resistance ohms, test fuel sender in tank.

# [DI-20] COMBINATION METERS › Fuel Level Sensor Signal Inspection › 2. CHECK FUEL LEVEL SENSOR — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Check components. Refer to DI-23, "FUEL LEVEL SENSOR UNIT" .
OK or NG
  OK    >> GO TO 3.
  NG    >> Replace fuel level sensor unit.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light, fuel sending unit resistance ohms, test fuel sender in tank.

# [DI-20] COMBINATION METERS › Fuel Level Sensor Signal Inspection › 3. CHECK FUEL LEVEL SENSOR (SUB) CIRCUIT — 2007 350Z service manual, Driver Information System

1. Disconnect unified meter and A/C amp. connector and fuel level sensor unit (sub) connector.
2. Check continuity between unified meter and A/C amp. harness connector M49 terminal 28 and fuel level sensor unit (sub) harness connector B28 terminal 1.
[Figure SKIB1155E. Text in the figure: DISCONNECT; H.S.; T.S.; Unified meter and A/C amp.; Fuel level sensor; connector; unit (sub) connector.]
        **28 – 1    : Continuity should exist.**
3. Check continuity between unified meter and A/C amp. harness connector M49 terminal 28 and ground.
        **28 – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair harness or connector.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light, fuel sending unit resistance ohms, test fuel sender in tank.

# [DI-21] COMBINATION METERS › Fuel Level Sensor Signal Inspection › 4. CHECK FUEL LEVEL SENSOR (MAIN·SUB) CIRCUIT — 2007 350Z service manual, Driver Information System

1. Disconnect fuel level sensor unit and fuel pump (main) connector.
[Figure SKIB1156E. Text in the figure: DISCONNECT; T.S.; Fuel level sensor; unit and fuel pump; unit (sub) connector; (main) connector.]
2. Check continuity between fuel level sensor unit (sub) harness connector B28 terminal 2 and fuel level sensor unit and fuel pump (main) harness connector B27 terminal 2.
        **2 – 2    : Continuity should exist.**
3. Check continuity between fuel level sensor unit (sub) harness connector B28 terminal 2 and ground.
        **2 – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 5.
  NG    >> Repair harness or connector.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light, fuel sending unit resistance ohms, test fuel sender in tank.

# [DI-21] COMBINATION METERS › Fuel Level Sensor Signal Inspection › 5. CHECK FUEL LEVEL SENSOR (MAIN) CIRCUIT — 2007 350Z service manual, Driver Information System

1. Check continuity between fuel level sensor unit and fuel pump (main) harness connector B27 terminal 5 and unified meter and A/C amp. harness connector M49 terminal 36.
[Figure SKIB0036E. Text in the figure: DISCONNECT; T.S.; H.S.; Fuel level sensor; Unified meter and A/C; unit and fuel pump; amp. connector; connector.]
        **5 – 36    : Continuity should exist.**
2. Check continuity between fuel level sensor unit and fuel pump (main) harness connector B27 terminal 5 and ground.
        **5 – Ground    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 6.
  NG    >> Repair harness or connector.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light, fuel sending unit resistance ohms, test fuel sender in tank.

# [DI-21] COMBINATION METERS › Fuel Level Sensor Signal Inspection › 6. CHECK INSTALLATION CONDITION — 2007 350Z service manual, Driver Information System

Check fuel level sensor unit installation, and check whether the float arm interferes or binds with any of the internal components in the fuel tank. OK or NG
  OK    >> Replace unified meter and A/C amp.
  NG    >> Install the fuel level sensor unit properly.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light, fuel sending unit resistance ohms, test fuel sender in tank.

# [DI-21] COMBINATION METERS › Illumination Control Switch Inspection — 2007 350Z service manual, Driver Information System

Symptom: Illumination control does not operate.

# [DI-21] COMBINATION METERS › Illumination Control Switch Inspection › 1. CHECK CONNECTOR — 2007 350Z service manual, Driver Information System

1. Turn ignition switch OFF.
2. Remove combination meter.
3. Remove rear finisher of combination meter.
4. Check illumination control switch connector for looseness.
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair illumination control switch connector.

# [DI-22] COMBINATION METERS › Illumination Control Switch Inspection › 2. CHECK ILLUMINATION CONTROL SWITCH — 2007 350Z service manual, Driver Information System

1. Disconnect illumination control switch connector.
2. Check continuity between illumination control switch harness connector M207 terminals 3 or 4 and 5.
[Figure SKIA3271E. Text in the figure: DISCONNECT; H.S.; Illumination control; switch connector.]

| Terminal |  | Condition | Continuity |
|---|---|---|---|
| 3 | 5 | Illumination control switch upper side (BRIGHTEN) is pressed. | Yes |
| 3 | 5 | Illumination control switch upper side (BRIGHTEN) is released. | No |
| 4 | 5 | Illumination control switch lower side (DARKEN) is pressed. | Yes |
| 4 | 5 | Illumination control switch lower side (DARKEN) is released. | No |

OK or NG
  OK    >> Replace combination meter.
  NG    >> Replace illumination control switch.

# [DI-22] COMBINATION METERS › Fuel Gauge Pointer Fluctuates, Indicator Wrong Value or Varies › 1. CHECK FUEL GAUGE FLUCTUATION — 2007 350Z service manual, Driver Information System

Test drive vehicle to see if gauge fluctuates only during driving or at the instant of stopping. Does the indication value vary only during driving or at the instant of stopping?
  YES    >> The pointer fluctuation may be caused by fuel level change in the fuel tank. Condition is normal.
  NO    >> Ask the customer about the situation when the symptom occurs in detail, and perform the trouble
          diagnosis.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light.
