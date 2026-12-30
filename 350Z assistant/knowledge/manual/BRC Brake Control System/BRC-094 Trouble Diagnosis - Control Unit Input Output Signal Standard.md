# [BRC-94 to BRC-99] TROUBLE DIAGNOSIS — Control Unit Input/Output Signal Standard — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-94 to BRC-99 (BRC.pdf pages 94–99), parts group 00004, Revision: 2006 November. Part 2 of 4 of the topic “TROUBLE DIAGNOSIS”.

In this file: Control Unit Input/Output Signal Standard (BRC-94); CONSULT-III Functions (ABS) (BRC-96); Self-Diagnosis (BRC-96).

# [BRC-94] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III — 2007 350Z service manual, Brake Control System

**CAUTION:**
**The display shows the control unit calculation data, so a normal value might be displayed even in the event the output circuit (harness) is open or short - circuited.**

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| Monitor item | Display Content | Condition | Reference values for normal operation |
| WHEEL SENSOR | Vehicle speed calculated using signals from all four wheel sensors | Vehicle stopped | 0 km/h (0 MPH) |
| WHEEL SENSOR | Vehicle speed calculated using signals from all four wheel sensors | While driving (Note 1) | Nearly matches the speedometer display (±10% or less) |
| IN ABS S/V OUT ABS S/V | Operation status of all solenoids | When the actuator solenoid operates or during a fail-safe | ON |
| IN ABS S/V OUT ABS S/V | Operation status of all solenoids | When the actuator relay operates and the actuator solenoid does not operate | OFF |
| STOP LAMP SW | Brake pedal operation | Brake pedal depressed | ON |

# [BRC-94] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| STOP LAMP SW | Brake pedal operation | Brake pedal not depressed | OFF |
| MOTOR RELAY | Motor and motor relay operation status | When the motor relay and motor are operating | ON |
| MOTOR RELAY | Motor and motor relay operation status | When the motor relay and motor are not operating | OFF |
| ACTUATOR RLY | Actuator relay operation status | When the actuator relay is operating | OFF |
| ACTUATOR RLY | Actuator relay operation status | When the actuator relay is not operating | ON |
| ABS WARN LAMP | ABS warning lamp on condition (Note 2) | ABS warning lamp ON | ON |
| ABS WARN LAMP | ABS warning lamp on condition (Note 2) | ABS warning lamp OFF | OFF |
| OFF LAMP | VDC OFF indicator lamp on condition (Note 3) | When the VDC OFF indicator lamp on | ON |

# [BRC-94] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| OFF LAMP | VDC OFF indicator lamp on condition (Note 3) | When the VDC OFF indicator lamp off | OFF |
| OFF SW | VDC OFF switch ON-OFF status | VDC OFF switch ON (When the VDC OFF indicator lamp on) | ON |
| OFF SW | VDC OFF switch ON-OFF status | When VDC OFF switch OFF (When the VDC OFF indicator lamp off) | OFF |
| SLIP LAMP | SLIP indicator lamp on condition (Note 4) | When SLIP indicator lamp is ON | ON |
| SLIP LAMP | SLIP indicator lamp on condition (Note 4) | When SLIP indicator lamp is OFF | OFF |
| BATTERY VOLT | Battery voltage supplied to VDC/ TCS/ABS control unit | Ignition switch ON | 10 - 16V |

# [BRC-94] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| GEAR | Determined gear shift position from the A/T PNP switch signal | Always | 1 (M/T vehicles normally remain at 1) |
| POSITION | Shift position determined by the A/T PNP switch signal | Always | ## (M/T vehicles normally remain at ##) |
| YAW RATE SEN | Yaw rate detected by yaw rate sensor | Vehicle stopped | Approx. 0 d/s |
| YAW RATE SEN | Yaw rate detected by yaw rate sensor | While driving | -70 - 70d/s |
| ACCEL POS SIG | Throttle open/close status (linked to the accelerator pedal) | Do not step on the accelerator pedal (When ignition switch is on) | 0% |

