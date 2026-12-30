# [EC-160 to EC-164] DTC P0014 P0024 EVT CONTROL — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-160 to EC-164 (EC.pdf pages 160–164), parts group 23795, Revision: 2006 November.

In this file: Description (EC-160); CONSULT-III Reference Value in Data Monitor Mode (EC-160); On Board Diagnosis Logic (EC-161); DTC Confirmation Procedure (EC-161); Diagnostic Procedure (EC-162); Component Inspection (EC-164); Removal and Installation (EC-164).

# [EC-160] DTC P0014 P0024 EVT CONTROL › Description › SYSTEM DESCRIPTION — 2007 350Z service manual, Engine Control System

| Sensor | Input signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Crankshaft position sensor (POS) | Engine speed and piston position | Exhaust valve timing control | Exhaust valve timing control magnet retarder |
| Camshaft position sensor (PHASE) | Engine speed and piston position | Exhaust valve timing control | Exhaust valve timing control magnet retarder |
| Engine coolant temperature sensor | Engine coolant temperature | Exhaust valve timing control | Exhaust valve timing control magnet retarder |
| Exhaust valve timing control position sensor | Exhaust valve timing signal | Exhaust valve timing control | Exhaust valve timing control magnet retarder |
| Wheel sensor | Vehicle speed* | Exhaust valve timing control | Exhaust valve timing control magnet retarder |

*: This signal is sent to the ECM through CAN Communication line

# [EC-160] DTC P0014 P0024 EVT CONTROL › Description › SYSTEM DESCRIPTION (continued) — 2007 350Z service manual, Engine Control System

[Figure PBIB2765E. Text in the figure: Exhaust valve timing control; Advance angle; Retard angle; magnet retarder; Drum; Exhaust camshaft; TDC; Camshaft sprocket; pulley assembly; Exhaust valve.]
This mechanism magnetically controls cam phases continuously with the fixed operating angle of the exhaust valve. The ECM receives signals such as crankshaft position, camshaft position, engine speed, and engine coolant temperature. Then, the ECM sends ON/OFF pulse duty signals to the exhaust valve timing control magnet retarder depending on driving status. This makes it possible to control the shut/open timing of the exhaust valve to increase engine torque and output in a range of high engine speed.

# [EC-160] DTC P0014 P0024 EVT CONTROL › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| EXH/V TIM B1 EXH/V TIM B2 | • Engine: After warming up • Shift lever: Neutral • Air conditioner switch: OFF • No load | Idle | −5° - 5°CA |
| EXH/V TIM B1 EXH/V TIM B2 | • Engine: After warming up • Shift lever: Neutral • Air conditioner switch: OFF • No load | Around 2,500 rpm while the engine speed is rising | Approx. 0° - 30°CA |
| EX VTC DTY B1 EX VTC DTY B2 | • Engine: After warming up • Shift lever: Neutral • Air conditioner switch: OFF • No load | Idle | 0% - 2% |
| EX VTC DTY B1 EX VTC DTY B2 | • Engine: After warming up • Shift lever: Neutral • Air conditioner switch: OFF • No load | Around 2,500 rpm while the engine speed is rising | Approx. 0% - 70% |

# [EC-161] DTC P0014 P0024 EVT CONTROL › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | Detecting condition | Possible cause |
|---|---|---|---|
| P0014 0014 (Bank 1) | Exhaust valve timing control performance | There is a gap between angle of target and phase-control angle degree. | • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) • Exhaust valve timing control position sensor • Exhaust valve timing control magnet retarder • Accumulation of debris to the signal pick-up portion of the camshaft • Timing chain installation • Exhaust valve timing control pulley assembly |

