# [EC-710 to EC-715] REFRIGERANT PRESSURE SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-710 to EC-715 (EC.pdf pages 710–715), parts group 92136, Revision: 2006 November.

In this file: Component Description (EC-710); Wiring Diagram (EC-711); Diagnostic Procedure (EC-712); Removal and Installation (EC-715).

# [EC-710] REFRIGERANT PRESSURE SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The refrigerant pressure sensor is installed at the condenser of the air conditioner system. The sensor uses an electrostatic volume pressure transducer to convert refrigerant pressure to voltage. The voltage signal is sent to ECM, and ECM controls cooling fan system.
[Figure PBIB3514E.]
        1 : Refrigerant pressure sensor harness connector
[Figure PBIB2657E. Text in the figure: 4.16; Ambient temperature 25°C (77°F); Connector portion; Signal processing portion; Output voltage; (electric circuit); Pressure detecting portion; 0.20; Pressure; 134 (1.34, 1.4, 20); 2,746 (27.46, 28, 398); kPa (bar, kg/cm², psi) Gauge pressure; (Refrigerant pressure).]

# [EC-711] REFRIGERANT PRESSURE SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1683E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-RP/SEN-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; PRESSURE; REFRIGERANT; SENSOR; E252; E251; B/Y; GY; E108; 31G; M15; 32G; 33G; OR; AVCC2-; 105; 116; PDPRES; GNDA-; ECM; M71; REFER TO THE FOLLOWING.; 101; 109; 113; 117; 121; 125; -SUPER MULTIPLE; 98; 102; 106; 110; 114; 118; 122; 126; JUNCTION (SMJ); 99; 103; 107; 115; 119;
[Wiring diagram TBWT1683E, text continued: 123; 127; H.S.; E31; 100; 104108; 3112116; 120; 124; 128.]

# [EC-712] REFRIGERANT PRESSURE SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 105 | L | Refrigerant pressure sensor | [Engine is running] • Warm-up condition • Both A/C switch and blower switch: ON (Compressor operates.) | 1.0 - 4.0V |
| 111 | OR | Sensor power supply (Refrigerant pressure sensor) | [Ignition switch: ON] | 5V |
| 116 | W | Sensor ground (Refrigerant pressure sensor) | [Engine is running] • Warm-up condition • Idle speed | 0V |

# [EC-712] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 1. CHECK REFRIGERANT PRESSURE SENSOR OVERALL FUNCTION — 2007 350Z service manual, Engine Control System

1. Start engine and warm it up to normal operating temperature.
2. Turn A/C switch and blower fan switch ON.
3. Check voltage between ECM terminal 105 and ground with CONSULT-III or tester.
[Figure PBIB3586E. Text in the figure: A/C; H.S.; ON.]
        **Voltage: 1.0 - 4.0V**
OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.

# [EC-713] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 2. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn A/C switch and blower fan switch OFF.
2. Stop engine.
3. Turn ignition switch OFF.
4. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"   .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn A/C switch and blower fan switch OFF.
2. Stop engine.
3. Turn ignition switch OFF.
4. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"   .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace ground connections.

# [EC-714] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 3. CHECK REFRIGERANT PRESSURE SENSOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect refrigerant pressure sensor harness connector (1).
[Figure PBIB3514E.]
2. Turn ignition switch ON.
3. Check voltage between refrigerant pressure sensor terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0188E. Text in the figure: DISCONNECT; T.S.; 123.]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-714] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E251, E31
• Harness for open or short between ECM and refrigerant pressure sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-714] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 5. CHECK REFRIGERANT PRESSURE SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between refrigerant pressure sensor terminal 3 and ECM terminal 116. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 6.

# [EC-714] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 6. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E251, E31
• Harness for open or short between ECM and refrigerant pressure sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-715] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 7. CHECK REFRIGERANT PRESSURE SENSOR INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check harness continuity between ECM terminal 105 and refrigerant pressure sensor terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 9.
  NG    >> GO TO 8.

# [EC-715] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 8. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E251, E31
• Harness for open or short between ECM and refrigerant pressure sensor
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-715] REFRIGERANT PRESSURE SENSOR › Diagnostic Procedure › 9. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> Replace refrigerant pressure sensor.
  NG    >> Repair or replace.

# [EC-715] REFRIGERANT PRESSURE SENSOR › Removal and Installation › REFRIGERANT PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to ATC-135, "Removal and Installation of Refrigerant Pressure Sensor" .