# [BRC-94] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| ACCEL POS SIG | Throttle open/close status (linked to the accelerator pedal) | Step on the Brake pedal (When ignition switch is on) | 0 to 100% |
| SIDE G-SENSOR | Side G detected by side G sensor | Vehicle stopped | Approx. 0 m/s² |
| SIDE G-SENSOR | Side G detected by side G sensor | While driving | -24.3 - 24.1 m/s² |
| ST ANGLE SIG | Steering angle detected by steer- | Straight-ahead condition | Approx. 0° |

          ing angle sensor    Steering wheel turned    -720 - 720°

# [BRC-95] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| Monitor item | Display Content | Condition | Reference values for normal operation |
| PRESS SENSOR | Brake fluid pressure detected by pressure sensor | Do not step on the Brake pedal (When ignition switch is on) | Approx. 0 bar |
| PRESS SENSOR | Brake fluid pressure detected by pressure sensor | Step on the accelerator pedal (When ignition switch is on) | -40 - 300 bar |
| ENGINE RPM | Engine running | With engine stopped | 0rpm |
| ENGINE RPM | Engine running | Engine running | Almost in accordance with tachometer display |
| SNOW MODE SW | Snow mode switch ON/OFF condition | Snow mode switch ON | ON |
| SNOW MODE SW | Snow mode switch ON/OFF condition | Snow mode switch OFF | OFF |
| CONTROL BOOSTER | Boost control status | When control booster is operating | ON |
| CONTROL BOOSTER | Boost control status | When control booster is not operating | OFF |

# [BRC-95] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| M MODE | A/T manual mode status | Always | OFF (M/T vehicles normally remain OFF) |
| OD OFF SW | A/T OD switch status | Always | OFF (M/T vehicles normally remain OFF) |
| PARK BRAKE SW | Parking brake status | Parking brake depressed | ON |
| PARK BRAKE SW | Parking brake status | Parking brake not depressed | OFF |
| USV HSV | VDC switch-over valve status | During actuator change-over valve operation or during a fail-safe | ON |
| USV HSV | VDC switch-over valve status | When the actuator relay operates and the actuator change-over valve does not operate | OFF |
| V/R POWER | Actuator relay activated (ON/OFF) | When actuator relay is active (engine is running). | ON |
| V/R POWER | Actuator relay activated (ON/OFF) | When actuator relay is not active (before engine starts and in fail-safe mode). | OFF |

# [BRC-95] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Monitor item | Display Content | Data monitor |  |
|---|---|---|---|
| M/R OUTPUT | Actuator motor and motor relay status (ON/OFF) | When actuator motor and motor relay are active (“ACTIVE TEST” with CON- SULT-III). | ON |
| M/R OUTPUT | Actuator motor and motor relay status (ON/OFF) | When the actuator motor and motor relay are not operating | OFF |
| FLUID LEV SW | Brake fluid level sensor ON/OFF status | When brake fluid level sensor is on | ON |
| FLUID LEV SW | Brake fluid level sensor ON/OFF status | When the brake fluid level sensor is off | OFF |
| FAIL SIGNAL | Fail signal status | During VDC fail-safe During TCS fail-safe During ABS fail-safe During EBD fail-safe | ON |

# [BRC-95] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Control Unit Input/Output Signal Standard › REFERENCE VALUE FROM CONSULT-III (continued) — 2007 350Z service manual, Brake Control System

Note 1: Confirm tire pressure is normal. Note 2: ON/OFF timing of ABS warning lamp ON: Approximately 1 sec. After turning on the ignition switch or when an error is detected. OFF: Approximately 1 sec. After the ignition switch is turned on (when system is normal). Note 3: ON/OFF timing of VDC OFF indicator lamp ON: Approximately 1 sec. After the ignition switch is turned on, an error is detected, or the VDC OFF switch is on OFF: Approximately 1 sec. After the ignition switch is turned on (when system is normal) and the VDC OFF switch is off Note 4: ON/OFF timing of SLIP indicator lamp ON: Approximately 1 sec. After turning on the ignition switch or when an error is detected. OFF: Approximately 1 sec. After the ignition switch is turned on (when system is normal) and the VDC/TCS function is not operating Flashing: VDC/TCS function is active during driving

