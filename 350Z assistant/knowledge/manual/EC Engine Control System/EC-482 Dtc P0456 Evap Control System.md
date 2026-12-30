# [EC-482 to EC-489] DTC P0456 EVAP CONTROL SYSTEM — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-482 to EC-489 (EC.pdf pages 482–489), parts group 14950, Revision: 2006 November.

In this file: On Board Diagnosis Logic (EC-482); DTC Confirmation Procedure (EC-483); Overall Function Check (EC-483); Diagnostic Procedure (EC-484).

# [EC-482] DTC P0456 EVAP CONTROL SYSTEM › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

This diagnosis detects very small leaks in the EVAP line between fuel tank and EVAP canister purge volume control solenoid valve, using the intake manifold vacuum in the same way as conventional EVAP small leak diagnosis. If ECM judges a leak which corresponds to a very small leak, the very small leak P0456 will be detected. If ECM judges a leak equivalent to a small leak, EVAP small leak P0442 will be detected. If ECM judges there are no leaks, the diagnosis will be OK.
[Figure PBIB1026E. Text in the figure: Air cleaner; Mass air flow sensor; EVAP canister; EVAP control system pressure sensor; Throttle; purge volume; valve; control solenoid; Refueling EVAP vapor cut valve; vent control; EVAP; Fuel tank temperature sensor; canister; Fuel tank; Fuel level sensor.]

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|

          • Incorrect fuel tank vacuum relief valve
          • Incorrect fuel filler cap used
          • Fuel filler cap remains open or fails to close.
          • Foreign matter caught in fuel filler cap.

# [EC-482] DTC P0456 EVAP CONTROL SYSTEM › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

• Leak is in line between intake manifold and EVAP canister purge volume control solenoid valve.
          • Foreign matter caught in EVAP canister vent control valve.
          • EVAP canister or fuel tank leaks
          • EVAP purge line (pipe and rubber tube) leaks
          • EVAP purge line rubber tube bent
          Evaporative emission    •    •
          EVAP system has a very small leak.    Loose or disconnected rubber tube
  P0456    control system very
  0456    small leak (negative    • EVAP system does not operate prop- • EVAP canister vent control valve and the circuit
          erly.    •
          pressure check)    EVAP canister purge volume control solenoid
          valve and the circuit
          • Fuel tank temperature sensor
          • O-ring of EVAP canister vent control valve is missing or damaged
          • EVAP canister is saturated with water
          • EVAP control system pressure sensor
          • Refueling EVAP vapor cut valve
          • ORVR system leaks
          • Fuel level sensor and the circuit
          • Foreign matter caught in EVAP canister purge volume control solenoid valve

# [EC-483] DTC P0456 EVAP CONTROL SYSTEM › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

**CAUTION:**
• Use only a genuine NISSAN fuel filler cap as a replacement. If an incorrect fuel filler cap is used, the MIL may come on.
• If the fuel filler cap is not tightened properly, the MIL may come on.
• Use only a genuine NISSAN rubber tube as a replacement.

# [EC-483] DTC P0456 EVAP CONTROL SYSTEM › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
• If DTC P0456 is displayed with P0442, first perform trouble diagnosis for DTC P0456.
• After repair, make sure that the hoses and clips are installed properly.
• If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION:**
• Open engine hood before conducting following procedure.
• If any of following conditions are met just before the DTC confirmation procedure, leave the vehicle for more than 1 hour.
– Fuel filler cap is removed.
– Refilled or drained the fuel.
– EVAP component parts is/are removed.
• Before performing the following procedure, confirm that battery voltage is more than 11V at idle.

# [EC-483] DTC P0456 EVAP CONTROL SYSTEM › DTC Confirmation Procedure › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON and select “DATA MONITOR” mode with CONSULT-III.
2. Make sure the following conditions are met.
    **FUEL LEVEL SE: 0.25 - 1.4V COOLAN TEMP/S: 0 - 32°C (32 - 90°F) FUEL T/TMP SE: 0 - 35°C (32 - 95°F) INT/A TEMP SE: More than 0°C (32°F)**
    If NG, turn ignition switch OFF and leave the vehicle in a cool place (soak the vehicle) or refilling/draining fuel until the output voltage condition of the “FUEL LEVEL SE” meets within the range above and leave the vehicle for more than 1 hour. Then start from step 1).
