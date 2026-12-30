# [BRC-19 to BRC-22] TROUBLE DIAGNOSIS — CONSULT- II Functions (ABS) — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-19 to BRC-22 (BRC.pdf pages 19–22), parts group 00004, Revision: 2006 November. Part 2 of 3 of the topic “TROUBLE DIAGNOSIS”.

In this file: CONSULT- II Functions (ABS) (BRC-19); Self-Diagnosis (BRC-19); Data Monitor (BRC-21).

# [BRC-19] TROUBLE DIAGNOSIS [ABS] › CONSULT- II Functions (ABS) › CONSULT-III MAIN FUNCTION — 2007 350Z service manual, Brake Control System

CONSULT-III can display each diagnostic item using the diagnostic test modes shown following.

| Diagnostic test mode | Function | Reference |
|---|---|---|
| SELF-DIAG RESULTS | Self-diagnostic results can be read and erased quickly. | BRC-19, "Self-Diagnosis" |
| DATA MONITOR | Input/Output data in the ABS actuator and electric unit (control unit) can be read. | BRC-21, "Data Monitor" |
| CAN DIAG SUPPORT MNTR | The results of transmit/receive diagnosis of communication can be read. | LAN-44, "CAN Diagnostic Support Monitor" |
| ACTIVE TEST | Diagnostic Test Mode in which CONSULT-III drives some actuators apart from the ABS actuator and electric unit (control unit) and also shifts some parameters in a specified range. | BRC-22, "Active Test" |
| FUNCTION TEST | Conducted by CONSULT-III instead of a technician to determine whether each system is “OK” or “NG”. | — |

# [BRC-19] TROUBLE DIAGNOSIS [ABS] › CONSULT- II Functions (ABS) › CONSULT-III MAIN FUNCTION (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Diagnostic test mode | Function | Reference |
|---|---|---|
| ECU PART NUMBER | ABS actuator and electric unit (control unit) part number can be read. | — |

# [BRC-19] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › OPERATION PROCEDURE — 2007 350Z service manual, Brake Control System

1. Before performing the self-diagnosis, start engine and drive vehicle at 30 km/h (19 MPH) or more for approximately 1 minute.
**HOW TO ERASE SELF-DIAGNOSIS RESULTS**
1. After erasing DTC memory, start engine and drive vehicle at 30 km/h (19 MPH) or more for approximately 1 minute as the final inspection, and make sure that the ABS warning lamp and brake warning lamp turn OFF.
    **CAUTION:**
    **If memory cannot be erased, perform applicably diagnosis.**
    • When the wheel sensor malfunctions, after inspecting the wheel sensor system, the ABS warning lamp and brake warning lamp will not turn OFF even when the system is normal unless the vehicle is driving at approximately 30 km/h (19 MPH) or more for approximately 1 minute.
    • Brake warning lamp will turn ON in case of parking brake operation (when switch is ON) or of brake fluid level switch operation (when brake fluid is insufficient).

# [BRC-20] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › DISPLAY ITEM LIST — 2007 350Z service manual, Brake Control System

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| RR RH SENSOR-1 [C1101] | When the circuit in the rear RH wheel sensor is open. | BRC-25, "Wheel Sensor System" (Note 1) |
| RR LH SENSOR-1 [C1102] | When the circuit in the rear LH wheel sensor is open. | BRC-25, "Wheel Sensor System" (Note 1) |
| FR RH SENSOR-1 [C1103] | When the circuit in the front RH wheel sensor is open. | BRC-25, "Wheel Sensor System" (Note 1) |
| FR LH SENSOR-1 [C1104] | When the circuit in the front LH wheel sensor is open. | BRC-25, "Wheel Sensor System" (Note 1) |

# [BRC-20] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| RR RH SENSOR-2 [C1105] | When the circuit in the rear RH wheel sensor is short-circuited. Or when the sensor power voltage is outside the standard. When the distance between the wheel sensor and sensor rotor is too large and the sensor pulse cannot be recognized by the control unit. | BRC-25, "Wheel Sensor System" (Note 1) |
| RR LH SENSOR-2 [C1106] | When the circuit in the rear LH wheel sensor is short-circuited. Or when the sensor power voltage is outside the standard. When the distance between the wheel sensor and sensor rotor is too large and the sensor pulse cannot be recognized by the control unit. | BRC-25, "Wheel Sensor System" (Note 1) |

