# [EC-580 to EC-581] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-580 to EC-581 (EC.pdf pages 580–581), parts group 16119, Revision: 2006 November.

In this file: Component Description (EC-580); On Board Diagnosis Logic (EC-580); DTC Confirmation Procedure (EC-580); Diagnostic Procedure (EC-581).

# [EC-580] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR › Component Description — 2007 350Z service manual, Engine Control System

Electric throttle control actuator consists of throttle control motor, throttle position sensor, etc. The throttle control motor is operated by the ECM and it opens and closes the throttle valve. The throttle position sensor detects the throttle valve position, and the opening and closing speed of the throttle valve and feeds the voltage signals to the ECM. The ECM judges the current opening angle of the throttle valve from these signals and the ECM controls the throttle control motor to make the throttle valve opening angle properly in response to driving condition.

# [EC-580] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

**This self-diagnosis has the one trip detection logic.**

| DTC No. | Trouble diagnosis name | DTC detecting condition |  | Possible cause |
|---|---|---|---|---|
| P1238 1238 (Bank 2) | Electric throttle control actuator | A) | Electric throttle control actuator does not function properly due to the return spring malfunction. | • Electric throttle control actuator |
| P2119 2119 (Bank 1) | Electric throttle control actuator | B) | Throttle valve opening angle in fail-safe mode is not in specified range. | • Electric throttle control actuator |
| P2119 2119 (Bank 1) | Electric throttle control actuator | C) | ECM detects the throttle valve is stuck open. | • Electric throttle control actuator |

# [EC-580] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR › On Board Diagnosis Logic › FAIL-SAFE MODE — 2007 350Z service manual, Engine Control System

When the malfunction is detected, ECM enters fail-safe mode and the MIL lights up.

| Detected items | Engine operating condition in fail-safe mode |
|---|---|
| Malfunction A | ECM controls the electric throttle actuator by regulating the throttle opening around the idle position. The engine speed will not rise more than 2,000 rpm. |
| Malfunction B | ECM controls the electric throttle control actuator by regulating the throttle opening to 20 degrees or less. |
| Malfunction C | While the vehicle is driving, it slows down gradually by fuel cut. After the vehicle stops, the engine stalls. The engine can restart in N or P (A/T), Neutral (M/T) position, and engine speed will not exceed 1,000 rpm or more. |

# [EC-580] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
• Perform PROCEDURE FOR MALFUNCTION A AND B first. If the DTC cannot be confirmed, perform PROCEDURE FOR MALFUNCTION C.
• If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**PROCEDURE FOR MALFUNCTION A AND B**
**With CONSULT-III**
1. Turn ignition switch ON and wait at least 1 second.
2. Set shift lever to D position (A/T) or 1st position (M/T), and wait at least 3 seconds.
3. Set shift lever to P position (A/T) or Neutral position (M/T).
4. Turn ignition switch OFF and wait at least 10 seconds.
5. Turn ignition switch ON and wait at least 1 second.
6. Set shift lever to D position (A/T) or 1st position (M/T), and wait at least 3 seconds.
7. Set shift lever to P position (A/T) or Neutral position (M/T).
8. Turn ignition switch OFF, wait at least 10 seconds, and then turn ON.
9. Check DTC.
10. If DTC is detected, go to EC-581, "Diagnostic Procedure" .
**With GST**
Follow the procedure “With CONSULT-III” above.

# [EC-581] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR › DTC Confirmation Procedure › PROCEDURE FOR MALFUNCTION C › With CONSULT-III — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON and wait at least 1 second.
2. Set shift lever to D position (A/T) or 1st position (M/T) and wait at least 3 seconds.
3. Set shift lever to N, P position (A/T) or Neutral (M/T) position.
4. Start engine and let it idle for 3 seconds.
5. Check DTC.
6. If DTC is detected, go to EC-581, "Diagnostic Procedure" .

# [EC-581] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR › DTC Confirmation Procedure › PROCEDURE FOR MALFUNCTION C › With GST — 2007 350Z service manual, Engine Control System

Follow the procedure “With CONSULT-III” above.

# [EC-581] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR › Diagnostic Procedure › 1. CHECK ELECTRIC THROTTLE CONTROL ACTUATOR VISUALLY — 2007 350Z service manual, Engine Control System

1. Remove the intake air duct.
2. Check if foreign matter is caught between the throttle valve and the housing.
[Figure PBIB3513E.]
    1. Throttle valve (bank 1)    2. Throttle valve (bank 2)
OK or NG
  OK    >> GO TO 2.
  NG    >> Remove the foreign matter and clean the electric throttle control actuator inside.

# [EC-581] DTC P1238, P2119 ELECTRIC THROTTLE CONTROL ACTUATOR › Diagnostic Procedure › 2. REPLACE ELECTRIC THROTTLE CONTROL ACTUATOR — 2007 350Z service manual, Engine Control System

1. Replace the electric throttle control actuator.
2. Perform EC-77, "Throttle Valve Closed Position Learning" .
3. Perform EC-77, "Idle Air Volume Learning" .
        **>> INSPECTION END**