3. Turn ignition switch OFF and wait at least 10 seconds.
4. Turn ignition switch ON.
5. Select “EVAP V/S LEAK P0456/P1456” of “EVAPORATIVE SYSTEM” in “DTC WORK SUPPORT” mode with CONSULT-III. Follow the instruction displayed.
6. Make sure that “OK” is displayed. If “NG” is displayed, refer to EC-484, "Diagnostic Procedure" .
    **NOTE:**

# [EC-483] DTC P0456 EVAP CONTROL SYSTEM › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

• If the engine speed cannot be maintained within the range displayed on CONSULT-III screen, go to EC-71, "Basic Inspection" .
    • Make sure that EVAP hoses are connected to EVAP canister purge volume control solenoid valve properly.

# [EC-483] DTC P0456 EVAP CONTROL SYSTEM › Overall Function Check › WITH GST — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall function of the EVAP very small leak function. During this check, a 1st trip DTC might not be confirmed.
**CAUTION:**
• Never use compressed air, doing so may damage the EVAP system.
• Do not start engine.
• Do not exceeded 4.12 kPa (0.042 kg/cm² , 0.6 psi).
1. Attach the EVAP service port adapter securely to the EVAP service port. For the location of EVAP service port, refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" .

(NOT THE END: step 2 and the rest are on [EC-484]. Search for them before giving this procedure.)

# [EC-484] DTC P0456 EVAP CONTROL SYSTEM › Overall Function Check › WITH GST (continued) — 2007 350Z service manual, Engine Control System

(Step 1 comes before this, on [EC-483].)

2. Set the pressure pump and a hose.
[Figure SEF462UI. Text in the figure: Adapter for EVAP service port; EVAP; service; port; Pressure pump.]
3. Also set a vacuum gauge via 3-way connector and a hose.
4. Turn ignition switch ON.
5. Connect GST and select Service $08.
6. Using Service $08 control the EVAP canister vent control valve (close).
7. Apply pressure and make sure the following conditions are satisfied.
    **Pressure to be applied: 2.7 kPa (20 mmHg, 0.79 inHg) Time to be waited after the pressure drawn in to the EVAP system and the pressure to be dropped: 60 seconds and the pressure should not be dropped more than 0.4 kPa (3 mmHg, 0.12 inHg).**
    If NG, go to EC-484, "Diagnostic Procedure" . If OK, go to next step.
8. Disconnect GST.
9. Start engine and warm it up to normal operating temperature.
10. Turn ignition switch OFF and wait at least 10 seconds.
11. Restart engine and let it idle for 90 seconds.
12. Keep engine speed at 2,000 rpm for 30 seconds.
13. Turn ignition switch OFF.
    **NOTE:**
    **For more information, refer to GST Instruction Manual.**

# [EC-484] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 1. CHECK FUEL FILLER CAP DESIGN — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check for genuine NISSAN fuel filler cap design.
[Figure SEF915U. Text in the figure: NISSAN.]
OK or NG
  OK    >> GO TO 2.
  NG    >> Replace with genuine NISSAN fuel filler cap.

# [EC-484] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 2. CHECK FUEL FILLER CAP INSTALLATION — 2007 350Z service manual, Engine Control System

Check that the cap is tightened properly by rotating the cap clockwise. OK or NG
  OK    >> GO TO 3.
  NG    >> 1. Open fuel filler cap, then clean cap and fuel filler neck threads using air blower.
          2. Retighten until ratcheting sound is heard.

# [EC-484] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 3. CHECK FUEL FILLER CAP FUNCTION — 2007 350Z service manual, Engine Control System

Check for air releasing sound while opening the fuel filler cap. OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-485] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 4. CHECK FUEL TANK VACUUM RELIEF VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-36, "FUEL TANK VACUUM RELIEF VALVE (BUILT INTO FUEL FILLER CAP)" . OK or NG
  OK    >> GO TO 5.
  NG    >> Replace fuel filler cap with a genuine one.

