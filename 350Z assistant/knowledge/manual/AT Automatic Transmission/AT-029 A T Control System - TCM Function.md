# [AT-29 to AT-35] A/T CONTROL SYSTEM — TCM Function — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-29 to AT-35 (AT.pdf pages 29–35), parts group 31036, Revision: 2006 November. Part 2 of 3 of the topic “A/T CONTROL SYSTEM”.

In this file: TCM Function (AT-29); CAN Communication (AT-30); Input/Output Signal of TCM (AT-30); Line Pressure Control (AT-31); Shift Control (AT-32); Lock-up Control (AT-34).

# [AT-29] A/T CONTROL SYSTEM › TCM Function — 2007 350Z service manual, Automatic Transmission

The function of the TCM is to:
• Receive input signals sent from various switches and sensors.
• Determine required line pressure, shifting point, lock-up operation, and engine brake operation.
• Send required output signals to the respective solenoids.
**CONTROL SYSTEM OUTLINE**
The A/T senses vehicle operating conditions through various sensors or signals. It always controls the optimum shift position and reduces shifting and lock-up shocks.

| SENSORS (or SIGNALS) | → | TCM | → | ACTUATORS |
|---|---|---|---|---|
| PNP switch Accelerator pedal position signal Closed throttle position signal Wide open throttle position signal Engine speed signal A/T fluid temperature | → | Shift control Line pressure control Lock-up control Engine brake control Timing control Fail-safe control Self-diagnosis CONSULT-III communication line | → | Input clutch solenoid valve Direct clutch solenoid valve Front brake solenoid valve High and low reverse clutch solenoid valve Low coast brake solenoid valve Torque converter clutch |

# [AT-29] A/T CONTROL SYSTEM › TCM Function › CONTROL SYSTEM OUTLINE (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| SENSORS (or SIGNALS) | → | TCM | → | ACTUATORS |
|---|---|---|---|---|
| sensor Revolution sensor Vehicle speed signal Manual mode switch signal Stop lamp switch signal Turbine revolution sensor ATF pressure switch | → | Duet-EA control CAN system | → | solenoid valve Line pressure solenoid valve A/T CHECK indicator lamp Starter relay Back-up lamp relay |

# [AT-29] A/T CONTROL SYSTEM › TCM Function › CONTROL SYSTEM DIAGRAM — 2007 350Z service manual, Automatic Transmission

[Figure SCIA8327E. Text in the figure: 【A/T ASSEMBLY】; Turbine revolution sensor1,2; Revolution sensor; A/T fluid temperature sensor 1,2; PNP switch; Line pressure solenoid valve; Torque converter clutch solenoid valve; Back-up lamp relay; High and low reverse clutch solenoid valve; Direct clutch solenoid valve; Input clutch solenoid valve; Front brake solenoid valve; Low coast brake solenoid valve, ATF pressure SW2; Starter relay; TCM; CAN communication; ABS actuator and electric unit (control unit); ECM; Unified meter and A/C amp.; or; VDC/TCS/ABS control unit; Stop lamp switch; Manual mode switch; PRND; Accelerator pedal position sensor; A/T CHECK indicator lamp; Throttle position sensor.]

# [AT-30] A/T CONTROL SYSTEM › CAN Communication › SYSTEM DESCRIPTION — 2007 350Z service manual, Automatic Transmission

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN-H line, CAN-L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only. For details, refer to LAN-48, "CAN System Specification Chart" .

# [AT-30] A/T CONTROL SYSTEM › Input/Output Signal of TCM — 2007 350Z service manual, Automatic Transmission

| Control item |  |  | Line pressure control | Vehicle speed control | Shift control | Lock-up control | Engine brake control | Fail-safe function(*³) | Self-diagnostics function |
|---|---|---|---|---|---|---|---|---|---|
| Input | Accelerator pedal position signal(*⁵) |  | X | X | X | X | X | X | X |
| Input | Vehicle speed sensor A/T (revolution sensor) |  | X | X | X | X | X | X | X |
| Input | Vehicle speed sensor MTR(*¹)(*⁵) |  |  |  |  |  |  | X |  |
| Input | Closed throttle position signal(*⁵) |  |  | X(*²) | X | X |  | X | X(*⁴) |
| Input | Wide open throttle position signal(*⁵) |  |  |  |  |  |  | X | X(*⁴) |
| Input | Turbine revolution sensor 1 | Turbine revolution sensor 1 |  | X |  | X | X | X | X |

