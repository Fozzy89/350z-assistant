# [BCS-3 to BCS-10] BCM (BODY CONTROL MODULE) — System Description — 2007 350Z service manual, Body Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BCS (Body Control System), BCS-3 to BCS-10 (BCS.pdf pages 3–10), parts group 284B2, Revision: 2006 November. Part 1 of 2 of the topic “BCM (BODY CONTROL MODULE)”.

In this file: System Description (BCS-3).

# [BCS-3] BCM (BODY CONTROL MODULE) › System Description — 2007 350Z service manual, Body Control System

BCM (Body Control Module) controls the operation of various electrical units installed in the vehicle.
**BCM FUNCTION**
BCM has combination switch reading function for reading the operation of combination switches (light, wiper, washer and turn signal) in addition to a function for controlling the operation of various electrical components. Also it has an interface function allowing it to receive signals from the unified meter and A/C amp., and send signals to ECM using CAN communication.

# [BCS-3] BCM (BODY CONTROL MODULE) › System Description › COMBINATION SWITCH READING FUNCTION › Description — 2007 350Z service manual, Body Control System

• BCM reads combination switch (lighting switch, wiper switch) status, and controls various electrical component, according to the results.
• BCM reads information of a maximum of 20 switches by combining five output terminals (OUTPUT 1 - 5) and five input terminals (INPUT 1 - 5).
**Operation Description**
• BCM activates transistors of output terminals (OUTPUT 1 - 5) periodically and, allows current to flow in turn.
• If any (1 or more) switches are turned ON, circuit of output terminals (OUTPUT 1 - 5) and input terminals (INPUT 1 - 5) becomes active.
• At this time, transistors of output terminals (OUTPUT 1 - 5) are activated to allow current to flow. When voltage of input terminals (INPUT 1 - 5) corresponding to that switch changes, interface in BCM detects voltage change, and BCM determines that switch is ON.

# [BCS-3] BCM (BODY CONTROL MODULE) › System Description › COMBINATION SWITCH READING FUNCTION › Operation Description (continued) — 2007 350Z service manual, Body Control System

[Figure PKIC4861E. Text in the figure: BCM; Combination switch; Output 1; TURN RH; TURN LH; FR WIPER LOW; FR WASHER; Output 2; PASSING; HEADLAMP 1; FR WIPER INT; FR WIPER HI; Output 3; HI BEAM; HEADLAMP 2; RR WASHER; INT VOLUME 1; Output 4; INT VOLUME 3; RR WIPER INT; Output 5; CPU; RR WIPER; INT VOLUME 2; I/F; LIGHTING SW; WIPER SW; Input 1; /F; Input 2; Input 3; Input 4; Input 5; 1 : LIGHTING SWITCH 1ST POSITION.]

# [BCS-4] BCM (BODY CONTROL MODULE) › System Description › COMBINATION SWITCH READING FUNCTION › Operation Table of BCM and Combination Switches — 2007 350Z service manual, Body Control System

BCM reads operation status of combination switch using combinations shown in table below.
[Figure PKIC4963E. Text in the figure: COMB SW; OUTPUT 1; OUTPUT 2; OUTPUT 3; OUTPUT 4; OUTPUT 5; ON; OFF; FR; INT; RR; INPUT 1; WIPER; VOLUME; HI ON; HI OFF; 1 ON; 1 OFF; INT ON; INT OFF; 2 ON; 2 OFF; INPUT 2; WASHER; 3 ON; 3 OFF; INPUT 3; LOW ON; LOW OFF; TURN LH; PASSING; HEAD-; INPUT 4; LAMP; HI; TURN RH; BEAM; LIGHTING; SW; INPUT 5; (1st) ON; (1st) OFF.]
**NOTE:**
Headlamp system has a dual circuit.

# [BCS-5] BCM (BODY CONTROL MODULE) › System Description › COMBINATION SWITCH READING FUNCTION › Sample Operation (When lighting switch 1ST position is turned ON) — 2007 350Z service manual, Body Control System

• When lighting switch 1ST position is turned ON, contact in combination switch turns ON. At this time if OUTPUT 4 transistor is activated, BCM detects that voltage changes in INPUT 5.
• When OUTPUT 4 transistor is ON, BCM detects that voltage changes in INPUT 5, and judges that lighting switch 1ST position is ON. Then BCM sends lighting switch (1ST position) ON signal to IPDM E/R using CAN communication.
• When OUTPUT 4 transistor is activated again, BCM detects that voltage changes in INPUT 5, and recognizes that lighting switch 1ST position is continuously ON.

# [BCS-5] BCM (BODY CONTROL MODULE) › System Description › COMBINATION SWITCH READING FUNCTION › Sample Operation (When lighting switch 1ST position is turned ON) (continued) — 2007 350Z service manual, Body Control System