# [BRC-20] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| FR RH SENSOR-2 [C1107] | When the circuit in the front RH wheel sensor is short-circuited. Or when the sensor power voltage is outside the standard. When the distance between the wheel sensor and sensor rotor is too large and the sensor pulse cannot be recognized by the control unit. | BRC-25, "Wheel Sensor System" (Note 1) |
| FR LH SENSOR-2 [C1108] | When the circuit in the front LH wheel sensor is short-circuited. Or when the sensor power voltage is outside the standard. When the distance between the wheel sensor and sensor rotor is too large and the sensor pulse cannot be recognized by the control unit. | BRC-25, "Wheel Sensor System" (Note 1) |
| BATTERY VOLTAGE [ABNORMAL] [C1109] | When the ABS actuator and electric unit (control unit) power supply voltage is lower than normal. | BRC-27, "ABS Actua- |

# [BRC-20] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| BATTERY VOLTAGE [ABNORMAL] [C1109] | When the ABS actuator and electric unit (control unit) power supply voltage is lower than normal. | tor and Electric Unit (Control Unit) Power and Ground Systems" |
| CONTROLLER FAILURE [C1110] | When there is an internal malfunction in the ABS actuator and electric unit (control unit). | BRC-27, "ABS Actua- |
| CONTROLLER FAILURE [C1110] | When there is an internal malfunction in the ABS actuator and electric unit (control unit). | tor and Electric Unit (Control Unit)" |
| MAIN RELAY [C1114] | When the control unit detects an error in the actuator relay system. | BRC-29, "ABS Actua- |
| MAIN RELAY [C1114] | When the control unit detects an error in the actuator relay system. | tor Relay or ABS Motor Relay Power System" |

# [BRC-20] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| STOP LAMP SW [C1116] | When a stop lamp switch open-circuit is detected. | BRC-30, "Stop Lamp Switch System" |
| FR LH IN ABS SOL [C1120] | When the control unit detects an error in the front left inlet solenoid system. | BRC-29, "ABS Actua- |
| FR LH OUT ABS SOL [C1121] | When the control unit detects an error in the front left outlet solenoid system. | BRC-29, "ABS Actua- |
| FR RH IN ABS SOL [C1122] | When the control unit detects an error in the front right inlet solenoid system. | BRC-29, "ABS Actua- |
| FR RH OUT ABS SOL [C1123] | When the control unit detects an error in the front right outlet solenoid system. | BRC-29, "ABS Actua- |
|  |  | tor Relay or ABS Motor Relay Power System" |
| RR LH IN ABS SOL [C1124] | When the control unit detects an error in the rear left inlet solenoid system. | tor Relay or ABS Motor Relay Power System" |

# [BRC-20] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| RR LH OUT ABS SOL [C1125] | When the control unit detects an error in the rear left outlet solenoid system. | tor Relay or ABS Motor Relay Power System" |
| RR RH IN ABS SOL [C1126] | When the control unit detects an error in the rear right inlet solenoid system. | tor Relay or ABS Motor Relay Power System" |
| RR RH OUT ABS SOL [C1127] | When the control unit detects an error in the rear right outlet solenoid system. | tor Relay or ABS Motor Relay Power System" |

# [BRC-21] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

| Display item | Malfunction detecting condition | Check item |
|---|---|---|
| EMERGENCY BRAKE [C1153] | When the ABS actuator and electric unit (control unit) malfunctions (pressure increase is too much or too little). | BRC-31, "ABS Actua- |
| EMERGENCY BRAKE [C1153] | When the ABS actuator and electric unit (control unit) malfunctions (pressure increase is too much or too little). | tor and Electric Unit (Control Unit) 2" |
| CAN COMM CIRCUIT [U1000] | When ABS actuator and electric unit (control unit) is not transmitting or receiving CAN communication signal for 2 seconds or more. | BRC-31, "CAN Communication System" (Note 2) |

# [BRC-21] TROUBLE DIAGNOSIS [ABS] › Self-Diagnosis › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

Note 1: After completing repairs of the shorted sensor circuit, when ignition switch is turned ON, ABS warning lamp turns on. Check that ABS warning lamp turns off while driving the vehicle at approximately 30 km/h (19 MPH) or more for approximately 1 minute according to self-diagnosis procedure. In addition, if wheel sensor 2 is displayed for the wheels, check the wheel sensor circuit and also check the control unit power voltage. Note 2: When errors are detected in several systems, including the CAN communication system [U1000], troubleshoot the CAN communication system.