# [EC-485] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 5. INSTALL THE PRESSURE PUMP — 2007 350Z service manual, Engine Control System

To locate the EVAP leak, install EVAP service port adapter and pressure pump to EVAP service port securely. For the location of EVAP service port, refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" .
[Figure SEF916U. Text in the figure: EVAP service port adapter; EVAP; service; port; Pressure; pump.]
**NOTE:**
**Improper installation of the EVAP service port adapter to the EVAP service port may cause leaking.**
  With CONSULT-III>>GO TO 6. Without CONSULT-III>>GO TO 7.

# [EC-485] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 6. CHECK FOR EVAP LEAK — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “EVAP SYSTEM CLOSE” of “WORK SUPPORT” mode with CONSULT-III.
3. Touch “START” and apply pressure into the EVAP line until the pressure indicator reaches the middle of the bar graph.
    **CAUTION:**
    • Never use compressed air or a high pressure pump.
    • Do not exceed 4.12 kPa (0.042 kg/cm² , 0.6 psi) of pressure in the system.
4. Using EVAP leak detector, locate the EVAP leak. For the leak detector, refer to the instruction manual for more details. Refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" .
[Figure SEF200U. Text in the figure: Leak detector.]
OK or NG
  OK    >> GO TO 8.
  NG    >> Repair or replace.

# [EC-486] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 7. CHECK FOR EVAP LEAK — 2007 350Z service manual, Engine Control System

**Without CONSULT-III**
1. Turn ignition switch OFF.
2. Apply 12 volts DC to EVAP canister vent control valve. The valve will close. (Continue to apply 12 volts until the end of test.)
[Figure PBIB1086E. Text in the figure: View from under the vehicle; EVAP control; system pressure sensor; EVAP canister; vent control valve.]
3. Pressurize the EVAP line using pressure pump with 1.3 to 2.7 kPa (10 to 20 mmHg, 0.39 to 0.79 inHg), then remove pump and EVAP service port adapter.
    **CAUTION:**
    • Never use compressed air or a high pressure pump.
    • Do not exceed 4.12 kPa (0.042 kg/cm² , 0.6 psi) of pressure in the system.
4. Using EVAP leak detector, locate the EVAP leak. For the leak detector, refer to the instruction manual for more details. Refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" .
[Figure SEF200U. Text in the figure: Leak detector.]
OK or NG
  OK    >> GO TO 8.
  NG    >> Repair or replace.

# [EC-486] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 8. CHECK EVAP CANISTER VENT CONTROL VALVE — 2007 350Z service manual, Engine Control System

Check the following.
• EVAP canister vent control valve is installed properly. Refer to EC-37, "Removal and Installation" .
• EVAP canister vent control valve. Refer to EC-442, "Component Inspection" .
OK or NG
  OK    >> GO TO 9.
  NG    >> Repair or replace EVAP canister vent control valve and O-ring.

# [EC-487] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 9. CHECK IF EVAP CANISTER SATURATED WITH WATER — 2007 350Z service manual, Engine Control System

1. Remove EVAP canister with EVAP canister vent control valve and EVAP control system pressure sensor attached.
2. Does water drain from the EVAP canister?
[Figure PBIB1031E. Text in the figure: EVAP canister; ÈVAP canister; Water-; vent control valve.]
Yes or No
  Yes    >> GO TO 10.
  No (With CONSULT-III)>>GO TO 12. No (Without CONSULT-III)>>GO TO 13.

# [EC-487] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 10. CHECK EVAP CANISTER — 2007 350Z service manual, Engine Control System

Weigh the EVAP canister with the EVAP canister vent control valve and EVAP control system pressure sensor attached.
**The weight should be less than 2.2 kg (4.9 lb).**
OK or NG
  OK (With CONSULT-III)>>GO TO 12. OK (Without CONSULT-III)>>GO TO 13.
  NG    >> GO TO 11.

