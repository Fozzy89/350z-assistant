# [EC-156 to EC-159] DTC P0011, P0021 IVT CONTROL — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-156 to EC-159 (EC.pdf pages 156–159), parts group 23796, Revision: 2006 November.

In this file: Description (EC-156); CONSULT-III Reference Value in Data Monitor Mode (EC-156); On Board Diagnosis Logic (EC-157); DTC Confirmation Procedure (EC-157); Diagnostic Procedure (EC-158); Component Inspection (EC-159); Removal and Installation (EC-159).

# [EC-156] DTC P0011, P0021 IVT CONTROL › Description › SYSTEM DESCRIPTION — 2007 350Z service manual, Engine Control System

| Sensor | Input signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Crankshaft position sensor (POS) | Engine speed and piston position | Intake valve timing control | Intake valve timing control solenoid valve |
| Camshaft position sensor (PHASE) | Engine speed and piston position | Intake valve timing control | Intake valve timing control solenoid valve |
| Engine coolant temperature sensor | Engine coolant temperature | Intake valve timing control | Intake valve timing control solenoid valve |
| Wheel sensor | Vehicle speed* | Intake valve timing control | Intake valve timing control solenoid valve |

*: This signal is sent to the ECM through CAN Communication line
[Figure PBIB3535E. Text in the figure: IVT control vane; Cam sprocket; Intake camshaft; Intake; IVT; Exhaust; TDC; valve; control; Drain; Exhaust valve; Oil pressure; Retard angle (Figure 1); Advance angle (Figure 2); Retension (Figure 3).]

# [EC-156] DTC P0011, P0021 IVT CONTROL › Description › SYSTEM DESCRIPTION (continued) — 2007 350Z service manual, Engine Control System

This mechanism hydraulically controls cam phases continuously with the fixed operating angle of the intake valve. The ECM receives signals such as crankshaft position, camshaft position, engine speed, and engine coolant temperature. Then, the ECM sends ON/OFF pulse duty signals to the intake valve timing control solenoid valve depending on driving status. This makes it possible to control the shut/open timing of the intake valve to increase engine torque in low/mid speed range and output in high-speed range.

# [EC-156] DTC P0011, P0021 IVT CONTROL › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| INT/V TIM(B1) INT/V TIM(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) • Air conditioner switch: OFF • No load | Idle | −5° - 5°CA |
| INT/V TIM(B1) INT/V TIM(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) • Air conditioner switch: OFF • No load | 2,000 rpm | Approx. 0° - 30°CA |
| INT/V SOL(B1) INT/V SOL(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) • Air conditioner switch: OFF • No load | Idle | 0% - 2% |

# [EC-156] DTC P0011, P0021 IVT CONTROL › CONSULT-III Reference Value in Data Monitor Mode (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| INT/V SOL(B1) INT/V SOL(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) • Air conditioner switch: OFF • No load | 2,000 rpm | Approx. 0% - 50% |

# [EC-157] DTC P0011, P0021 IVT CONTROL › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | Detecting condition | Possible cause |
|---|---|---|---|
| P0011 0011 (Bank 1) | Intake valve timing control performance | There is a gap between angle of target and phase-control angle degree. | • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) • Intake valve timing control solenoid valve • Accumulation of debris to the signal pick-up portion of the camshaft • Timing chain installation • Foreign matter caught in the oil groove for intake valve timing control |
| P0021 0021 (Bank 2) | Intake valve timing control performance | There is a gap between angle of target and phase-control angle degree. | • Crankshaft position sensor (POS) • Camshaft position sensor (PHASE) • Intake valve timing control solenoid valve • Accumulation of debris to the signal pick-up portion of the camshaft • Timing chain installation • Foreign matter caught in the oil groove for intake valve timing control |

# [EC-157] DTC P0011, P0021 IVT CONTROL › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, the ECM enters fail-safe mode.

| Detected items | Engine operating condition in fail-safe mode |
|---|---|
| Intake valve timing control | The signal is not energized to the solenoid valve and the valve control does not function. |

# [EC-157] DTC P0011, P0021 IVT CONTROL › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Always drive at a safe speed.**
**NOTE:**
• If DTC P0011 or P0021 is displayed with DTC P0075 or P0081, first perform trouble diagnosis for DTC P0075 or P0081. Refer to EC-183, "DTC P0075, P0081 IVT CONTROL SOLENOID VALVE" .
• If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is between 10V and 16V at idle.**

# [EC-157] DTC P0011, P0021 IVT CONTROL › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON and select “DATA MONITOR” mode with CONSULT-III.
2. Start engine and warm it up to the normal operating temperature.
3. Maintain the following conditions for at least 6 consecutive seconds. Hold the accelerator pedal as steady as possible.

|  |  |
|---|---|
| ENG SPEED | 500 - 2,000 rpm (A constant rotation is maintained.) |
| COOLANT TEMP/S | More than 60°C (140°F) |
| B/FUEL SCHDL | More than 3.5 msec |
| Shift lever | P or N (A/T), neutral (M/T) position |

4. Let engine idle for 10 seconds.
5. Check 1st trip DTC.
6. If 1st trip DTC is detected, go to EC-158, "Diagnostic Procedure" . If 1st trip DTC is not detected, go to next step.
7. Maintain the following conditions for at least 20 consecutive seconds.

(NOT THE END: step 8 and the rest are on [EC-157]. Search for them before giving this procedure.)

