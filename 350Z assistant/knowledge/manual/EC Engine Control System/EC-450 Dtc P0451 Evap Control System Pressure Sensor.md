# [EC-450 to EC-455] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-450 to EC-455 (EC.pdf pages 450–455), parts group 22365, Revision: 2006 November.

In this file: Component Description (EC-450); CONSULT-III Reference Value in Data Monitor Mode (EC-450); On Board Diagnosis Logic (EC-450); DTC Confirmation Procedure (EC-451); Diagnostic Procedure (EC-452); Component Inspection (EC-455).

# [EC-450] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The EVAP control system pressure sensor detects pressure in the purge line. The sensor output voltage to the ECM increases as pressure increases.
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]
[Figure PBIB1207E. Text in the figure: 4.5; Output voltage; 3.5; 2.5; 1.5; 0.5; 60.0; 106.7; (450, 17.72); (800.7, 31.52); Pressure kPa (mmHg, inHg); (Absolute pressure).]

# [EC-450] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| EVAP SYS PRES | • Ignition switch: ON | Approx. 1.8 - 4.8V |

# [EC-450] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0451 0451 | EVAP control system pressure sensor performance | ECM detects a sloshing signal from the EVAP control system pressure sensor | • Harness or connectors (EVAP control system pressure sensor circuit is shorted.) [CKP sensor (POS) circuit is shorted.] [CMP sensor (PHASE) (bank 2) circuit is shorted.] [EVT control position sensor (bank 2) circuit is shorted.] (APP sensor 2 circuit is shorted.) (Refrigerant pressure sensor circuit is shorted.) • EVAP control system pressure sensor • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) (bank 2) • Exhaust valve timing control position sensor (bank 2) • Accelerator pedal position sensor • Refrigerant pressure sensor |

# [EC-451] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Turn ignition switch OFF and wait at least 10 seconds.
2. Start engine and wait at least 40 seconds.
    **NOTE:**
    **Do not depress accelerator pedal even slightly.**
3. Check 1st trip DTC.
4. If 1st trip DTC is detected, go to EC-452, "Diagnostic Procedure" .

# [EC-451] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-452] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"  .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"  .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

# [EC-453] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 2. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR CONNECTOR FOR WATER — 2007 350Z service manual, Engine Control System

1. Disconnect EVAP control system pressure sensor harness connector.
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]
2. Check sensor harness connector for water.
        **Water should not exist.**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace harness connector.

# [EC-453] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 3. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Check voltage between EVAP control system pressure sensor terminal 3 and ground with CONSULT-III or tester.
[Figure PBIB0138E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 10.
  NG    >> GO TO 4.

# [EC-453] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 4. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between EVAP control system pressure sensor terminal 3 and ECM terminal 107. Refer to Wiring Diagram.
        **Continuity should exist.**
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-453] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
1. Harness connectors T2, B44
2. Harness connectors B1, M12
3. Harness for open between ECM and EVAP control system pressure sensor.
        >> Repair open circuit.

# [EC-454] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 6.  CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR POWER SUPPLY CIRCUIT-III — 2007 350Z service manual, Engine Control System

Check harness for short to power and short to ground, between the following terminals.

| ECM terminal | Sensor terminal | Reference Wiring Diagram |
|---|---|---|
| 46 | CKP sensor (POS) terminal 1 | EC-388 |
| 64 | CMP sensor (PHASE) (bank 2) terminal 1 | EC-399 |
| 64 | EVT control position sensor (bank 2) terminal 1 | EC-532 |
| 103 | APP sensor terminal 4 | EC-643 |
| 107 | EVAP control system pressure sensor terminal 3 | EC-458 |
| 111 | Refrigerant pressure sensor 1 | EC-711 |

OK or NG
  OK    >> GO TO 7.
  NG    >> Repair short to ground or short to power in harness or connectors.

# [EC-454] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 7. CHECK COMPONENTS — 2007 350Z service manual, Engine Control System

Check the following.
• Crankshaft position sensor (POS) (Refer to EC-393, "Component Inspection" .)
• Camshaft position sensor (PHASE) (bank 2) (Refer to EC-405, "Component Inspection"  .)
• Exhaust valve timing control position sensor (bank 2) (Refer to EC-539, "Component Inspection"  .)
• Refrigerant pressure sensor (Refer to ATC-80, "COMPONENT INSPECTION"  .)
OK or NG
  OK    >> GO TO 8.
  NG    >> Replace malfunctioning component.

# [EC-454] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 8. CHECK APP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-648, "Component Inspection"  . OK or NG
  OK    >> GO TO 11.
  NG    >> GO TO 9.

# [EC-454] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 9. REPLACE ACCELERATOR PEDAL ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace accelerator pedal assembly.
2. Perform EC-77, "Accelerator Pedal Released Position Learning"  .
3. Perform EC-77, "Throttle Valve Closed Position Learning"  .
4. Perform EC-77, "Idle Air Volume Learning"  .
        **>> INSPECTION END**

# [EC-454] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 10. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-455, "Component Inspection" . OK or NG
  OK    >> GO TO 11.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-454] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Diagnostic Procedure › 11. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . Refer to EC-458, "Wiring Diagram" .
        **>> INSPECTION END**

# [EC-455] DTC P0451 EVAP CONTROL SYSTEM PRESSURE SENSOR › Component Inspection › EVAP CONTROL SYSTEM PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

1. Remove EVAP control system pressure sensor with its harness connector connected from EVAP canister.
    **Always replace O-ring with a new one.**
2. Install a vacuum pump to EVAP control system pressure sensor.
3. Turn ignition switch ON and check output voltage between ECM terminal 102 and ground under the following conditions.
[Figure PBIB3573E. Text in the figure: H.S.; EVAP control system; 102; pressure sensor; Pump.]

| Applied vacuum kPa (mmHg, inHg) | Voltage V |
|---|---|
| Not applied | 1.8 - 4.8 |
| -26.7 (-200, -7.87) | 2.1 to 2.5V lower than above value |

    **CAUTION:**
    • Always calibrate the vacuum pump gauge when using it.
    • Do not apply below -93.3 kPa (-700 mmHg, -27.56 inHg) or pressure over 101.3 kPa (760 mmHg, 29.92 inHg).
4. If NG, replace EVAP control system pressure sensor.
