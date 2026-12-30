# [EC-386 to EC-393] DTC P0335 CKP SENSOR (POS) — Component Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-386 to EC-393 (EC.pdf pages 386–393), parts group 23731, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0335 CKP SENSOR (POS)”.

In this file: Component Description (EC-386); CONSULT-III Reference Value in Data Monitor Mode (EC-386); On Board Diagnosis Logic (EC-386); DTC Confirmation Procedure (EC-387); Wiring Diagram (EC-388); Diagnostic Procedure (EC-390).

# [EC-386] DTC P0335 CKP SENSOR (POS) › Component Description — 2007 350Z service manual, Engine Control System

The crankshaft position sensor (POS) is located on the oil pan facing the gear teeth (cogs) of the signal plate. It detects the fluctuation of the engine revolution. The sensor consists of a permanent magnet and Hall IC. When the engine is running, the high and low parts of the teeth cause the gap with the sensor to change. The changing gap causes the magnetic field near the sensor to change. Due to the changing magnetic field, the voltage from the sensor changes. The ECM receives the voltage signal and detects the fluctuation of the engine revolution. ECM receives the signals as shown in the figure.
[Figure PBIB3563E.]
[Figure PBIB3572E. Text in the figure: 720°; Crankshaft angle; Camshaft position; sensor (PHASE); (bank 1); (bank 2); Crankshaft position; sensor (POS); NOTE: Camshaft position sensor (PHASE) signal timing varies with intake valve timing control..]

Everyday words: crank sensor test, dies when hot, no start.

# [EC-386] DTC P0335 CKP SENSOR (POS) › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| ENG SPEED | • Run engine and compare CONSULT-III value with the tachometer indication. | Almost the same speed as the tachometer indication. |

Everyday words: crank sensor test, dies when hot, no start.

# [EC-386] DTC P0335 CKP SENSOR (POS) › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|

• Harness or connectors [CKP sensor (POS) circuit is open or shorted.] [CMP sensor (PHASE) (bank 2) circuit is shorted.] [EVT control position sensor (bank 2) circuit is shorted.]
          • The crankshaft position sensor (POS) signal    (APP sensor 2 circuit is shorted.)
          is not detected by the ECM during the first
          (EVAP control system pressure sensor
          few seconds of engine cranking.
circuit is shorted.)
          • The proper pulse signal from the crankshaft    (Refrigerant pressure sensor circuit is
  P0335    Crankshaft position
          position sensor (POS) is not sent to ECM    shorted.)
  0335    sensor (POS) circuit
          while the engine is running.    •
          Crankshaft position sensor (POS)
          • The crankshaft position sensor (POS) signal
          • Camshaft position sensor (PHASE)
          is not in the normal pattern during engine
(bank 2)
          running.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-386] DTC P0335 CKP SENSOR (POS) › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

• Exhaust valve timing control position sensor (bank 2)
          • Accelerator pedal position sensor
          • EVAP control system pressure sensor
• Refrigerant pressure sensor
• Signal plate

# [EC-387] DTC P0335 CKP SENSOR (POS) › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 10.5V with ignition switch ON.**
**WITH CONSULT-III**
1. Crank engine for at least 2 seconds and run it for at least 5 seconds at idle speed.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-390, "Diagnostic Procedure" .

Everyday words: crank sensor test, dies when hot, no start.

# [EC-387] DTC P0335 CKP SENSOR (POS) › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-388] DTC P0335 CKP SENSOR (POS) › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1645E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-POS-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; CRANKSHAFT; POSITION; SENSOR; (POS); F47; Y/G; R/B; LG/B; W/G; TO EC-PHSB2,; EVCSB2; APPS3; TO EC-APPS2,; BR; TO EC-PRE/SE; ORI; TO EC-RP/SEN; OR; AVCC2-POS; 46; POS; 37; GND-POS; 47; AVCC2; 64; AVCC2-; 103; 107; 111; APS2; FTPRS; PDPRES; ECM; M71; F110; F111; 13; 17; 21; 25; 29;

Everyday words: crank sensor test, dies when hot, no start.