# [EC-157] DTC P0011, P0021 IVT CONTROL › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 7 come before this, on [EC-157].)

|  |  |
|---|---|
| ENG SPEED | 1,700 - 3,175 rpm (A constant rotation is maintained.) |
| COOLANT TEMP/S | More than 70°C (158°F) |
| Shift lever | 1st or 2nd position |
| Driving location uphill | Driving vehicle uphill (Increased engine load will help maintain the driving conditions required for this test.) |

8. Check 1st trip DTC.
9. If 1st trip DTC is detected, go to EC-158, "Diagnostic Procedure" .

# [EC-158] DTC P0011, P0021 IVT CONTROL › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-158] DTC P0011, P0021 IVT CONTROL › Diagnostic Procedure › 1. CHECK OIL PRESSURE WARNING LAMP — 2007 350Z service manual, Engine Control System

1. Start engine.
2. Check oil pressure warning lamp and confirm it is not illuminated.
[Figure PBIA8559J.]
OK or NG
  OK    >> GO TO 2.
  NG    >> Go to LU-7, "OIL PRESSURE CHECK" .

# [EC-158] DTC P0011, P0021 IVT CONTROL › Diagnostic Procedure › 2. CHECK INTAKE VALVE TIMING CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-159, "Component Inspection" . OK or NG
  OK    >> GO TO 3.
  NG    >> Replace malfunctioning intake valve timing control solenoid valve.

# [EC-158] DTC P0011, P0021 IVT CONTROL › Diagnostic Procedure › 3. CHECK CRANKSHAFT POSITION SENSOR (POS) — 2007 350Z service manual, Engine Control System

Refer to EC-393, "Component Inspection" . OK or NG
  OK    >> GO TO 4.
  NG    >> Replace crankshaft position sensor (POS).

# [EC-158] DTC P0011, P0021 IVT CONTROL › Diagnostic Procedure › 4. CHECK CAMSHAFT POSITION SENSOR (PHASE) — 2007 350Z service manual, Engine Control System

Refer to EC-405, "Component Inspection" . OK or NG
  OK    >> GO TO 5.
  NG    >> Replace malfunctioning camshaft position sensor (PHASE).

# [EC-158] DTC P0011, P0021 IVT CONTROL › Diagnostic Procedure › 5. CHECK CAMSHAFT (INT) — 2007 350Z service manual, Engine Control System

Check the following.
• Accumulation of debris to the signal plate of camshaft rear end
[Figure PBIB3533E.]
• Chipping signal plate of camshaft rear end
OK or NG
  OK    >> GO TO 6.
  NG    >> Remove debris and clean the signal plate of camshaft
          rear end or replace camshaft.

# [EC-159] DTC P0011, P0021 IVT CONTROL › Diagnostic Procedure › 6. CHECK TIMING CHAIN INSTALLATION — 2007 350Z service manual, Engine Control System

Check service records for any recent repairs that may cause timing chain misaligned.
**Are there any service records that may cause timing chain misaligned?**
Yes or No
  Yes    >> Check timing chain installation. Refer to EM-53, "TIMING CHAIN" .
  No    >> GO TO 7.

# [EC-159] DTC P0011, P0021 IVT CONTROL › Diagnostic Procedure › 7. CHECK LUBRICATION CIRCUIT — 2007 350Z service manual, Engine Control System

Refer to EM-74, "INSPECTION AFTER REMOVAL" . OK or NG
  OK    >> GO TO 8.
  NG    >> Clean lubrication line.

# [EC-159] DTC P0011, P0021 IVT CONTROL › Diagnostic Procedure › 8. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . For Wiring Diagram, refer to EC-388  for crankshaft position sensor (POS) and EC-397  for camshaft position sensor (PHASE).
        **>> INSPECTION END**

# [EC-159] DTC P0011, P0021 IVT CONTROL › Component Inspection › INTAKE VALVE TIMING CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

1. Disconnect intake valve timing control solenoid valve harness connector.
2. Check resistance between intake valve timing control solenoid valve as follows.
[Figure PBIB0193E. Text in the figure: DISCONNECT; T.S..]

| Terminal | Resistance |
|---|---|
| 1 and 2 | 7.0 - 7.5Ω [at 20°C (68°F)] |
| 1 or 2 and ground | ∞ Ω (Continuity should not exist.) |

    If NG, replace intake valve timing control solenoid valve. If OK, go to next step.
3. Remove intake valve timing control solenoid valve.
4. Provide 12V DC between intake valve timing control solenoid valve terminals and then interrupt it. Make sure that the plunger moves as shown in the figure.
[Figure PBIB2275E. Text in the figure: DISCONNECT; T.S.; FUSE; BAT.]
    **CAUTION:**
    **Do not apply 12V DC continuously for 5 seconds or more. Doing so may result in damage to the coil in intake valve timing control solenoid valve.**

# [EC-159] DTC P0011, P0021 IVT CONTROL › Component Inspection › INTAKE VALVE TIMING CONTROL SOLENOID VALVE (continued) — 2007 350Z service manual, Engine Control System

If NG, replace intake valve timing control solenoid valve.
    **NOTE:**
    **Always replace O-ring when intake valve timing control solenoid valve is removed.**

# [EC-159] DTC P0011, P0021 IVT CONTROL › Removal and Installation › INTAKE VALVE TIMING CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

Refer to EM-53, "TIMING CHAIN" .
