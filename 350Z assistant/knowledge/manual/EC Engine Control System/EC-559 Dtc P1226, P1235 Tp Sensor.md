# [EC-559 to EC-560] DTC P1226, P1235 TP SENSOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-559 to EC-560 (EC.pdf pages 559–560), parts group 16119, Revision: 2006 November.

In this file: Component Description (EC-559); On Board Diagnosis Logic (EC-559); DTC Confirmation Procedure (EC-559); Diagnostic Procedure (EC-560); Removal and Installation (EC-560).

# [EC-559] DTC P1226, P1235 TP SENSOR › Component Description — 2007 350Z service manual, Engine Control System

Electric throttle control actuator consists of throttle control motor, throttle position sensor, etc. The throttle position sensor responds to the throttle valve movement. The throttle position sensor has two sensors. These sensors are a kind of potentiometers which transform the throttle valve position into output voltage, and emit the voltage signal to the ECM. In addition, these sensors detect the opening and closing speed of the throttle valve and feed the voltage signals to the ECM. The ECM judges the current opening angle of the throttle valve from these signals and the ECM controls the throttle control motor to make the throttle valve opening angle properly in response to driving condition.
[Figure PBIB0145E. Text in the figure: Throttle position sensor; 6.0; Sensor 1; 4.0; output voltage; 2.0; Seńsor 2; 135; Throttle valve opening angle (deg).]

# [EC-559] DTC P1226, P1235 TP SENSOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**The MIL will not light up for this self-diagnosis.**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1226 1226 | Closed throttle position learning performance | Closed throttle position learning is not performed successfully, repeatedly. | • Electric throttle control actuator (TP sensor 1 and 2) |

# [EC-559] DTC P1226, P1235 TP SENSOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm that battery voltage is more than 10V at idle.**
**WITH CONSULT-III**
1. Turn ignition switch ON.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Turn ignition switch ON.
4. Repeat steps 3 and 4 for 32 times.
5. Check 1st trip DTC.
6. If 1st trip DTC is detected, go to EC-560, "Diagnostic Procedure" .

# [EC-559] DTC P1226, P1235 TP SENSOR › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “With CONSULT-III” above.

# [EC-560] DTC P1226, P1235 TP SENSOR › Diagnostic Procedure › 1. CHECK ELECTRIC THROTTLE CONTROL ACTUATOR VISUALLY — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Remove the intake air duct.
3. Check if foreign matter is caught between the throttle valve and the housing.
[Figure PBIB3513E.]
  1. Throttle valve (bank 1)    2. Throttle valve (bank 2)
OK or NG
  OK    >> GO TO 2.
  NG    >> Remove the foreign matter and clean the electric throttle control actuator inside.

# [EC-560] DTC P1226, P1235 TP SENSOR › Diagnostic Procedure › 2. REPLACE ELECTRIC THROTTLE CONTROL ACTUATOR — 2007 350Z service manual, Engine Control System

1. Replace the electric throttle control actuator.
2. Perform EC-77, "Throttle Valve Closed Position Learning" .
3. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**

# [EC-560] DTC P1226, P1235 TP SENSOR › Removal and Installation › ELECTRIC THROTTLE CONTROL ACTUATOR — 2007 350Z service manual, Engine Control System

Refer to EM-17, "INTAKE MANIFOLD COLLECTOR" .