# [BRC-96] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › CONSULT-III Functions (ABS) › CONSULT-III MAIN FUNCTION — 2007 350Z service manual, Brake Control System

CONSULT-III can display each diagnostic item using the diagnostic test modes shown following.

| Diagnostic test mode | Function | Reference |
|---|---|---|
| WORK SUPPORT | This mode enables a technician to adjust some devices faster and more accurately by following the indications on CONSULT-III. | BRC-79, "Adjustment of Steering Angle Sensor Neutral Position" |
| SELF-DIAG RESULTS | Self-diagnostic results can be read and erased quickly. | BRC-96, "Self-Diagnosis" |
| DATA MONITOR | Input/Output data in the VDC/TCS/ABS control unit can be read. | BRC-99, "Data Monitor" |
| CAN DIAG SUPPORT MNTR | The results of transmit/receive diagnosis of communication can be read. | LAN-44, "CAN Diagnostic |
| CAN DIAG SUPPORT MNTR | The results of transmit/receive diagnosis of communication can be read. | Support Monitor" |

# [BRC-96] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › CONSULT-III Functions (ABS) › CONSULT-III MAIN FUNCTION (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Diagnostic test mode | Function | Reference |
|---|---|---|
| ACTIVE TEST | Diagnostic Test Mode in which CONSULT-III drives some actuators apart from the VDC/TCS/ABS control unit and also shifts some parameters in a specified range. | BRC-101, "Active Test" |
| FUNCTION TEST | Conducted by CONSULT-III instead of a technician to determine whether each system is “OK” or “NG”. | — |
| ECU PART NUMBER | VDC/TCS/ABS control unit part number can be read. | — |

# [BRC-96] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › OPERATION PROCEDURE — 2007 350Z service manual, Brake Control System

1. Before performing the self-diagnosis, start engine and drive vehicle at 30 km/h (19 MPH) or more for approximately 1 minute.
**HOW TO ERASE SELF-DIAGNOSIS RESULTS**
1. After erasing DTC memory, start engine and drive vehicle at 30 km/h (19 MPH) or more for approximately 1 minute as the final inspection, and make sure that the ABS warning lamp, VDC OFF indicator lamp, SLIP indicator lamp and brake warning lamp turn OFF.
    **CAUTION:**
    **If memory cannot be erased, perform applicably diagnosis.**
    • When the wheel sensor malfunctions, after inspecting the wheel sensor system, the ABS warning lamp, VDC OFF indicator lamp, SLIP indicator lamp and brake warning lamp will not turn OFF even when the system is normal unless the vehicle is driving at approximately 30 km/h (19 MPH) or more for approximately 1 minute.
    • Brake warning lamp will turn ON in case of parking brake operation (when switch is ON) or of brake fluid level switch operation (when brake fluid is insufficient).

# [BRC-97] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST — 2007 350Z service manual, Brake Control System

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| RR RH SENSOR -1 [C1101] | When the circuit in the rear RH wheel sensor is open. | BRC-105, "Wheel Sensor System" (Note 1) |
| RR LH SENSOR - 1 [C1102] | When the circuit in the rear LH wheel sensor is open. | BRC-105, "Wheel Sensor System" (Note 1) |
| FR RH SENSOR - 1 [C1103] | When the circuit in the front RH wheel sensor is open. | BRC-105, "Wheel Sensor System" (Note 1) |
| FR LH SENSOR - 1 [C1104] | When the circuit in the front LH wheel sensor is open. | BRC-105, "Wheel Sensor System" (Note 1) |

# [BRC-97] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| RR RH SENSOR -2 [C1105] | When the circuit in the rear RH wheel sensor is short-circuited. Or when the sensor power voltage is outside the standard. When the distance between the wheel sensor and sensor rotor is too large and the sensor pulse cannot be recognized by the control unit. | BRC-105, "Wheel Sensor System" (Note 1) |
| RR LH SENSOR - 2 [C1106] | When the circuit in the rear LH wheel sensor is short-circuited. Or when the sensor power voltage is outside the standard. When the distance between the wheel sensor and sensor rotor is too large and the sensor pulse cannot be recognized by the control unit. | BRC-105, "Wheel Sensor System" (Note 1) |