# [EC-487] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 11. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• EVAP canister for damage
• EVAP hose between EVAP canister and vehicle frame for clogging or poor connection
        >> Repair hose or replace EVAP canister.

# [EC-487] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 12. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE OPERATION — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Disconnect vacuum hose to EVAP canister purge volume control solenoid valve at EVAP service port.
2. Start engine.
3. Perform “PURG VOL CONT/V” in “ACTIVE TEST” mode.
4. Touch “Qu” on CONSULT-III screen to increase “PURG VOL CONT/V” opening to 100%.
5. Check vacuum hose for vacuum when revving engine up to 2,000 rpm.
        **Vacuum should exist.**
OK or NG
  OK    >> GO TO 15.
  NG    >> GO TO 14.

# [EC-488] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 13. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE OPERATION — 2007 350Z service manual, Engine Control System

**Without CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Stop engine.
3. Disconnect vacuum hose to EVAP canister purge volume control solenoid valve at EVAP service port.
4. Start engine and let it idle for at least 80 seconds.
5. Check vacuum hose for vacuum when revving engine up to 2,000 rpm.
        **Vacuum should exist.**
OK or NG
  OK    >> GO TO 16.
  NG    >> GO TO 14.

# [EC-488] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 14. CHECK VACUUM HOSE — 2007 350Z service manual, Engine Control System

Check vacuum hoses for clogging or disconnection. Refer to EC-100, "Vacuum Hose Drawing" . OK or NG
  OK    >> GO TO 15.
  NG    >> Repair or reconnect the hose.

# [EC-488] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 15. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-436, "Component Inspection" . OK or NG
  OK    >> GO TO 16.
  NG    >> Replace EVAP canister purge volume control solenoid valve.

# [EC-488] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 16. CHECK FUEL TANK TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-347, "Component Inspection" . OK or NG
  OK    >> GO TO 17.
  NG    >> Replace fuel level sensor unit.

# [EC-488] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 17. CHECK EVAP CONTROL SYSTEM PRESSURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-464, "Component Inspection" . OK or NG
  OK    >> GO TO 18.
  NG    >> Replace EVAP control system pressure sensor.

# [EC-488] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 18. CHECK EVAP PURGE LINE — 2007 350Z service manual, Engine Control System

Check EVAP purge line (pipe, rubber tube, fuel tank and EVAP canister) for cracks or improper connection. Refer to EC-34, "EVAPORATIVE EMISSION LINE DRAWING" . OK or NG
  OK    >> GO TO 19.
  NG    >> Repair or reconnect the hose.

# [EC-488] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 19. CLEAN EVAP PURGE LINE — 2007 350Z service manual, Engine Control System

Clean EVAP purge line (pipe and rubber tube) using air blower.
        >> GO TO 20.

# [EC-489] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 20. CHECK EVAP/ORVR LINE — 2007 350Z service manual, Engine Control System

Check EVAP/ORVR line between EVAP canister and fuel tank for clogging, kink, looseness and improper connection. For location, refer to EC-39, "ON BOARD REFUELING VAPOR RECOVERY (ORVR)" . OK or NG
  OK    >> GO TO 21.
  NG    >> Repair or replace hoses and tubes.

# [EC-489] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 21. CHECK RECIRCULATION LINE — 2007 350Z service manual, Engine Control System

Check recirculation line between filler neck tube and fuel tank for clogging, kink, cracks, looseness and improper connection. OK or NG
  OK    >> GO TO 22.
  NG    >> Repair or replace hose, tube or filler neck tube.

# [EC-489] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 22. CHECK REFUELING EVAP VAPOR CUT VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-42, "Component Inspection" . OK or NG
  OK    >> GO TO 23.
  NG    >> Replace refueling EVAP vapor cut valve with fuel tank.

# [EC-489] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 23. CHECK FUEL LEVEL SENSOR — 2007 350Z service manual, Engine Control System

Refer to DI-23, "FUEL LEVEL SENSOR UNIT" . OK or NG
  OK    >> GO TO 24.
  NG    >> Replace fuel level sensor unit.

# [EC-489] DTC P0456 EVAP CONTROL SYSTEM › Diagnostic Procedure › 24. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
