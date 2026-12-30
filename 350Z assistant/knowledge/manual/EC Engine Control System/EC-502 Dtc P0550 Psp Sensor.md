# [EC-502 to EC-507] DTC P0550 PSP SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-502 to EC-507 (EC.pdf pages 502–507), parts group 49763, Revision: 2006 November.

In this file: Component Description (EC-502); CONSULT-III Reference Value in Data Monitor Mode (EC-502); On Board Diagnosis Logic (EC-502); DTC Confirmation Procedure (EC-502); Wiring Diagram (EC-503); Diagnostic Procedure (EC-505); Component Inspection (EC-507); Removal and Installation (EC-507).

# [EC-502] DTC P0550 PSP SENSOR › Component Description — 2007 350Z service manual, Engine Control System

Power steering pressure (PSP) sensor (1) is installed to the power steering high-pressure tube and detects a power steering load. This sensor is a potentiometer which transforms the power steering load into output voltage, and emits the voltage signal to the ECM. The ECM controls the electric throttle control actuator and adjusts the throttle valve opening angle to increase the engine speed and adjusts the idle speed for the increased load.
[Figure PBIB3511E.]
        2 : Alternator
          [white arrow] : Vehicle front

# [EC-502] DTC P0550 PSP SENSOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| PW/ST SIGNAL | • Engine: After warming up, idle the engine | Steering wheel: Not being turned | OFF |
| PW/ST SIGNAL | • Engine: After warming up, idle the engine | Steering wheel: Being turned | ON |

# [EC-502] DTC P0550 PSP SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**The MIL will not light up for this self-diagnosis.**
**NOTE:**
**If DTC P0550 is displayed with DTC P0643, first perform the trouble diagnosis for DTC P0643. Refer to EC-514, "DTC P0643 SENSOR POWER SUPPLY" .**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0550 0550 | Power steering pressure sensor circuit | An excessively low or high voltage from the sensor is sent to ECM. | • Harness or connectors (The sensor circuit is open or shorted) • Power steering pressure sensor |

# [EC-502] DTC P0550 PSP SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Start engine and let it idle for at least 5 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-505, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-503] DTC P0550 PSP SENSOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1651E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-PS/SEN-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; POWER; STEERING; PRESSURE; SENSOR; F19; R/Y; TO EC-PHSB1; R/L; P/L; AVCC1; 60; PSPRES; 87; GNDA; 96; ECM; F111; 49; 53; 57; 61; 65; 69; 73; 77; 85; 89; 93; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 123; 51;
[Wiring diagram TBWT1651E, text continued: 55; 59; 63; 67; 71; 75; 79; 83; 91; 95; H.S.; 52; 56; 64; 68; 72; 76; 80; 84; 88; 92; BR.]

# [EC-504] DTC P0550 PSP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 60 | R/L | Sensor power supply [Camshaft position sensor (PHASE) (bank 1), Exhaust valve timing control position sensor (bank 1), Power steering pressure sensor] | [Ignition switch: ON] | 5V |
| 87 | Y | Power steering pressure sensor | [Engine is running] • Steering wheel: Being turned | 0.5 - 4.5V |
| 87 | Y | Power steering pressure sensor | [Engine is running] • Steering wheel: Not being turned | 0.4 - 0.8V |

# [EC-504] DTC P0550 PSP SENSOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 96 | P/L | Sensor ground [Camshaft position sensor (PHASE) (bank 1), Power steering pressure sensor] | [Engine is running] • Warm-up condition • Idle speed | 0V |

# [EC-505] DTC P0550 PSP SENSOR › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

**Models with VDC system, navigation system or telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"    .
[Figure PBIB3560E.]
  1. Body ground E17    2. Body ground E43    3. Body ground B102
        Vehicle front
      [white arrow]:
**Models without VDC system, navigation system and telephone**
1. Turn ignition switch OFF.
2. Loosen and retighten ground screws on the body. Refer to EC-150, "Ground Inspection"    .
[Figure PBIB3561E.]
  1. Body ground E17    2. Body ground E43    3. Body ground F152
          (Passenger side view with dash side finisher removed)
        Vehicle front
      [white arrow]:
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace ground connections.

# [EC-506] DTC P0550 PSP SENSOR › Diagnostic Procedure › 2. CHECK PSP SENSOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect power steering pressure (PNP) sensor (1) harness connector.
[Figure PBIB3511E.]
        1 : Alternator
          [white arrow] : Vehicle front
2. Turn ignition switch ON.
3. Check voltage between PSP sensor terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0188E. Text in the figure: DISCONNECT; T.S.; 123.]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair open circuit or short to ground or short to power
          in harness or connectors.

# [EC-506] DTC P0550 PSP SENSOR › Diagnostic Procedure › 3. CHECK PSP SENSOR GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between PSP sensor terminal 3 and ECM terminal 96. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-506] DTC P0550 PSP SENSOR › Diagnostic Procedure › 4. CHECK PSP SENSOR INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check harness continuity between ECM terminal 87 and PSP sensor terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 5.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-506] DTC P0550 PSP SENSOR › Diagnostic Procedure › 5. CHECK PSP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-507, "Component Inspection" . OK or NG
  OK    >> GO TO 6.
  NG    >> Replace PNP sensor.

# [EC-507] DTC P0550 PSP SENSOR › Diagnostic Procedure › 6. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-507] DTC P0550 PSP SENSOR › Component Inspection › POWER STEERING PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

1. Reconnect all harness connectors disconnected.
2. Start engine and let it idle.
3. Check voltage between ECM terminal 87 and ground under the following conditions.
[Figure PBIB3575E. Text in the figure: H.S..]

| Condition | Voltage |
|---|---|
| Steering wheel: Being turned | 0.5 - 4.5V |
| Steering wheel: Not being turned | 0.4 - 0.8V |

# [EC-507] DTC P0550 PSP SENSOR › Removal and Installation › POWER STEERING PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to PS-33, "HYDRAULIC LINE" .