# [BRC-97] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| FR RH SENSOR -2 [C1107] | When the circuit in the front RH wheel sensor is short-circuited. Or when the sensor power voltage is outside the standard. When the distance between the wheel sensor and sensor rotor is too large and the sensor pulse cannot be recognized by the control unit. | BRC-105, "Wheel Sensor System" (Note 1) |
| FR LH SENSOR - 2 [C1108] | When the circuit in the front LH wheel sensor is short-circuited. Or when the sensor power voltage is outside the standard. When the distance between the wheel sensor and sensor rotor is too large and the sensor pulse cannot be recognized by the control unit. | BRC-105, "Wheel Sensor System" (Note 1) |
| BATTERY VOLTAGE [ABNORMAL] [C1109] | When the VDC/TCS/ABS power voltage is lower than normal. | BRC-120, "VDC/TCS/ ABS Control Unit Power and Ground Systems" |

# [BRC-97] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| CONTROLLER FAILURE [C1110] | When there is an internal error in the VDC/TCS/ABS control unit. | BRC-107, "VDC/TCS/ ABS Control Unit 1" |
| PUMP MOTOR [C1111] | When the control unit detects an error in the motor or motor relay. | BRC-116, "ABS Motor and Motor Relay System" |
| MAIN RELAY [C1114] | When the control unit detects an error in the actuator relay system. | BRC-118, "Actuator Relay System" |
| ABS SENSOR [ABNORMAL SIGNAL] [C1115] | When wheel sensor input is malfunction. | BRC-105, "Wheel Sensor System" (Note 1) |
| STOP LAMP SW [C1116] | When a stop lamp switch open-circuit is detected. | BRC-119, "Stop Lamp Switch System" |

# [BRC-97] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| FR LH IN ABS SOL [C1120] | When the VDC/TCS/ABS control unit detects an error in the front left inlet solenoid system. | BRC-113, "Solenoid and VDC Change-Over Valve System" |
| FR LH OUT ABS SOL [C1121] | When the VDC/TCS/ABS control unit detects an error in the front left outlet solenoid system. | BRC-113, "Solenoid and VDC Change-Over Valve System" |
| FR RH IN ABS SOL [C1122] | When the VDC/TCS/ABS control unit detects an error in the front right inlet solenoid system. | BRC-113, "Solenoid and VDC Change-Over Valve System" |
| FR RH OUT ABS SOL [C1123] | When the VDC/TCS/ABS control unit detects an error in the front right outlet solenoid system. | BRC-113, "Solenoid and VDC Change-Over Valve System" |

# [BRC-97] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| RR LH IN ABS SOL [C1124] | When the VDC/TCS/ABS control unit detects an error in the rear left inlet solenoid system. | BRC-113, "Solenoid and VDC Change-Over Valve System" |
| RR LH OUT ABS SOL [C1125] | When the VDC/TCS/ABS control unit detects an error in the rear left outlet solenoid system. | BRC-113, "Solenoid and VDC Change-Over Valve System" |
| RR RH IN ABS SOL [C1126] | When the VDC/TCS/ABS control unit detects an error in the rear left inlet solenoid system. | BRC-113, "Solenoid and VDC Change-Over Valve System" |

  RR RH OUT ABS SOL    When the VDC/TCS/ABS control unit detects an error in the rear
  [C1127]    right outlet solenoid system.

# [BRC-98] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| USV LINE [FL-RR] [C1147] | When the primary side VDC change-over valve 1 circuit is open or short-circuit. | BRC-113, "Solenoid and VDC Change-Over Valve System" |
| USV LINE [FR-RL] [C1148] | When the secondary side VDC change-over valve 1 circuit is open or short-circuit. | BRC-113, "Solenoid and VDC Change-Over Valve System" |
| HSV LINE [FL-RR] [C1149] | When the primary side VDC change-over valve 2 circuit is open or short-circuit. | BRC-113, "Solenoid and VDC Change-Over Valve System" |
| HSV LINE [FR-RL] [C1150] | When the secondary side VDC change-over valve 2 circuit is open or short-circuit. | BRC-113, "Solenoid and VDC Change-Over Valve System" |

