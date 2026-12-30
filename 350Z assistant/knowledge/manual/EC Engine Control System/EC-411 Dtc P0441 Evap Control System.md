# [EC-411 to EC-415] DTC P0441 EVAP CONTROL SYSTEM — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-411 to EC-415 (EC.pdf pages 411–415), parts group 14950, Revision: 2006 November.

In this file: System Description (EC-411); On Board Diagnosis Logic (EC-411); DTC Confirmation Procedure (EC-411); Overall Function Check (EC-412); Diagnostic Procedure (EC-413).

# [EC-411] DTC P0441 EVAP CONTROL SYSTEM › System Description — 2007 350Z service manual, Engine Control System

**NOTE:**
**If DTC P0441 is displayed with other DTC such as P2122, P2123, P2127, P2128 or P2138, first perform trouble diagnosis for other DTC.**
[Figure PBIB1026E. Text in the figure: Air cleaner; Mass air flow sensor; EVAP canister; EVAP control system pressure sensor; Throttle; purge volume; valve; control solenoid; Refueling EVAP vapor cut valve; vent control; EVAP; Fuel tank temperature sensor; canister; Fuel tank; Fuel level sensor.]
In this evaporative emission (EVAP) control system, purge flow occurs during non-closed throttle conditions. Purge volume is related to air intake volume. Under normal purge conditions (non-closed throttle), the EVAP canister purge volume control solenoid valve is open to admit purge flow. Purge flow exposes the EVAP control system pressure sensor to intake manifold vacuum.

# [EC-411] DTC P0441 EVAP CONTROL SYSTEM › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

Under normal conditions (non-closed throttle), sensor output voltage indicates if pressure drop and purge flow are adequate. If not, a malfunction is determined.

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0441 0441 | EVAP control system incorrect purge flow | EVAP control system does not operate properly, EVAP control system has a leak between intake manifold and EVAP control system pressure sensor. | • EVAP canister purge volume control solenoid valve stuck closed • EVAP control system pressure sensor and the circuit • Loose, disconnected or improper connection of rubber tube • Blocked rubber tube • Cracked EVAP canister • EVAP canister purge volume control solenoid valve circuit • Accelerator pedal position sensor • Blocked purge port • EVAP canister vent control valve |

# [EC-411] DTC P0441 EVAP CONTROL SYSTEM › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Always drive vehicle at a safe speed.**
**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Always perform test at a temperature of 5°C (41°F) or more.**

# [EC-412] DTC P0441 EVAP CONTROL SYSTEM › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Start engine and let it idle for at least 70 seconds.
4. Select “PURG FLOW P0441” of “EVAPORATIVE SYSTEM” in “DTC & SRT CONFIRMATION” mode with CONSULT-III.
5. Touch “START”. If “COMPLETED” is displayed, go to step 7.
6. When the following conditions are met, “TESTING” will be displayed on the CONSULT-III screen. Maintain the conditions continuously until “TESTING” changes to “COMPLETED”. (It will take at least 35 seconds.)

| Shift lever | Suitable position |
|---|---|
| VHCL SPEED SE | 32 - 120 km/h (20 - 75 MPH) |
| ENG SPEED | 500 - 3,000 rpm |
| B/FUEL SCHDL | 1.3 - 9.0 msec |
| COOLAN TEMP/S | 70 - 100°C (158 - 212°F) |

    **If “TESTING” is not changed for a long time, retry from step 2.**
7. Make sure that “OK” is displayed after touching “SELF-DIAG RESULTS”. If “NG” is displayed, refer to EC-413, "Diagnostic Procedure" .

# [EC-412] DTC P0441 EVAP CONTROL SYSTEM › Overall Function Check — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall monitoring function of the EVAP control system purge flow monitoring. During this check, a 1st trip DTC might not be confirmed.
**WITH GST**
1. Lift up drive wheels.
2. Start engine (VDC switch or TCS switch OFF) and warm it up to normal operating temperature.
3. Turn ignition switch OFF, wait at least 10 seconds.
4. Start engine and wait at least 70 seconds.
5. Set voltmeter probes to ECM terminals 102 (EVAP control system pressure sensor signal) and ground.
[Figure PBIB3570E. Text in the figure: H.S.; 102.]
6. Check EVAP control system pressure sensor value at idle speed and note it.
7. Establish and maintain the following conditions for at least 1 minute.

| Air conditioner switch | ON |
|---|---|
| Headlamp switch | ON |
| Rear window defogger switch | ON |
| Engine speed | Approx. 3,000 rpm |
| Shift lever | Any position other than P, N or R |
8. Verify that EVAP control system pressure sensor value stays 0.1V less than the value at idle speed (measured at step 6) for at least 1 second.
9. If NG, go to EC-413, "Diagnostic Procedure" .

