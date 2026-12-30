# [EC-492 to EC-493] DTC P0461 FUEL LEVEL SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-492 to EC-493 (EC.pdf pages 492–493), parts group 25060, Revision: 2006 November.

In this file: Component Description (EC-492); On Board Diagnosis Logic (EC-492); Overall Function Check (EC-492); Diagnostic Procedure (EC-493); Removal and Installation (EC-493).

# [EC-492] DTC P0461 FUEL LEVEL SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The fuel level sensor is mounted in the fuel level sensor unit. The sensor detects a fuel level in the fuel tank and transmits a signal to the “unified meter and A/C amp.”. The “unified meter and A/C amp.” sends the fuel level sensor signal to the ECM through CAN communication line.
[Figure PBIB2707E.]
        1 : Fuel level sensor unit and fuel pump
        2 : Fuel pressure regulator
        3 : Fuel tank temperature sensor
It consists of two parts, one is mechanical float and the other is variable resistor. Fuel level sensor output voltage changes depending on the movement of the fuel mechanical float.

# [EC-492] DTC P0461 FUEL LEVEL SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**NOTE:**
• If DTC P0461 is displayed with DTC U1000 or U1001, first perform the trouble diagnosis for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN COMMUNICATION LINE".
• If DTC P0461 is displayed with DTC U1010, first perform the trouble diagnosis for DTC U1010. Refer to EC-154, "DTC U1010 CAN COMMUNICATION" .
Driving long distances naturally affect fuel gauge level. This diagnosis detects the fuel gauge malfunction of the gauge not moving even after a long distance has been driven.

# [EC-492] DTC P0461 FUEL LEVEL SENSOR › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0461 0461 | Fuel level sensor circuit range/performance | The output signal of the fuel level sensor does not change within the specified range even though the vehicle has been driven a long distance. | • Harness or connectors (The CAN communication line is open or shorted) • Harness or connectors (The sensor circuit is open or shorted) • Unified meter and A/C amp. • Fuel level sensor |

# [EC-492] DTC P0461 FUEL LEVEL SENSOR › Overall Function Check — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall function of the fuel level sensor function. During this check, a 1st trip DTC might not be confirmed.
**WARNING:**
**When performing following procedure, be sure to observe the handling of the fuel. Refer to FL-10, "FUEL TANK" . TESTING CONDITION: Before starting overall function check, preparation of draining fuel and refilling fuel is required.**
**WITH CONSULT-III**
**NOTE:**
**Start from step 10, if it is possible to confirm that the fuel cannot be drained by 30 L (7-7/8 US gal, 6-5/ 8 Imp gal) in advance.**
1. Prepare a fuel container and a spare hose.
2. Release fuel pressure from fuel line, refer to EC-79, "FUEL PRESSURE RELEASE" .
3. Remove the fuel feed hose on the fuel level sensor unit.
4. Connect a spare fuel hose where the fuel feed hose was removed.
5. Turn ignition switch OFF and wait at least 10 seconds then turn ON.
6. Select “FUEL LEVEL SE” in “DATA MONITOR” mode with CONSULT-III.
7. Check “FUEL LEVEL SE” output voltage and note it.
8. Select “FUEL PUMP” in “ACTIVE TEST” mode with CONSULT-III.

(NOT THE END: step 9 and the rest are on [EC-493]. Search for them before giving this procedure.)

# [EC-493] DTC P0461 FUEL LEVEL SENSOR › Overall Function Check › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 8 come before this, on [EC-492].)

9. Touch “ON” and drain fuel approximately 30 L (7-7/8 US gal, 6-5/8 Imp gal) and stop it.
10. Check “FUEL LEVEL SE” output voltage and note it.
11. Fill fuel into the fuel tank for 30 L (7-7/8 US gal, 6-5/8 Imp gal).
12. Check “FUEL LEVEL SE” output voltage and note it.
13. Confirm whether the voltage changes more than 0.03V during step 7 to 10 and 10 to 12. If NG, go to EC-493, "Diagnostic Procedure" .

# [EC-493] DTC P0461 FUEL LEVEL SENSOR › Overall Function Check › WITH GST — 2007 350Z service manual, Engine Control System

**NOTE:**
**Start from step 8, if it is possible to confirm that the fuel cannot be drained by 30 L (7-7/8 US gal, 6-5/8 Imp gal) in advance.**
1. Prepare a fuel container and a spare hose.
2. Release fuel pressure from fuel line. Refer to EC-79, "FUEL PRESSURE RELEASE" .
3. Remove the fuel feed hose on the fuel level sensor unit.
4. Connect a spare fuel hose where the fuel feed hose was removed.
5. Turn ignition switch ON.
6. Drain fuel by 30 L (7-7/8 US gal, 6-5/8 Imp gal) from the fuel tank using proper equipment.
7. Confirm that the fuel gauge indication varies.
8. Fill fuel into the fuel tank for 30 L (7-7/8 US gal, 6-5/8 Imp gal).
9. Confirm that the fuel gauge indication varies.
10. If NG, go to EC-493, "Diagnostic Procedure" .

# [EC-493] DTC P0461 FUEL LEVEL SENSOR › Diagnostic Procedure › 1. CHECK FUEL GAUGE OPERATION — 2007 350Z service manual, Engine Control System

Refer to DI-15, "Self-Diagnosis Mode of Combination Meter" . OK or NG
  OK    >> GO TO 2.
  NG    >> Follow the instruction of DI-15, "Self-Diagnosis Mode of Combination Meter" .

# [EC-493] DTC P0461 FUEL LEVEL SENSOR › Diagnostic Procedure › 2. CHECK FUEL LEVEL SENSOR AND CIRCUIT — 2007 350Z service manual, Engine Control System

Refer to DI-19, "Fuel Level Sensor Signal Inspection" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace malfunctioning parts.

# [EC-493] DTC P0461 FUEL LEVEL SENSOR › Diagnostic Procedure › 3. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-493] DTC P0461 FUEL LEVEL SENSOR › Removal and Installation › FUEL LEVEL SENSOR — 2007 350Z service manual, Engine Control System

Refer to FL-4, "FUEL LEVEL SENSOR UNIT, FUEL FILTER AND FUEL PUMP ASSEMBLY"
