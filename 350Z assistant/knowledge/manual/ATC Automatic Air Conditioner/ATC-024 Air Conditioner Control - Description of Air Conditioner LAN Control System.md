# [ATC-24 to ATC-29] AIR CONDITIONER CONTROL — Description of Air Conditioner LAN Control System — 2007 350Z service manual, Automatic Air Conditioner — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section ATC (Automatic Air Conditioner), ATC-24 to ATC-29 (ATC.pdf pages 24–29), parts group 27500, Revision: 2006 November. Part 1 of 2 of the topic “AIR CONDITIONER CONTROL”.

In this file: Description of Air Conditioner LAN Control System (ATC-24); System Construction (ATC-24); Description of Control System (ATC-28); Control Operation (ATC-29).

# [ATC-24] AIR CONDITIONER CONTROL › Description of Air Conditioner LAN Control System — 2007 350Z service manual, Automatic Air Conditioner

The LAN (Local Area Network) system consists of unified meter and A/C amp., mode door motor, air mix door motor and intake door motor. A configuration of these components is shown in the figure below.
[Figure SJIA0262E. Text in the figure: Unified meter and A/C amp. (Auto amp.); Air mix door motor, mode door motor and intake door motor; LCU; (Local; Communication; Control; Unit); interface; PBR.]

# [ATC-24] AIR CONDITIONER CONTROL › System Construction — 2007 350Z service manual, Automatic Air Conditioner

A small network is constructed between unified meter and A/C amp., air mix door motor, mode door motor and intake door motor. The unified meter and A/C amp. and motors are connected by data transmission lines and motor power supply lines. The LAN network is built through the ground circuits of each door motor. Addresses, motor opening angle signals, motor stop signals and error checking messages are all transmitted through the data transmission lines connecting the unified meter and A/C amp. and each door motor. The following functions are contained in LCUs built into the air mix door motor, the mode door motor and the intake door motor.
• Address
• Motor opening angle signal
• Data transmission
• Motor stop and drive decision
• Opening angle sensor (PBR function)
• Comparison
• Decision (Unified meter and A/C amp. indicated value and motor opening angle comparison)
[Figure SJIA0263E. Text in the figure: Power supply line; Communication line; Unified meter and; A/C amp.; (Auto amp.); Air mix; Mode; Intake; door motor.]

# [ATC-25] AIR CONDITIONER CONTROL › System Construction › OPERATION — 2007 350Z service manual, Automatic Air Conditioner

The unified meter and A/C amp. receives data from each of the sensors. The unified meter and A/C amp. sends mode door, air mix door and intake door opening angle data to the mode door motor LCU, air mix door motor LCU and intake door motor LCU. The mode door motor, air mix door motor and intake door motor read their respective signals according to the address signal. Opening angle indication signals received from the unified meter and A/C amp. and each of the motor position sensors is compared by the LCUs in each motor with the existing decision and opening angles. Subsequently, HOT/COLD, DEF/VENT and FRE/REC operation is selected. The new selection data are returned to the unified meter and A/C amp.
[Figure SJIA0264E. Text in the figure: Unified meter and; A/C amp.; (Auto amp.); Air mix; Mode; Intake; door motor; Opening angle indication signal; Door motor stop signal.]

# [ATC-25] AIR CONDITIONER CONTROL › System Construction › TRANSMISSION DATA AND TRANSMISSION ORDER — 2007 350Z service manual, Automatic Air Conditioner

Unified meter and A/C amp. data is transmitted consecutively to each of the door motors following the form shown in figure below.
**Start:**
Initial compulsory signal sent to each of the door motors.
**Address:**
Data sent from the unified meter and A/C amp. are selected according to data-based decisions made by the air mix door motor, mode door motor and intake door motor. If the addresses are identical, the opening angle data and error check signals are received by the door motor LCUs. The LCUs then make the appropriate error decision. If the opening angle data have no error, door control begins. If an error exists, the received data are rejected and corrected data received. Finally, door control is based upon the corrected opening angle data.