# [BRC-98] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| PRESS SEN CIRCUIT [C1142] | Pressure sensor open-circuit. When a short-circuit is detected. Or, when a pressure sensor error is detected. | BRC-108, "Pressure Sensor System" |
| ST ANG SEN CIRCUIT [C1143] | When the steering angle sensor neutral point has deviated. Or, when a steering angle sensor error is detected. | BRC-110, "Steering Angle |
| ST ANG SEN CIRCUIT [C1143] | When the steering angle sensor neutral point has deviated. Or, when a steering angle sensor error is detected. | Sensor System" |
| ST ANG SEN SIGNAL [C1144] | Neutral position correction of steering angle sensor is not finished. | BRC-79, "Adjustment of Steering Angle Sensor Neutral Position" |

# [BRC-98] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| YAW RATE SENSOR [C1145] | When a yaw rate sensor error is detected. Or, when the yaw rate sensor circuit is open. When a short-circuit is detected. | BRC-111, "Yaw Rate/Side |
| YAW RATE SENSOR [C1145] | When a yaw rate sensor error is detected. Or, when the yaw rate sensor circuit is open. When a short-circuit is detected. | G Sensor System" |
| SIDE G - SEN CIRCUIT [C1146] | When there is an error in the side G sensor. Or, when the side G sensor circuit is open or short-circuited. | BRC-111, "Yaw Rate/Side |
| SIDE G - SEN CIRCUIT [C1146] | When there is an error in the side G sensor. Or, when the side G sensor circuit is open or short-circuited. | G Sensor System" |
| ENGINE SIGNAL 1 [C1130] | Major engine components malfunctioning. | BRC-107, "Engine System" |

# [BRC-98] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| ENGINE SIGNAL 2 [C1131] | Major engine components malfunctioning. | BRC-107, "Engine System" |
| ENGINE SIGNAL 3 [C1132] | Major engine components malfunctioning. | BRC-107, "Engine System" |
| ENGINE SIGNAL 4 [C1133] | Major engine components malfunctioning. | BRC-107, "Engine System" |
| ENGINE SIGNAL 5 [C1134] | Major engine components malfunctioning. | BRC-107, "Engine System" |
| ENGINE SIGNAL 6 [C1135] | Major engine components malfunctioning. | BRC-107, "Engine System" |
| EMERGENCY BRAKE [C1153] | When the VDC/TCS/ABS control unit is malfunctioning (excessive pressure increase or insufficient pressure increase). | BRC-121, "VDC/TCS/ ABS Control Unit 2" |

# [BRC-98] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| BR FLUID LEVEL LOW [C1155] | The brake fluid level has dropped. Or, when there is a short to ground in the circuit between the VDC/TCS/ABS control unit and the fluid level sensor. | BRC-121, "Brake Fluid Level Switch System" |
| ST ANG SEN COM CIR [C1156] | CAN communication line or steering angle sensor has generated an error. | BRC-122, "CAN Communication System" |
| CAN COMM CIRCUIT [U1000] | When VDC/TCS/ABS control unit is not transmitting or receiving CAN communication signal for 2 seconds or more. | BRC-122, "CAN Communication System" (Note 2) |

# [BRC-98] TROUBLE DIAGNOSIS [VDC/TCS/ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

Note 1: After completing repairs of the shorted sensor circuit, when ignition switch is turned ON, ABS warning lamp turns on. Check that ABS warning lamp turns off while driving the vehicle at approximately 30 km/h (19 MPH) for approximately 1 minute according to self-diagnosis procedure. In addition, if wheel sensor 2 is displayed for the wheels, check the wheel sensor circuit and also check the control unit power voltage. Note 2: When errors are detected in several systems, including the CAN communication system [U1000], troubleshoot the CAN communication system.