# [EC-161] DTC P0014 P0024 EVT CONTROL › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Trouble diagnosis name | Detecting condition | Possible cause |
|---|---|---|---|
| P0024 0024 (Bank 2) | Exhaust valve timing control performance | There is a gap between angle of target and phase-control angle degree. | • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) • Exhaust valve timing control position sensor • Exhaust valve timing control magnet retarder • Accumulation of debris to the signal pick-up portion of the camshaft • Timing chain installation • Exhaust valve timing control pulley assembly |

# [EC-161] DTC P0014 P0024 EVT CONTROL › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, the ECM enters fail-safe mode.

| Detected items | Engine operating condition in fail-safe mode |
|---|---|
| Exhaust valve timing control | The signal is not energized to the Exhaust valve timing control magnet retarder and the magnet retarder control does not function. |

# [EC-161] DTC P0014 P0024 EVT CONTROL › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Always drive at a safe speed.**
**NOTE:**
• If DTC P0014 or P0024 is displayed with DTC P0078, P0084, P1078 or P1084, first perform trouble diagnosis for DTC P0078, P0084 or P1078, P1084. Refer to EC-190, "DTC P0078 P0084 EVT CON- TROL MAGNET RETARDER"  or EC-528, "DTC P1078 P1084 EVT CONTROL POSITION SENSOR" .
• If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is between 10V and 16V at idle.**

# [EC-161] DTC P0014 P0024 EVT CONTROL › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON and select “DATA MONITOR” mode with CONSULT-III.
2. Start engine and warm it up to the normal operating temperature.
3. Maintain the following conditions for at least 6 consecutive seconds. Hold the accelerator pedal as steady as possible.

|  |  |
|---|---|
| ENG SPEED | 500 - 2,000 rpm (A constant rotation is maintained.) |
| COOLAN TEMP/S | More than 60°C (140°F) |
| B/FUEL SCHDL | More than 3.5 msec |
| Shift lever | P or N (A/T), neutral (M/T) position |

4. Let engine idle for 10 seconds.
5. Check 1st trip DTC.
6. If 1st trip DTC is detected, go to EC-162, "Diagnostic Procedure" . If 1st trip DTC is not detected, go to next step.
7. Maintain the following conditions for at least 20 consecutive seconds.

(NOT THE END: step 8 and the rest are on [EC-161]. Search for them before giving this procedure.)

# [EC-161] DTC P0014 P0024 EVT CONTROL › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

|  |  |
|---|---|
| ENG SPEED | 1,700 - 2,950 rpm (A constant rotation is maintained.) |
| COOLAN TEMP/S | More than 70°C (158°F) |
| Shift lever | 1st or 2nd position |

          Driving vehicle uphill
  Driving location uphill    (Increased engine load will help maintain the driving
          conditions required for this test.)

# [EC-162] DTC P0014 P0024 EVT CONTROL › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

8. Check 1st trip DTC.
9. If 1st trip DTC is detected, go to EC-162, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-162] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 1. INSPECTION START — 2007 350Z service manual, Engine Control System

Do you have CONSULT-III? Yes or No
  Yes    >> GO TO 2.
  No    >> GO TO 3.

# [EC-162] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 2. CHECK FUNCTION OF EXHAUST VALVE TIMING CONTROL-I — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “EXH V/T ANGLE” in “ACTIVE TEST” mode with CONSULT-III.
3. Start engine and keep the engine speed at 2,500 rpm, then touch “START”.
4. Make sure that the values of “EXH/V TIM B1” and “EXH/V TIM B2” change when touching “UP” or “DOWN”.
OK or NG
  OK    >> GO TO 12.
  NG    >> GO TO 4.

# [EC-162] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 3. CHECK FUNCTION OF EXHAUST VALVE TIMING CONTROL-II — 2007 350Z service manual, Engine Control System

**Without CONSULT-III**
1. Start engine and keep the engine speed at 2,500 rpm, then touch “START”.
2. Read the voltage signal between ECM terminal 6 (bank 1), 7 (bank 2) and ground with oscilloscope.
3. Verify that the oscilloscope screen shows the signal wave as shown below.
[Figure PBIB3542E. Text in the figure: 5V/div.]
OK or NG
  OK    >> GO TO 12.
  NG    >> GO TO 4.

