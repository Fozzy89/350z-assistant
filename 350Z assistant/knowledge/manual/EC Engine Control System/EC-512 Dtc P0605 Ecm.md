# [EC-512 to EC-513] DTC P0605 ECM — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-512 to EC-513 (EC.pdf pages 512–513), parts group 23710, Revision: 2006 November.

In this file: Component Description (EC-512); On Board Diagnosis Logic (EC-512); DTC Confirmation Procedure (EC-512); Diagnostic Procedure (EC-513).

# [EC-512] DTC P0605 ECM › Component Description — 2007 350Z service manual, Engine Control System

The ECM consists of a microcomputer and connectors for signal input and output and for power supply. The ECM controls the engine.
[Figure PBIB3532E.]

# [EC-512] DTC P0605 ECM › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**This self-diagnosis has one or two trip detection logic.**

| DTC No. | Trouble diagnosis name | DTC detecting condition |  | Possible cause |
|---|---|---|---|---|
| P0605 0605 | Engine control module | A) | ECM calculation function is malfunctioning. | • ECM |
| P0605 0605 | Engine control module | B) | ECM EEP-ROM system is malfunctioning. | • ECM |
| P0605 0605 | Engine control module | C) | ECM self shut-off function is malfunctioning. | • ECM |

# [EC-512] DTC P0605 ECM › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

ECM enters fail-safe mode when the malfunction A is detected.

| Detected items | Engine operation condition in fail-safe mode |
|---|---|
| Malfunction A | • ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring. • ECM deactivates ASCD operation. |

# [EC-512] DTC P0605 ECM › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**Perform PROCEDURE FOR MALFUNCTION A first. If the 1st trip DTC cannot be confirmed, perform PROCEDURE FOR MALFUNCTION B. If there is no malfunction on PROCEDURE FOR MALFUNCTION B, perform PROCEDURE FOR MALFUNCTION C.**
**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**PROCEDURE FOR MALFUNCTION A**

# [EC-512] DTC P0605 ECM › DTC Confirmation Procedure › PROCEDURE FOR MALFUNCTION A › With CONSULT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-513, "Diagnostic Procedure" .
**With GST**
Follow the procedure “With CONSULT-III” above.
**PROCEDURE FOR MALFUNCTION B**
**With CONSULT-III**
1. Turn ignition switch ON and wait at least 1 second.
2. Turn ignition switch OFF, wait at least 10 seconds, and then turn ON.
3. Check 1st trip DTC.
4. If 1st trip DTC is detected, go to EC-513, "Diagnostic Procedure" .

# [EC-512] DTC P0605 ECM › DTC Confirmation Procedure › PROCEDURE FOR MALFUNCTION B › With GST — 2007 350Z service manual, Engine Control System

Follow the procedure “With CONSULT-III” above.

# [EC-513] DTC P0605 ECM › DTC Confirmation Procedure › PROCEDURE FOR MALFUNCTION C › With CONSULT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON and wait at least 1 second.
2. Turn ignition switch OFF, wait at least 10 seconds, and then turn ON.
3. Repeat step 3 for 32 times.
4. Check 1st trip DTC.
5. If 1st trip DTC is detected, go to EC-513, "Diagnostic Procedure" .
**With GST**
Follow the procedure “With CONSULT-III” above.

# [EC-513] DTC P0605 ECM › Diagnostic Procedure › 1. INSPECTION START — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Turn ignition switch ON.
2. Select “SELF DIAG RESULTS” mode with CONSULT-III.
3. Touch “ERASE”.
4. Perform DTC Confirmation Procedure.
    See EC-512, "DTC Confirmation Procedure" .
5. Is the 1st trip DTC P0605 displayed again?
    **With GST**
1. Turn ignition switch ON.
2. Select Service $04 with GST.
3. Perform DTC Confirmation Procedure.
    See EC-512, "DTC Confirmation Procedure" .
4. Is the 1st trip DTC P0605 displayed again?
Yes or No
  Yes    >> GO TO 2.
  **No    >> INSPECTION END**

# [EC-513] DTC P0605 ECM › Diagnostic Procedure › 2. REPLACE ECM — 2007 350Z service manual, Engine Control System

1. Replace ECM.
2. Perform initialization of NVIS (NATS) system and registration of all NVIS (NATS) ignition key IDs. Refer to BL-152, "ECM Re-communicating Function" .
3. Perform EC-76, "VIN Registration" .
4. Perform EC-76, "Exhaust Valve Timing Control Learning" .
5. Perform EC-77, "Accelerator Pedal Released Position Learning" .
6. Perform EC-77, "Throttle Valve Closed Position Learning" .
7. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**