# [EC-388] DTC P0335 CKP SENSOR (POS) › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1645E, text continued: 33; 41; 45; 49; 53; 57; 61; 65; 69; 73; 77; 81; 85; 89; 93; 97101; 105; 109; 113; 117; 121; 125; 10; 14; 18; 22; 26; 30; 34; 38; 42; 50; 54; 58; 62; 66; 70; 74; 78; 82; 86; 90; 94; 98; 102;
[Wiring diagram TBWT1645E, text continued: 106; 110; 114; 118; 122; 126; 11; 15; 19; 23; 27; 31; 35; 39; 43; 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 99; 115; 119; 123; 127; H.S.; 12; 16; 20; 24; 28; 32; 36; 40; 44; 48; 52; 56;
[Wiring diagram TBWT1645E, text continued: 60; 68; 72; 76; 80; 84; 88; 92; 96; 100104 108; 112116120; 124; 128; GY.]

# [EC-389] DTC P0335 CKP SENSOR (POS) › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 37 | LG/B | Crankshaft position sensor (POS) | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3549E] 4.0 - 5.0V★ |
| 37 | LG/B | Crankshaft position sensor (POS) | [Engine is running] • Engine speed: 2,000 rpm | [Figure PBIB3550E] 4.0 - 5.0V★ |

# [EC-389] DTC P0335 CKP SENSOR (POS) › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 46 | R/B | Sensor power supply [Crankshaft position sensor (POS)] | [Ignition switch: ON] | 5V |
| 47 | Y/G | Sensor ground [Crankshaft position sensor (POS)] | [Engine is running] • Warm-up condition • Idle speed | 0V |
| 64 | W/G | Sensor power supply [Camshaft position sensor (PHASE) (bank 2), Exhaust valve timing control position sensor (bank 2)] | [Ignition switch: ON] | 5V |

# [EC-389] DTC P0335 CKP SENSOR (POS) › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 103 | G | Sensor power supply (Accelerator pedal position sensor 2) | [Ignition switch: ON] | 5V |
| 107 | BR | Sensor power supply (EVAP control system pressure sensor) | [Ignition switch: ON] | 5V |
| 111 | OR | Sensor power supply (Refrigerant pressure sensor) | [Ignition switch: ON] | 5V |

[Figure PBIB3549E. Text in the figure: 1mSec/div; 2V/div.]
[Figure PBIB3550E. Text in the figure: 1mSec/div; 2V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-390] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 1. CHECK GROUND CONNECTIONS — 2007 350Z service manual, Engine Control System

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

Everyday words: crank sensor test, dies when hot, no start.

# [EC-391] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 2. CHECK CRANKSHAFT POSITION (CKP) SENSOR (POS) POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Disconnect crankshaft position (CKP) sensor (POS) (2) harness connector.
[Figure PBIB3506E.]
        1 : A/F sensor 1 (bank 1)
          [white arrow] : Vehicle front
2. Turn ignition switch ON.
3. Check voltage between CKP sensor (POS) terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB3312E. Text in the figure: #@酒; T.S..]
        **Voltage: Approximately 5V**
OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 3.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-391] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 3. CHECK CKP SENSOR (POS) POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between CKP sensor (POS) terminal 1 and ECM terminal 46. Refer to Wiring Diagram.
        **Continuity should exist.**
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-391] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 4. CHECK CKP SENSOR (POS) POWER SUPPLY CIRCUIT-III — 2007 350Z service manual, Engine Control System

Check harness for short to power and short to ground, between the following terminals.

| ECM terminal | Sensor terminal | Reference Wiring Diagram |
|---|---|---|
| 46 | CKP sensor (POS) terminal 1 | EC-388 |
| 64 | CMP sensor (PHASE) (bank 2) terminal 1 | EC-399 |
| 64 | EVT control position sensor (bank 2) terminal 1 | EC-532 |
| 103 | APP sensor terminal 4 | EC-643 |
| 107 | EVAP control system pressure sensor terminal 3 | EC-458 |
| 111 | Refrigerant pressure sensor terminal 1 | EC-711 |

OK or NG
  OK    >> GO TO 5.
  NG    >> Repair short to ground or short to power in harness or connectors.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-392] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 5. CHECK COMPONENTS — 2007 350Z service manual, Engine Control System

Check the following.
• Camshaft position sensor (PHASE) (bank 2) (Refer to EC-405, "Component Inspection" .)
• Exhaust valve timing control position sensor (bank 2) (Refer to EC-539, "Component Inspection" .)
• EVAP control system pressure sensor (Refer to EC-464, "Component Inspection" .)
• Refrigerant pressure sensor (Refer to ATC-80, "COMPONENT INSPECTION" .)
OK or NG
  OK    >> GO TO 6.
  NG    >> Replace malfunctioning component.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-392] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 6. CHECK APP SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-648, "Component Inspection" . OK or NG
  OK    >> GO TO 12.
  NG    >> GO TO 7.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-392] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 7. REPLACE ACCELERATOR PEDAL ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace accelerator pedal assembly.
2. Perform EC-77, "Accelerator Pedal Released Position Learning" .
3. Perform EC-77, "Throttle Valve Closed Position Learning" .
4. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

Everyday words: crank sensor test, dies when hot, no start.

# [EC-392] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 8. CHECK CKP SENSOR (POS) GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check the continuity between CKP sensor (POS) terminal 2 and ECM terminal 47. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground short to power.
OK or NG
  OK    >> GO TO 9.
  NG    >> Repair open circuit or short to ground or short to power in harness connectors.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-392] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 9. CHECK CKP SENSOR (POS) INPUT SIGNAL CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Check the continuity between CKP sensor (POS) terminal 3 and ECM terminal 37. Refer to Wiring Diagram.
        **Continuity should exist.**
2. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 10.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-393] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 10. CHECK CRANKSHAFT POSITION SENSOR (POS) — 2007 350Z service manual, Engine Control System

Refer to EC-393, "Component Inspection" . OK or NG
  OK    >> GO TO 11.
  NG    >> Replace CKP sensor (POS).

Everyday words: crank sensor test, dies when hot, no start.

# [EC-393] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 11. CHECK GEAR TOOTH — 2007 350Z service manual, Engine Control System

Visually check for chipping signal plate gear tooth. OK or NG
  OK    >> GO TO 12.
  NG    >> Replace the signal plate.

Everyday words: crank sensor test, dies when hot, no start.

# [EC-393] DTC P0335 CKP SENSOR (POS) › Diagnostic Procedure › 12. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

Everyday words: crank sensor test, dies when hot, no start.