# [EC-413] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 1. CHECK EVAP CANISTER — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check EVAP canister for cracks.
OK or NG
  OK (With CONSULT-III)>>GO TO 2. OK (Without CONSULT-III)>>GO TO 3.
  NG    >> Replace EVAP canister.

# [EC-413] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 2. CHECK PURGE FLOW — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Disconnect vacuum hose connected to EVAP canister purge volume control solenoid valve at EVAP service port and install vacuum gauge. For the location of EVAP service port, refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" .
2. Start engine and let it idle.
3. Select “PURG VOL CONT/V” in “ACTIVE TEST” mode with CONSULT-III.
4. Rev engine up to 2,000 rpm.
5. Touch “Qd” and “Qu” on CONSULT-III screen to adjust “PURG VOL CONT/V” opening and check vacuum existence.

| PURG VOL CONT/V | Vacuum |
|---|---|
| 100% | Should exist. |
| 0% | Should not exist. |

OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 4.

# [EC-413] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 3. CHECK PURGE FLOW — 2007 350Z service manual, Engine Control System

**Without CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Stop engine.
3. Disconnect vacuum hose connected to EVAP canister purge volume control solenoid valve at EVAP service port and install vacuum gauge. For the location of EVAP service port, refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" .
4. Start engine and let it idle.
        **Do not depress accelerator pedal even slightly**
5. Check vacuum gauge indication before 60 seconds passed after starting engine.
        **Vacuum should not exist.**
6. Revving engine up to 2,000 rpm after 100 seconds passed after starting engine.
        **Vacuum should exist.**
OK or NG
  OK    >> GO TO 7.
  NG    >> GO TO 4.

# [EC-414] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 4. CHECK EVAP PURGE LINE — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check EVAP purge line for improper connection or disconnection. Refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" .
OK or NG
  OK    >> GO TO 5.
  NG    >> Repair it.

# [EC-414] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 5. CHECK EVAP PURGE HOSE AND PURGE PORT — 2007 350Z service manual, Engine Control System

1. Disconnect purge hoses connected to EVAP service port A  and EVAP canister purge volume control solenoid valve B .
[Figure SEF367U. Text in the figure: EVAP service port; EVAP canister; purge volume; control solenoid; valve; Intake manifold.]
2. Blow air into each hose and EVAP purge port C .
3. Check that air flows freely.
[Figure SEF368U. Text in the figure: Intake manifold.]
OK or NG
  OK (With CONSULT-III)>>GO TO 6. OK (Without CONSULT-III)>>GO TO 7.
  NG    >> Repair or clean hoses and/or purge port.

# [EC-414] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 6. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Start engine.
2. Perform “PURG VOL CONT/V” in “ACTIVE TEST” mode with CONSULT-III. Check that engine speed varies according to the valve opening.
OK or NG
  OK    >> GO TO 8.
  NG    >> GO TO 7.

# [EC-414] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 7. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-436, "Component Inspection" . OK or NG
  OK    >> GO TO 8.
  NG    >> Replace EVAP canister purge volume control solenoid valve.

# [EC-415] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 8. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR CONNECTOR — 2007 350Z service manual, Engine Control System

1. Disconnect EVAP control system pressure sensor harness connector.
2. Check connectors for water.
        **Water should not exist.**
OK or NG
  OK    >> GO TO 9.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-415] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 9. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR FUNCTION — 2007 350Z service manual, Engine Control System

Refer to EC-457, "DTC Confirmation Procedure"  for DTC P0452 and EC-466, "DTC Confirmation Procedure" for P0453. OK or NG
  OK    >> GO TO 10.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-415] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 10. CHECK RUBBER TUBE FOR CLOGGING — 2007 350Z service manual, Engine Control System

1. Disconnect rubber tube connected to EVAP canister vent control valve.
2. Check the rubber tube for clogging.
OK or NG
  OK    >> GO TO 11.
  NG    >> Clean the rubber tube using an air blower.

# [EC-415] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 11. CHECK EVAP CANISTER VENT CONTROL VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-442, "Component Inspection" . OK or NG
  OK    >> GO TO 12.
  NG    >> Replace EVAP canister vent control valve.

# [EC-415] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 12. CHECK EVAP PURGE LINE — 2007 350Z service manual, Engine Control System

Inspect EVAP purge line (pipe and rubber tube). Check for evidence of leaks. Refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" . OK or NG
  OK    >> GO TO 13.
  NG    >> Replace it.

# [EC-415] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 13. CLEAN EVAP PURGE LINE — 2007 350Z service manual, Engine Control System

Clean EVAP purge line (pipe and rubber tube) using air blower.
        >> GO TO 14.

# [EC-415] DTC P0441 EVAP CONTROL SYSTEM › Diagnostic Procedure › 14. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