[Figure SKIB7456E. Text in the figure: BCM; Combination switch; Output 1; TURN RH; TURN LH; FR WIPER LOW; FR WASHER; Output 2; HEADLAMP 1; PASSING; FR WIPER INT; FR WIPER HI; Output 3; HI BEAM; HEADLAMP 2; RR WASHER; INT VOLUME 1; Output 4; INT VOLUME 3; RR WIPER INT; Output 5; CPU; RR WIPER; INT VOLUME 2; /F; LIGHTING SW; WIPER SW; Input 1; Input 2; Input 3; Input 4; Input 5; 1 : LIGHTING SWITCH 1ST POSITION.]
    **NOTE:**
    Each OUTPUT terminal transistor is activated at 10 ms intervals. Therefore after switch is turned ON, electrical loads are activated with time delay. But this time delay is so short that it cannot be detected by human senses.

# [BCS-6] BCM (BODY CONTROL MODULE) › System Description › COMBINATION SWITCH READING FUNCTION › Operation Mode — 2007 350Z service manual, Body Control System

The combination switch reading function has the operation modes shown below.
1. Normal mode
– When BCM is not in sleep mode, OUTPUT terminals (1 - 5) each turn ON-OFF every 10 ms.
2. Sleep mode
– When BCM is in sleep mode BCM enters low power mode. OUTPUT (1 - 5) turn ON-OFF every 60 ms, and only input from light switch system is accepted.
[Figure PKIC4919E. Text in the figure: Nomal; 10ms; Sleep; 60ms; status; ON; Output 1 OFF; Output 2 OFF; Output 3 OFF; Output 4 OFF; NO; Output 5 OFF; Input 1 OFF; Input 2 OFF; Input 3 OFF; Input 4 OFF; Input 5 OFF; : Reading data.]

# [BCS-6] BCM (BODY CONTROL MODULE) › System Description › CAN COMMUNICATION CONTROL — 2007 350Z service manual, Body Control System

CAN communication allows a high rate of information transmission through the two communication lines (CAN L line, CAN H line) connecting the various control units in the system. Each control unit transmits/receives data but selectively reads required data only. For details of signals that are transmitted/received by BCM via CAN communication, refer to LAN-48, "CAN System Specification Chart" .

# [BCS-7] BCM (BODY CONTROL MODULE) › System Description › BCM STATUS CONTROL — 2007 350Z service manual, Body Control System

BCM changes its status depending on the operation status in order to save power consumption.
1. CAN communication status
    • With ignition switch ON, CAN communicates with other control units normally.
    • Control by BCM is being operated properly.
    • When ignition switch is OFF, switching to sleep mode is possible.
    • Even when ignition switch is OFF, if CAN communication with IPDM E/R and combination meter is active, CAN communication status is active.
2. Sleep transient status
    • This status shuts down CAN communication when ignition switch is turned OFF.
    • It transmits sleep request signal to IPDM E/R and combination meter.
    • Two seconds after CAN communication of all control units stops, sleep transient status switches to CAN communication inactive status.
3. CAN communication inactive status
    • With ignition switch OFF, CAN communication is not active.
    • With ignition switch OFF, control performed only by BCM is active.
    • Three seconds after CAN communication of all control units stops, CAN communication inactive status switches to sleep status.
4. Sleep status

# [BCS-7] BCM (BODY CONTROL MODULE) › System Description › BCM STATUS CONTROL (continued) — 2007 350Z service manual, Body Control System

• BCM is activated with low power mode.
    • CAN communication is not active.
    • When CAN communication operation is detected, it switches to CAN communication status.
    • When a state of the following switches changes, it switches to CAN communication state.
    – Key switch (ACC, ON)
    – Hazard switch
    – Door lock/unlock switch
    – Front door switch (driver side, passenger side)
    – Back door opener switch (coupe models)
    – Trunk lid opener switch (roadster models)
    – Combination switch (passing, lighting switch 1ST position)
    – Key fob (lock/unlock signal)
    – Key cylinder switch
    • When control performed only by BCM is required by switch, it shifts to CAN communication inactive mode.
    • Status of combination switch reading function is changed.

# [BCS-8] BCM (BODY CONTROL MODULE) › System Description › SYSTEMS CONTROLLED BY BCM DIRECTLY — 2007 350Z service manual, Body Control System

| System | Reference |
|---|---|
| Power door lock system | BL-21, "POWER DOOR LOCK SYSTEM" |
| Remote keyless entry system | BL-59, "REMOTE KEYLESS ENTRY SYSTEM" |
| Power window system NOTE ¹ | GW-18, "POWER WINDOW SYSTEM" |
| Power seat NOTE ¹ | SE-12, "POWER SEAT/FOR COUPE" or SE-15, "POWER SEAT/FOR ROADSTER" |
| Interior room lamp | LT-128, "INTERIOR ROOM LAMP" |
| Rear wiper and washer system NOTE ² | WW-36, "REAR WIPER AND WASHER SYSTEM" |

**NOTE:**
  1. Power supply only. No system control.
  2. Coupe models