# [BRC-21] TROUBLE DIAGNOSIS [ABS] › Data Monitor › DISPLAY ITEM LIST — 2007 350Z service manual, Brake Control System

×: Standard –: Not applicable ▼: Option

| Item (Unit) | SELECT MONITOR ITEM |  |  | Remarks |
|---|---|---|---|---|
| Item (Unit) | ECM INPUT SIGNALS | MAIN SIGNALS | SELECTION MENU | Remarks |
| FR LH SENSOR [km/h (MPH)] | × | × | ▼ | Wheel speed calculated by front LH wheel sensor signal is displayed. |
| FR RH SENSOR [km/h (MPH)] | × | × | ▼ | Wheel speed calculated by front RH wheel sensor signal is displayed. |
| RR LH SENSOR [km/h (MPH)] | × | × | ▼ | Wheel speed calculated by rear LH wheel sensor signal is displayed. |
| RR RH SENSOR [km/h (MPH)] | × | × | ▼ | Wheel speed calculated by rear RH wheel sensor signal is displayed. |
| FR LH IN SOL (ON/OFF) | — | × | ▼ | Front left inlet ABS solenoid valve (ON/OFF) status is displayed. |

# [BRC-21] TROUBLE DIAGNOSIS [ABS] › Data Monitor › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Item (Unit) | SELECT MONITOR ITEM |  |  | Remarks |
|---|---|---|---|---|
| FR LH OUT SOL (ON/OFF) | — | × | ▼ | Front left outlet ABS solenoid valve (ON/OFF) status is displayed. |
| RR RH IN SOL (ON/OFF) | — | × | ▼ | Rear right inlet ABS solenoid valve (ON/OFF) status is displayed. |
| RR RH OUT SOL (ON/OFF) | — | × | ▼ | Rear right outlet ABS solenoid valve (ON/OFF) status is displayed. |
| FR RH IN SOL (ON/OFF) | — | × | ▼ | Front right inlet ABS solenoid valve (ON/OFF) status is displayed. |
| FR RH OUT SOL (ON/OFF) | — | × | ▼ | Front right outlet ABS solenoid valve (ON/OFF) status is displayed. |
| RR LH IN SOL (ON/OFF) | — | × | ▼ | Rear left wheel inside ABS solenoid valve (ON/OFF) status is displayed. |

# [BRC-21] TROUBLE DIAGNOSIS [ABS] › Data Monitor › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

(table continued)

| Item (Unit) | SELECT MONITOR ITEM |  |  | Remarks |
|---|---|---|---|---|
| RR LH OUT SOL (ON/OFF) | — | × | ▼ | Rear left outlet ABS solenoid valve (ON/OFF) status is displayed. |
| EBD WARN LAMP (ON/OFF) | — | × | ▼ | Brake warning lamp (ON/OFF) status is displayed. |
| STOP LAMP SW (ON/OFF) | × | × | ▼ | Stop lamp switch (ON/OFF) status is displayed. |
| MOTOR RELAY (ON/OFF) | — | × | ▼ | ABS motor relay (ON/OFF) condition is displayed. |
| ACTUATOR RLY (ON/OFF) | — | × | ▼ | ABS actuator relay (ON/OFF) status is displayed. |
| ABS WARN LAMP (ON/OFF) | — | × | ▼ | ABS warning lamp (ON/OFF) status is displayed. |

  BATTERY VOLT    The voltage supplied to the ABS control unit is dis-
          ×    ×    ▼
  (V )    played.

# [BRC-22] TROUBLE DIAGNOSIS [ABS] › Data Monitor › DISPLAY ITEM LIST (continued) — 2007 350Z service manual, Brake Control System

| Item (Unit) | SELECT MONITOR ITEM |  |  | Remarks |
|---|---|---|---|---|
| Item (Unit) | ECM INPUT SIGNALS | MAIN SIGNALS | SELECTION MENU | Remarks |
| EBD SIGNAL (ON/OFF) | — | — | ▼ | EBD operation (ON/OFF) status is displayed. |
| ABS SIGNAL (ON/OFF) | — | — | ▼ | ABS operation (ON/OFF) status is displayed. |
| EBD FAIL SIG (ON/OFF) | — | — | ▼ | EBD fail-safe signal (ON/OFF) status is displayed. |
| ABS FAIL SIG (ON/OFF) | — | — | ▼ | ABS fail-safe signal (ON/OFF) status is displayed. |
