# [EC-600 to EC-601] DTC P1421 COLD START CONTROL — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-600 to EC-601 (EC.pdf pages 600–601), parts group 23710, Revision: 2006 November.

In this file: Description (EC-600); On Board Diagnosis Logic (EC-600); DTC Confirmation Procedure (EC-600); Diagnostic Procedure (EC-600).

# [EC-600] DTC P1421 COLD START CONTROL › Description — 2007 350Z service manual, Engine Control System

ECM controls ignition timing and engine idle speed when engine is started with prewarming up condition. This control promotes the activation of three way catalyst by heating the catalyst and reduces emissions.

# [EC-600] DTC P1421 COLD START CONTROL › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1421 1421 | Cold start emission reduction strategy monitoring | ECM does not control ignition timing and engine idle speed properly when engine is started with prewarming up condition. | • Lack of intake air volume • Fuel injection system • ECM |

# [EC-600] DTC P1421 COLD START CONTROL › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
• If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
• If DTC P1421 is displayed with other DTC, first perform the trouble diagnosis for other DTC.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 11V at idle.**
**WITH CONSULT-III**
1. Turn ignition switch OFF and wait at least 10 seconds.
2. Turn ignition switch ON.
3. Select “DATA MONITOR” mode with CONSULT-III.
4. Check that the “COOLAN TEMP/S” indication is between 4°C (39°F) and 36°C (97°F). If “COOLAN TEMP/S” indication is within the specified value, go to the following step. If “COOLANT TEMP/S” indication is out of the specified value, cool engine down or warm engine up and go to step 1.
5. Start engine and let it idle for 5 minutes.
6. Check 1st trip DTC.
7. If 1st trip DTC is detected, go to EC-600, "Diagnostic Procedure" .
**WITH GST**
Follow the procedure “WITH CONSULT-III” above.

# [EC-600] DTC P1421 COLD START CONTROL › Diagnostic Procedure › 1. PERFORM IDLE AIR VOLUME LEARNING — 2007 350Z service manual, Engine Control System

Perform EC-77, "Idle Air Volume Learning" .
**Is Idle Air Volume Learning carried out successfully?**
Yes or No
  Yes    >> GO TO 2.
  No    >> Follow the instruction of Idle Air Volume Learning.

# [EC-600] DTC P1421 COLD START CONTROL › Diagnostic Procedure › 2. CHECK INTAKE SYSTEM — 2007 350Z service manual, Engine Control System

Check for the cause of intake air volume lacking. Refer to the following.
• Crushed intake air passage
• Intake air passage clogging
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace malfunctioning part

# [EC-601] DTC P1421 COLD START CONTROL › Diagnostic Procedure › 3. CHECK FUEL INJECTION SYSTEM FUNCTION — 2007 350Z service manual, Engine Control System

Perform EC-324, "DTC Confirmation Procedure"    for DTC P0171.
OK or NG
  OK    >> GO TO 4.
  NG    >> Go to EC-330, "Diagnostic Procedure"    for DTC P0171.

# [EC-601] DTC P1421 COLD START CONTROL › Diagnostic Procedure › 4. PERFORM DTC CONFIRMATION PROCEDURE — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELF DIAG RESULTS” mode with CONSULT-III.
3. Touch “ERASE”.
4. Perform DTC Confirmation Procedure.
    See EC-600, "DTC Confirmation Procedure" .
5. Is the 1st trip DTC P1421 displayed again?
    **With GST**
1. Turn ignition switch ON.
2. Select Service $04 with GST.
3. Perform DTC Confirmation Procedure.
    See EC-600, "DTC Confirmation Procedure" .
4. Is the 1st trip DTC P1421 displayed again?
Yes or No
  Yes    >> GO TO 5.
  **No    >> INSPECTION END**

# [EC-601] DTC P1421 COLD START CONTROL › Diagnostic Procedure › 5. REPLACE ECM — 2007 350Z service manual, Engine Control System

1. Replace ECM.
2. Perform initialization of NVIS (NATS) system and registration of all NVIS (NATS) ignition key IDs. Refer to BL-152, "ECM Re-communicating Function" .
3. Perform EC-76, "VIN Registration" .
4. Perform EC-76, "Exhaust Valve Timing Control Learning" .
5. Perform EC-77, "Accelerator Pedal Released Position Learning" .
6. Perform EC-77, "Throttle Valve Closed Position Learning" .
7. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**