# [AT-30] A/T CONTROL SYSTEM › Input/Output Signal of TCM (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Control item |  |  | Line pressure control | Vehicle speed control | Shift control | Lock-up control | Engine brake control | Fail-safe function(*³) | Self-diagnostics function |
|---|---|---|---|---|---|---|---|---|---|
| Input | Turbine revolution sensor 2 (for 4th speed only) | Turbine revolution sensor 2 (for 4th speed only) |  | X |  | X | X | X | X |
| Input | Engine speed signals(*⁵) |  | X | X | X | X | X | X | X |
| Input | Stop lamp switch signal(*⁵) |  |  | X | X | X |  |  | X(*⁴) |
| Input | A/T fluid temperature sensors 1, 2 | A/T fluid temperature sensors 1, 2 | X | X | X | X |  | X | X |
| Input | ASCD | Operation signal(*⁵) |  | X | X | X |  |  |  |
| Input | ASCD | Overdrive cancel signal(*⁵) |  | X |  |  |  |  |  |

# [AT-30] A/T CONTROL SYSTEM › Input/Output Signal of TCM (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Control item |  |  | Line pressure control | Vehicle speed control | Shift control | Lock-up control | Engine brake control | Fail-safe function(*³) | Self-diagnostics function |
|---|---|---|---|---|---|---|---|---|---|
| Output | Direct clutch solenoid |  |  | X | X |  |  | X | X |
| Output | Input clutch solenoid |  |  | X | X |  |  | X | X |
| Output | High and low reverse clutch solenoid |  |  | X | X |  |  | X | X |
| Output | Front brake solenoid |  |  | X | X |  |  | X | X |
| Output | Low coast brake solenoid (ATF pressure switch 2) | Low coast brake solenoid (ATF pressure switch 2) |  | X | X |  | X | X | X |
| Output | Line pressure solenoid |  | X | X | X | X | X | X | X |
| Output | TCC solenoid |  |  |  |  | X |  | X | X |

# [AT-30] A/T CONTROL SYSTEM › Input/Output Signal of TCM (continued) — 2007 350Z service manual, Automatic Transmission

(table continued)

| Control item |  |  | Line pressure control | Vehicle speed control | Shift control | Lock-up control | Engine brake control | Fail-safe function(*³) | Self-diagnostics function |
|---|---|---|---|---|---|---|---|---|---|
| Output | Self-diagnostics table(*⁶) |  |  |  |  |  |  |  | X |
| Output | Starter relay |  |  |  |  |  |  | X | X |

• *1
    : Spare for vehicle speed sensor A/T (revolution sensor)
• *2
    : Spare for accelerator pedal position signal
• *3
    : If these input and output signals are different, the TCM triggers the fail-safe function.
• *4
    : Used as a condition for starting self-diagnostics; if self-diagnostics are not started, it is judged that there is some kind of error.
• *5
    : Input by CAN communications
• *6
    : Output by CAN communications

# [AT-31] A/T CONTROL SYSTEM › Line Pressure Control — 2007 350Z service manual, Automatic Transmission

• When an input torque signal equivalent to the engine drive force is sent from the ECM to the TCM, the TCM controls the line pressure solenoid.
• This line pressure solenoid controls the pressure regulator valve as the signal pressure and adjusts the pressure of the operating oil discharged from the oil pump to the line pressure most appropriate to the driving state.
[Figure PCIA0007E. Text in the figure: Line pressure; Revolution; -Vehicle speed; A/T fluid temperature; Pressure regulator valve; solenoid valve; TCM; -Input torque.]

