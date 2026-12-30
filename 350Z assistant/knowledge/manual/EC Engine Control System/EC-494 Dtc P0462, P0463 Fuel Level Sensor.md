# [EC-494 to EC-495] DTC P0462, P0463 FUEL LEVEL SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-494 to EC-495 (EC.pdf pages 494–495), parts group 25060, Revision: 2006 November.

In this file: Component Description (EC-494); On Board Diagnosis Logic (EC-494); DTC Confirmation Procedure (EC-494); Diagnostic Procedure (EC-494); Removal and Installation (EC-495).

# [EC-494] DTC P0462, P0463 FUEL LEVEL SENSOR › Component Description — 2007 350Z service manual, Engine Control System

The fuel level sensor is mounted in the fuel level sensor unit. The sensor detects a fuel level in the fuel tank and transmits a signal to the “unified meter and A/C amp.”. The “unified meter and A/C amp.” sends the fuel level sensor signal to the ECM through CAN communication line.
[Figure PBIB2707E.]
        1 : Fuel level sensor unit and fuel pump
        2 : Fuel pressure regulator
        3 : Fuel tank temperature sensor
It consists of two parts, one is mechanical float and the other is variable resistor. Fuel level sensor output voltage changes depending on the movement of the fuel mechanical float.

# [EC-494] DTC P0462, P0463 FUEL LEVEL SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**NOTE:**
• If DTC P0462 or P0463 is displayed with DTC U1000 or U1001, first perform the trouble diagnosis for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN COMMUNICATION LINE".
• If DTC P0462 is displayed with DTC U1010, first perform the trouble diagnosis for DTC U1010. Refer to EC-154, "DTC U1010 CAN COMMUNICATION" .
This diagnosis indicates the former, to detect open or short circuit malfunction.

# [EC-494] DTC P0462, P0463 FUEL LEVEL SENSOR › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0462 0462 | Fuel level sensor circuit low input | An excessively low voltage is sent from the sensor is sent to ECM. | • Harness or connectors (The CAN communication line is open or shorted) • Harness or connectors (The sensor circuit is open or shorted) • Unified meter and A/C amp. • Fuel level sensor |
| P0463 0463 | Fuel level sensor circuit high input | An excessively high voltage is sent from the sensor is sent to ECM. | • Harness or connectors (The CAN communication line is open or shorted) • Harness or connectors (The sensor circuit is open or shorted) • Unified meter and A/C amp. • Fuel level sensor |

# [EC-494] DTC P0462, P0463 FUEL LEVEL SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 11V at ignition switch ON.**
**WITH CONSULT-III**
1. Turn ignition switch ON and wait at least 5 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-494, "Diagnostic Procedure" .

# [EC-494] DTC P0462, P0463 FUEL LEVEL SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-494] DTC P0462, P0463 FUEL LEVEL SENSOR › Diagnostic Procedure › 1. CHECK FUEL GAUGE OPERATION — 2007 350Z service manual, Engine Control System

Refer to DI-15, "Self-Diagnosis Mode of Combination Meter" . OK or NG
  OK    >> GO TO 2.
  NG    >> Follow the instruction of DI-15, "Self-Diagnosis Mode of Combination Meter" .

# [EC-495] DTC P0462, P0463 FUEL LEVEL SENSOR › Diagnostic Procedure › 2. CHECK FUEL LEVEL SENSOR AND CIRCUIT — 2007 350Z service manual, Engine Control System

Refer to DI-19, "Fuel Level Sensor Signal Inspection" . OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace malfunctioning parts.

# [EC-495] DTC P0462, P0463 FUEL LEVEL SENSOR › Diagnostic Procedure › 3. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-495] DTC P0462, P0463 FUEL LEVEL SENSOR › Removal and Installation › FUEL LEVEL SENSOR — 2007 350Z service manual, Engine Control System

Refer to FL-4, "FUEL LEVEL SENSOR UNIT, FUEL FILTER AND FUEL PUMP ASSEMBLY" .