# [ATC-25] AIR CONDITIONER CONTROL › System Construction › TRANSMISSION DATA AND TRANSMISSION ORDER › Opening Angle: — 2007 350Z service manual, Automatic Air Conditioner

Data that shows the indicated door opening angle of each door motor.
**Error Check:**
In this procedure, transmitted and received data are checked for errors. Error data are then compiled. The error check prevents corrupted data from being used by the air mix door motor, the mode door motor and the intake door motor. Error data can be related to the following symptoms.
• Malfunction of electrical frequency
• Poor electrical connections
• Signal leakage from transmission lines
• Signal level fluctuation

# [ATC-26] AIR CONDITIONER CONTROL › System Construction › TRANSMISSION DATA AND TRANSMISSION ORDER › Stop Signal: — 2007 350Z service manual, Automatic Air Conditioner

At the end of each transmission, a stop operation, in-operation, or internal malfunction message is delivered to the unified meter and A/C amp. This completes one data transmission and control cycle.
[Figure RJIA2100E. Text in the figure: Transmission data form; Start; Address; Opening angle data; Error; Stop; check; signal; Transmitted from unified meter and A/C amp.; Transmitted from; door motors; Air mix; Mode; Intake; 0.1 sec.]

# [ATC-26] AIR CONDITIONER CONTROL › System Construction › AIR MIX DOOR CONTROL (AUTOMATIC TEMPERATURE CONTROL) — 2007 350Z service manual, Automatic Air Conditioner

The air mix door is automatically controlled so that in-vehicle temperature is maintained at a predetermined value by the temperature setting, ambient temperature, in-vehicle temperature and amount of sunload.
**FAN SPEED CONTROL**
Blower speed is automatically controlled by the temperature setting, ambient temperature, in-vehicle temperature, intake temperature, amount of sunload and air mix door position. With FAN control dial set to AUTO, the blower motor starts to gradually increase air flow volume. When engine coolant temperature is low, the blower motor operation is delayed to prevent cool air from flowing.

# [ATC-26] AIR CONDITIONER CONTROL › System Construction › INTAKE DOOR CONTROL — 2007 350Z service manual, Automatic Air Conditioner

The intake doors are automatically controlled by the temperature setting, ambient temperature, in-vehicle temperature, intake temperature, amount of sunload and ON/OFF operation of the compressor.
**MODE DOOR CONTROL**
The mode door is automatically controlled by the temperature setting, ambient temperature, in-vehicle temperature, intake temperature and amount of sunload.

# [ATC-27] AIR CONDITIONER CONTROL › System Construction › MAGNET CLUTCH CONTROL — 2007 350Z service manual, Automatic Air Conditioner

[Figure RJIA1348E. Text in the figure: BAT; A/C SW; Compressor; IPDM E/R; Fan control dial; Unified; CPU; meter; DATA LINE; Mode control dial; A/C amp.; and; (CAN); Compressor ON; signal; BCM; ECM; Refrigerant; Ambient sensor; pressure; sensor; Intake sensor; Compressor feed-; back signal.]

# [ATC-27] AIR CONDITIONER CONTROL › System Construction › MAGNET CLUTCH CONTROL (continued) — 2007 350Z service manual, Automatic Air Conditioner

When A/C switch is pressed, turn fan control dial to ON or set mode control dial to D/F, D/F2 or DEF position, unified meter and A/C amp. transmits compressor ON signal to BCM. BCM sends compressor ON signal to ECM, via CAN communication. ECM judges whether compressor can be turned ON, based on each sensor status (refrigerant-pressure sensor signal, throttle angle, etc.). If it judges compressor can be turned ON, it sends compressor ON signal to IPDM E/R, via CAN communication. Upon receipt of compressor ON signal from ECM, IPDM E/R turns air conditioner relay ON to operate compressor. When sending compressor ON signal to IPDM E/R via CAN communication line, ECM simultaneously sends compressor feedback signal to unified meter and A/C amp. via CAN communication line. Unified meter and A/C amp., then, uses input compressor feedback signal to control air inlet.