# [AT-31] A/T CONTROL SYSTEM › Line Pressure Control › LINE PRESSURE CONTROL IS BASED ON THE TCM LINE PRESSURE CHARACTERISTIC PATTERN — 2007 350Z service manual, Automatic Transmission

• The TCM has stored in memory a number of patterns for the optimum line pressure characteristic for the driving state.
• In order to obtain the most appropriate line pressure characteristic to meet the current driving state, the TCM controls the line pressure solenoid current valve and thus controls the line pressure.
**Normal Control**
Each clutch is adjusted to the necessary pressure to match the engine drive force.
[Figure PCIA0008E. Text in the figure: Line pressure characteristic; (Under normal condition); Line pressure; Input torque.]

# [AT-31] A/T CONTROL SYSTEM › Line Pressure Control › LINE PRESSURE CONTROL IS BASED ON THE TCM LINE PRESSURE CHARACTERISTIC PATTERN › Back-up Control (Engine Brake) — 2007 350Z service manual, Automatic Transmission

When the select operation is performed during driving and the A/T is shifted down, the line pressure is set according to the vehicle speed.
[Figure PCIA0009E. Text in the figure: Line pressure characteristic; (Back-up control); Line pressure; Vehicle speed.]

# [AT-32] A/T CONTROL SYSTEM › Line Pressure Control › LINE PRESSURE CONTROL IS BASED ON THE TCM LINE PRESSURE CHARACTERISTIC PATTERN › During Shift Change — 2007 350Z service manual, Automatic Transmission

The necessary and adequate line pressure for shift change is set. For this reason, line pressure pattern setting corresponds to input torque and gearshift selection. Also, line pressure characteristic is set according to engine speed, during engine brake operation.
[Figure PCIA0010E. Text in the figure: Line pressure characteristic; (During shift change); When shifting; Line pressure; No shifting; Input torque; Revolution.]

# [AT-32] A/T CONTROL SYSTEM › Line Pressure Control › LINE PRESSURE CONTROL IS BASED ON THE TCM LINE PRESSURE CHARACTERISTIC PATTERN › At Low Fluid Temperature — 2007 350Z service manual, Automatic Transmission

When the A/T fluid temperature drops below the prescribed temperature, in order to speed up the action of each friction element, the line pressure is set higher than the normal line pressure characteristic.
[Figure PCIA0011E. Text in the figure: Line pressure characteristic; (At low fluid temperature); Low temperature; Line pressure; Normal conditions; Throttle opening.]

# [AT-32] A/T CONTROL SYSTEM › Shift Control — 2007 350Z service manual, Automatic Transmission

The clutch pressure control solenoid is controlled by the signals from the switches and sensors. Thus, the clutch pressure is adjusted to be appropriate to the engine load state and vehicle driving state. It becomes possible to finely control the clutch hydraulic pressure with high precision and a smoother shift change characteristic is attained.
[Figure PCIA0012E. Text in the figure: Clutch; Revolution; Control valve; - Vehicle speed; - A/T fluid tempereture; Clutch pressure; TCM; control; -Input torque; Line pressure.]

# [AT-33] A/T CONTROL SYSTEM › Shift Control › NORMAL SHIFT CONTROL — 2007 350Z service manual, Automatic Transmission

The clutch is controlled with the optimum timing and oil pressure by the engine speed, engine torque information, etc.
**Shift Change System Diagram**
[Figure PCIA0013E. Text in the figure: Shift-up; Shift-down; Gear ratio; Output shaft torque; Line pressure; (For engaging clutch); (For releasing clutch); Full phase real-time; feedback *1; Change of line pressure is controlled; depending on input torque and vehicle speed.; depending on input torque..]
*1: Full phase real-time feedback control monitors movement of gear ratio at gear change, and controls oil pressure at real-time to achieve the best gear ratio.

# [AT-33] A/T CONTROL SYSTEM › Shift Control › BLIPPING CONTROL — 2007 350Z service manual, Automatic Transmission