# [BCS-8] BCM (BODY CONTROL MODULE) › System Description › SYSTEMS CONTROLLED BY BCM AND IPDM E/R — 2007 350Z service manual, Body Control System

| System | Reference |
|---|---|
| Panic alarm | BL-59, "REMOTE KEYLESS ENTRY SYSTEM" |
| Theft warning | BL-125, "VEHICLE SECURITY (THEFT WARNING) SYSTEM" |
| NVIS (NATS) | BL-150, "NVIS (NISSAN VEHICLE IMMOBILIZER SYSTEM-NATS)" |
| Headlamp (For USA) | LT-5, "HEADLAMP (FOR USA)" |
| • Headlamp (For Canada) • Daytime light system | LT-32, "HEADLAMP (FOR CANADA) - DAYTIME LIGHT SYSTEM -" |
| • Parking, license plate and tail lamps • Battery saver control | LT-103, "PARKING, LICENSE PLATE AND TAIL LAMPS" |
| Front wiper and washer system | WW-4, "FRONT WIPER AND WASHER SYSTEM" |
| Rear window defogger | GW-56, "REAR WINDOW DEFOGGER" |

# [BCS-8] BCM (BODY CONTROL MODULE) › System Description › SYSTEMS CONTROLLED BY BCM AND COMBINATION METER — 2007 350Z service manual, Body Control System

| System | Reference |
|---|---|
| Warning chime | DI-71, "WARNING CHIME" |
| Turn signal and hazard warning lamps | LT-65, "TURN SIGNAL AND HAZARD WARNING LAMPS" |
| Low tire pressure warning system | WT-10, "TIRE PRESSURE MONITORING SYSTEM" |

# [BCS-9] BCM (BODY CONTROL MODULE) › System Description › MAJOR COMPONENTS AND CONTROL SYSTEM — 2007 350Z service manual, Body Control System

| System | Input | Output |
|---|---|---|
| Remote control entry system | • Remote keyless entry receiver • Key switch • All-door switch | • All-door locking actuator • Turn signal lamp (LH, RH) |
| Power door lock system | • Power window main switch (door lock and unlock switch) • Power window sub switch (passenger side) (door lock and unlock switch) | All-door locking actuator |
| Power supply (IGN) to power window | Ignition power supply | Power window system |
| Power supply (BAT) to power window and power seat | Battery power supply | Power window system and power seat |
| Panic alarm | • Key switch • Remote keyless entry receiver | IPDM E/R |
| Theft warning system | • All-door switch • Remote keyless entry receiver • Power window main switch (door lock and unlock switch) | • IPDM E/R • Security indicator lamp |
| Exterior lamp battery saver control | • Ignition switch • Combination switch | IPDM E/R |
| Headlamp | Combination switch | IPDM E/R |

# [BCS-9] BCM (BODY CONTROL MODULE) › System Description › MAJOR COMPONENTS AND CONTROL SYSTEM (continued) — 2007 350Z service manual, Body Control System

(table continued)

| System | Input | Output |
|---|---|---|
| Daytime light system | • Engine status signal • Ignition switch • Combination switch • Parking brake signal | IPDM E/R |
| Tail lamp | Combination switch | IPDM E/R |
| Turn signal lamp | • Combination switch • Ignition switch | • Turn signal lamp • Combination meter |
| Hazard lamp | Hazard switch | • Turn signal lamp • Combination meter |
| Room lamp timer | • Key switch • Remote keyless entry receiver • Power window main switch (door lock and unlock switch) • All-door switch | • Interior room lamp • Map lamp • Key hole illumination |
| Interior lamp battery saver control | • Ignition switch • Remote keyless entry receiver • All-door switch | BCM |
| Key warning chime | • Key switch • Front door switch driver side | Combination meter (warning buzzer) |
| Light warning chime | • Combination switch • Ignition switch • Front door switch driver side | Combination meter (warning buzzer) |

# [BCS-9] BCM (BODY CONTROL MODULE) › System Description › MAJOR COMPONENTS AND CONTROL SYSTEM (continued) — 2007 350Z service manual, Body Control System

(table continued)

| System | Input | Output |
|---|---|---|
| Seat belt warning chime | • Combination meter [Seat belt buckle (driver side) switch] • Ignition switch | Combination meter (warning buzzer) |
| Front wiper and washer system | • Combination switch • Combination meter • Ignition switch | IPDM E/R |

# [BCS-10] BCM (BODY CONTROL MODULE) › System Description › MAJOR COMPONENTS AND CONTROL SYSTEM (continued) — 2007 350Z service manual, Body Control System

| System | Input | Output |
|---|---|---|
| Rear wiper and washer system NOTE | • Combination switch • Ignition switch | Rear wiper motor |
| Rear window defogger | • Rear window defogger switch • Ignition switch | IPDM E/R |
| A/C switch signal | Unified meter and A/C amp. | ECM |
| Blower fan switch signal | Unified meter and A/C amp. | ECM |
| Low tire pressure warning system | Remote keyless entry receiver | Combination meter |

**NOTE:**
Coupe models