# [ATC-27] AIR CONDITIONER CONTROL › System Construction › SELF-DIAGNOSIS SYSTEM — 2007 350Z service manual, Automatic Air Conditioner

The self-diagnosis system is built into the unified meter and A/C amp. to quickly locate the cause of malfunctions.

# [ATC-28] AIR CONDITIONER CONTROL › Description of Control System — 2007 350Z service manual, Automatic Air Conditioner

The control system consists of input sensors, switches, unified meter and A/C amp. (microcomputer) and outputs. The relationship of these components is shown in the figure below:
[Figure RJIA2101E. Text in the figure: A/C LAN system; • Temperature control dial; Mode door motor; Ventilator door; (Potentio temperature control); (LCU: Local; A/C switch; Control Unit); Max. cool door; Mode control dial; Fan control dial; PBR (Potentio; Balance Resistor); Intake switch; built-in mode door; Defroster door; motor; Air mix door motor; Unified; Air mix door; meter and; A/C amp.; (Micro-; built-in air mix door; computer); Ambient sensor; Intake door motor; Intake door; In-vehicle sensor; Sunload sensor; built-in intake door; Compressor; Intake sensor; (Magnet clutch); Blower motor; Water temperature; BCM; ECM; IPDM E/R; Vehicle speed sensor; Refrigerant pressure sensor.]

# [ATC-29] AIR CONDITIONER CONTROL › Control Operation — 2007 350Z service manual, Automatic Air Conditioner

[Figure SJIA1109E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Mode control dial; Temperature control dial; Fan control dial; A/C; AUTO; OFF; HI; Rear window defogger switch; Intake switch; A/C switch.]
**MODE CONTROL DIAL**
The air discharge outlets are controlled with this dial. Mode doors are set to the defrost position with this dial. Also, intake doors are set to the outside air position. When shifting mode control dial to D/F, D/F2 or DEF position under the following conditions, compressor is turned ON. (A/C LED ON)
• FAN: ON
• A/C: OFF

# [ATC-29] AIR CONDITIONER CONTROL › Control Operation › TEMPERATURE CONTROL DIAL (POTENTIO TEMPERATURE CONTROL) — 2007 350Z service manual, Automatic Air Conditioner

The set temperature is increased or decreased with this dial.
**FAN CONTROL DIAL**
The blower speed is automatically or manually controlled with this dial. Twenty-five speeds are available for manual control. Shifting fan control dial to AUTO, compressor is turned ON automatically.
**REAR WINDOW DEFOGGER SWITCH**
When illumination is ON, rear window is defogged.
**INTAKE SWITCH**
• When intake switch is ON, REC LED turns ON, and air inlet is fixed to REC.
• When press intake switch again, FRE LED turns ON, and air inlet is fixed to FRE.
• When intake switch is pressed for approximately 1.5 seconds or longer, REC and FRE LEDs blink twice. Then, automatic control mode is entered. Inlet status is displayed even during automatic control.

# [ATC-29] AIR CONDITIONER CONTROL › Control Operation › INTAKE SWITCH (continued) — 2007 350Z service manual, Automatic Air Conditioner

• When FRE LED is turned ON, shifting mode control dial to D/F, D/F2 or DEF, or when compressor is turned from ON to OFF, intake switch is automatically turned OFF (fixed to FRE mode). REC mode can be re-entered by pressing intake switch again, and then compressor is turned ON. (Except D/F, D/F2 or DEF position)
**A/C SWITCH**
Compressor is ON or OFF with this switch. (Pressing the A/C switch when the fan control dial is ON, will turn OFF the A/C switch and compressor.)