This system makes transmission clutch engage readily by controlling (synchronizing) engine revolution according to the (calculation of) engine revolution after shifting down.
• “BLIPPING CONTROL” functions.
– When downshifting by accelerator pedal depression at “D” position.
– When downshifting under the manual mode.
• TCM selects “BLIPPING CONTROL” or “NORMAL SHIFT CONTROL” according to the gear position, the select lever position, the engine torque and the speed when accelerating by pedal depression.
• Revolution control demand signal is transmitted from TCM to ECM under “BLIPPING CONTROL”.
• TCM synchronizes engine revolution according to the revolution control demand signal.

# [AT-34] A/T CONTROL SYSTEM › Shift Control › BLIPPING CONTROL › Shift Change System Diagram — 2007 350Z service manual, Automatic Transmission

[Figure SCIA6483E. Text in the figure: Gear position signal; Gear ratio; Target engine; revolution; Input shaft revolution; Engine revolution; Engine torque; Release pressure; Engagement; pressure; Revolution control; demand.]

# [AT-34] A/T CONTROL SYSTEM › Lock-up Control — 2007 350Z service manual, Automatic Transmission

The torque converter clutch piston in the torque converter is engaged to eliminate torque converter slip to increase power transmission efficiency. The torque converter clutch control valve operation is controlled by the torque converter clutch solenoid valve, which is controlled by a signal from TCM, and the torque converter clutch control valve engages or releases the torque converter clutch piston.
**Lock-up operation condition table**

| selector lever | “D” position |  | “M” position |  |  |  |
|---|---|---|---|---|---|---|
| Gear position | 5 | 4 | 5 | 4 | 3 | 2 |
| Lock-up | × | – | × | × | × | × |
| Slip lock-up | × | × | – | – | – | – |

# [AT-34] A/T CONTROL SYSTEM › Lock-up Control › TORQUE CONVERTER CLUTCH CONTROL VALVE CONTROL › Lock-up Control System Diagram — 2007 350Z service manual, Automatic Transmission

[Figure PCIA0014E. Text in the figure: Torque converter; clutch piston; IN; -T/C relief pressure; OUT; -T/C lubrication valve; clutch control valve; Revolution-; Vehicle speed; Line pressure; TCM; Torque converter clutch; (D position); A/T fluid temperature; solenoid valve; Input torque.]
**Lock-up Released**
In the lock-up released state, the torque converter clutch control valve is set into the unlocked state by the torque converter clutch solenoid and the lock-up apply pressure is drained. In this way, the torque converter clutch piston is not coupled.

# [AT-34] A/T CONTROL SYSTEM › Lock-up Control › TORQUE CONVERTER CLUTCH CONTROL VALVE CONTROL › Lock-up Applied — 2007 350Z service manual, Automatic Transmission

In the lock-up applied state, the torque converter clutch control valve is set into the locked state by the torque converter clutch solenoid and lock-up apply pressure is generated. In this way, the torque converter clutch piston is pressed and coupled.

# [AT-35] A/T CONTROL SYSTEM › Lock-up Control › SMOOTH LOCK-UP CONTROL — 2007 350Z service manual, Automatic Transmission

When shifting from the lock-up released state to the lock-up applied state, the current output to the torque converter clutch solenoid is controlled with the TCM. In this way, when shifting to the lock-up applied state, the torque converter clutch is temporarily set to the half-clutched state to reduce the shock.
**Half-clutched State**
The current output from the TCM to the torque converter clutch solenoid is varied to gradually increase the torque converter clutch solenoid pressure. In this way, the lock-up apply pressure gradually rises and while the torque converter clutch piston is put into half-clutched status, the torque converter clutch piston operating pressure is increased and the coupling is completed smoothly.

# [AT-35] A/T CONTROL SYSTEM › Lock-up Control › SMOOTH LOCK-UP CONTROL › Slip Lock-up Control — 2007 350Z service manual, Automatic Transmission

In the slip region, the torque converter clutch solenoid current is controlled with the TCM to put it into the half-clutched state. This absorbs the engine torque fluctuation and lock-up operates from low speed. This raises the fuel efficiency for 4th and 5th gears at both low speed and when the accelerator has a low degree of opening.