# [EC-162] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 4. CHECK EXHAUST VALVE TIMING CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System

Refer to EC-164, "Component Inspection" . OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-162] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 5. REPLACE EXHAUST VALVE TIMING CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System

1. Replace exhaust valve timing control magnet retarder.
2. Perform EC-76, "Exhaust Valve Timing Control Learning" .
        **>> INSPECTION END**

# [EC-163] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 6. CHECK EXHAUST VALVE TIMING CONTROL POSITION SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-539, "Component Inspection" . OK or NG
  OK    >> GO TO 7.
  NG    >> Replace malfunctioning exhaust valve timing control position sensor.

# [EC-163] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 7. CHECK CRANKSHAFT POSITION SENSOR (POS) — 2007 350Z service manual, Engine Control System

Refer to EC-393, "Component Inspection" . OK or NG
  OK    >> GO TO 8.
  NG    >> Replace crankshaft position sensor (POS).

# [EC-163] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 8. CHECK CAMSHAFT POSITION SENSOR (PHASE) — 2007 350Z service manual, Engine Control System

Refer to EC-405, "Component Inspection" . OK or NG
  OK    >> GO TO 9.
  NG    >> Replace malfunctioning camshaft position sensor (PHASE).

# [EC-163] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 9. CHECK CAMSHAFT (EXH) — 2007 350Z service manual, Engine Control System

Check the following.
• Accumulation of debris to the signal plate of camshaft rear end
[Figure PBIB3534E.]
• Chipping signal plate of camshaft rear end
OK or NG
  OK    >> GO TO 10.
  NG    >> Remove debris and clean the signal plate of camshaft
          rear end or malfunctioning replace camshaft.

# [EC-163] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 10. CHECK TIMING CHAIN INSTALLATION — 2007 350Z service manual, Engine Control System

Check service records for any recent repairs that may cause timing chain misaligned.
**Are there any service records that may cause timing chain misaligned?**
Yes or No
  Yes    >> Check timing chain installation. Refer to EM-53, "TIMING CHAIN" .
  No    >> GO TO 11.

# [EC-163] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 11. REPLACE EXHAUST VALVE TIMING CONTROL PULLEY ASSEMBLY — 2007 350Z service manual, Engine Control System

1. Replace exhaust valve timing control pulley assembly and exhaust valve timing control magnet retarder. Refer to EM-72, "CAMSHAFT"  and EM-44, "FRONT TIMING CHAIN CASE" .
2. Perform EC-76, "Exhaust Valve Timing Control Learning" .
        **>> INSPECTION END**

# [EC-164] DTC P0014 P0024 EVT CONTROL › Diagnostic Procedure › 12. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . For Wiring Diagram, refer to EC-388  for crankshaft position sensor (POS) and EC-397  for camshaft position sensor (PHASE).
        **>> INSPECTION END**

# [EC-164] DTC P0014 P0024 EVT CONTROL › Component Inspection › EXHAUST VALVE TIMING CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System

1. Disconnect exhaust valve timing control magnet retarder harness connector.
2. Check resistance between exhaust valve timing control magnet retarder terminals 1 and 2.
[Figure PBIB3469E. Text in the figure: T.S..]
        **Resistance: 9.0 - 11.0Ω [at 20°C (68°F)]**
3. If NG, replace exhaust valve timing control magnet retarder and go to the next step.
4. Perform EC-76, "Exhaust Valve Timing Control Learning" .

# [EC-164] DTC P0014 P0024 EVT CONTROL › Removal and Installation › EXHAUST VALVE TIMING CONTROL MAGNET RETARDER — 2007 350Z service manual, Engine Control System

Refer to EM-44, "FRONT TIMING CHAIN CASE" .
