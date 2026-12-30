# [EC-30 to EC-31] AUTOMATIC SPEED CONTROL DEVICE (ASCD) — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-30 to EC-31 (EC.pdf pages 30–31), parts group 18930, Revision: 2006 November.

In this file: System Description (EC-30); Component Description (EC-31).

# [EC-30] AUTOMATIC SPEED CONTROL DEVICE (ASCD) › System Description › INPUT/OUTPUT SIGNAL CHART — 2007 350Z service manual, Engine Control System

| Sensor | Input signal to ECM | ECM function | Actuator |
|---|---|---|---|
| ASCD brake switch | Brake pedal operation | ASCD vehicle speed control | Electric throttle control actuator |
| Stop lamp switch | Brake pedal operation | ASCD vehicle speed control | Electric throttle control actuator |
| ASCD clutch switch (M/T models) | Clutch pedal operation | ASCD vehicle speed control | Electric throttle control actuator |
| ASCD steering switch | ASCD steering switch operation | ASCD vehicle speed control | Electric throttle control actuator |
| Park/neutral position (PNP) switch | Gear position | ASCD vehicle speed control | Electric throttle control actuator |
| Wheel sensor. | Vehicle speed* | ASCD vehicle speed control | Electric throttle control actuator |
| TCM (A/T models) | Powertrain revolution* | ASCD vehicle speed control | Electric throttle control actuator |

*: This signal is sent to the ECM through CAN communication line.

# [EC-30] AUTOMATIC SPEED CONTROL DEVICE (ASCD) › System Description › BASIC ASCD SYSTEM — 2007 350Z service manual, Engine Control System

Refer to Owner's Manual for ASCD operating instructions. Automatic Speed Control Device (ASCD) allows a driver to keep vehicle at predetermined constant speed without depressing accelerator pedal. Driver can set vehicle speed in advance between approximately 40 km/ h (25 MPH) and 144 km/h (89 MPH). ECM controls throttle angle of electric throttle control actuator to regulate engine speed. Operation status of ASCD is indicated by CRUISE indicator and SET indicator in combination meter. If any malfunction occurs in ASCD system, it automatically deactivates control.
**NOTE:**
**Always drive vehicle in safe manner according to traffic conditions and obey all traffic laws.**

# [EC-30] AUTOMATIC SPEED CONTROL DEVICE (ASCD) › System Description › SET OPERATION — 2007 350Z service manual, Engine Control System

Press MAIN switch. (The CRUISE indicator in combination meter illuminates.) When vehicle speed reaches a desired speed between approximately 40 km/h (25 MPH) and 144 km/h (89 MPH), press SET/COAST switch. (Then SET indicator in combination meter illuminates.)
**ACCELERATE OPERATION**
If the RESUME/ACCELERATE switch is pressed during cruise control driving, increase the vehicle speed until the switch is released or vehicle speed reaches maximum speed controlled by the system. And then ASCD will keep the new set speed.

# [EC-30] AUTOMATIC SPEED CONTROL DEVICE (ASCD) › System Description › CANCEL OPERATION — 2007 350Z service manual, Engine Control System

When any of following conditions exist, cruise operation will be canceled.
• CANCEL switch is pressed
• More than 2 switches at ASCD steering switch are pressed at the same time (Set speed will be cleared)
• Brake pedal is depressed
• Clutch pedal is depressed or gear position is changed to the neutral position (M/T models)
• Selector lever is changed to N, P, R position (A/T models)
• Vehicle speed decreased to 13 km/h (8 MPH) lower than the set speed
• VDC/TCS system is operated
When the ECM detects any of the following conditions, the ECM will cancel the cruise operation and inform the driver by blinking indicator lamp.
• Engine coolant temperature is slightly higher than the normal operating temperature, CRUISE lamp may blink slowly. When the engine coolant temperature decreases to the normal operating temperature, CRUISE lamp will stop blinking and the cruise operation will be able to work by pressing SET/COAST switch or RESUME/ ACCELERATE switch.
• Malfunction for some self-diagnoses regarding ASCD control: SET lamp will blink quickly.

# [EC-30] AUTOMATIC SPEED CONTROL DEVICE (ASCD) › System Description › CANCEL OPERATION (continued) — 2007 350Z service manual, Engine Control System

If MAIN switch is turned to OFF during ASCD is activated, all of ASCD operations will be canceled and vehicle speed memory will be erased.

# [EC-31] AUTOMATIC SPEED CONTROL DEVICE (ASCD) › System Description › COAST OPERATION — 2007 350Z service manual, Engine Control System

When the SET/COAST switch is pressed during cruise control driving, decrease vehicle set speed until the switch is released. And then ASCD will keep the new set speed.
**RESUME OPERATION**
When the RESUME/ACCELERATE switch is pressed after cancel operation other than pressing MAIN switch is performed, vehicle speed will return to last set speed. To resume vehicle set speed, vehicle condition must meet following conditions.
• Brake pedal is released
• Clutch pedal is released (M/T models)
• A/T selector lever is in other than P and N positions (A/T models)
• Vehicle speed is greater than 40 km/h (25 MPH) and less than 144 km/h (89 MPH)

# [EC-31] AUTOMATIC SPEED CONTROL DEVICE (ASCD) › Component Description › ASCD STEERING SWITCH — 2007 350Z service manual, Engine Control System

Refer to EC-602
**ASCD BRAKE SWITCH**
Refer to EC-610 and EC-671 .
**ASCD CLUTCH SWITCH**
Refer to EC-610 and EC-671 .
**STOP LAMP SWITCH**
Refer to EC-610 , EC-628  and EC-671 .
**ELECTRIC THROTTLE CONTROL ACTUATOR**
Refer to EC-561 , EC-571 , EC-580  and EC-592 .
**ASCD INDICATOR**
Refer to EC-681 .
