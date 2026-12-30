# [GW-18 to GW-25] POWER WINDOW SYSTEM — Component Parts and Harness Connector Location — 2007 350Z service manual, Glass, Window System and Mirrors — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section GW (Glass, Window System and Mirrors), GW-18 to GW-25 (GW.pdf pages 18–25), parts group 25401, Revision: 2006 November. Part 1 of 5 of the topic “POWER WINDOW SYSTEM”.

In this file: Component Parts and Harness Connector Location (GW-18); System Description (GW-19); Schematic (GW-22); Wiring Diagram — WINDOW — (GW-23).

# [GW-18] POWER WINDOW SYSTEM › Component Parts and Harness Connector Location — 2007 350Z service manual, Glass, Window System and Mirrors

[Figure PIIB0804E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Battery; Power window main switch; D7; 40A; Fuse and fusible; link box; 10A; 10A.; Front; Fuse block (J/B) fuse layout; View with dash side LH removed; Door key; Fuse block (J/B); cyliņder switch; D12; .111um; BCM; (Body Control Module); M90; M91; B83; oo; Power window; motor LH; D9; Storage lid unlock; actuator RH; Soft top control unit; B67; Roadster; Driver side; door switch; B17; actuator LH.]

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-19] POWER WINDOW SYSTEM › System Description — 2007 350Z service manual, Glass, Window System and Mirrors

Power is supplied at all times
• through 40A fusible link (letter F , located in the fuse and fusible link box)
• to BCM terminal 55.
• through 10A fuse [No. 18, located in the fuse block (J/B)]
• to BCM terminal 42.
• through BCM terminal 54
• to power window main switch terminal 1.
• to power window sub-switch terminal 10.
With ignition switch in ON or START position, power is supplied
• through 10A fuse [No.1, located in the fuse block (J/B)]
• to BCM terminal 38.
• through BCM terminal 53
• to power window main switch terminal 10.
Ground is supplied
• to BCM terminal 52
• through  grounds M30 and M66.
• to power window main switch terminal 15
• through  grounds M30 and M66.
• to power window sub-switch terminal 11
• through  grounds M30 and M66.

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-19] POWER WINDOW SYSTEM › System Description › MANUAL OPERATION — 2007 350Z service manual, Glass, Window System and Mirrors

**Driver Side Door WINDOW UP**
When the driver side window switch in the power window main switch is pressed in the up position, Power is supplied
• through power window main switch terminal 8
• to driver side power window motor terminal 2.
Ground is supplied
• through driver side power window motor terminal 1
• to power window main switch terminal 11.
Then, the motor raises the window until the switch is released.
**WINDOW DOWN**
When the driver side window switch in the power window main switch is pressed in the down position, Power is supplied
• through power window main switch terminal 11
• to driver side power window motor terminal 1.
Ground is supplied
• through side power window motor terminal 2.
• to power window main switch terminal 8
Then, the motor lowers the window until the switch is released.
**Passenger Side Door POWER WINDOW SUB-SWITCH OPERATION WINDOW UP**
When the power window sub-switch is pressed in the up position, Power is supplied
• through power window sub-switch terminal 8
• to passenger side power window motor terminal 2.

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-19] POWER WINDOW SYSTEM › System Description › MANUAL OPERATION (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

Ground is supplied
• through passenger side power window motor terminal 1.

# [GW-20] POWER WINDOW SYSTEM › System Description › MANUAL OPERATION (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

• to power window sub-switch terminal 9
Then, the motor raises the window until the switch is released.
**WINDOW DOWN**
When the power window sub-switch is pressed in the down position, Power is supplied
• through power window sub-switch terminal 9
• to passenger side power window motor terminal 1.
Ground is supplied
• through passenger side power window motor terminal 2.
• to power window sub-switch terminal 8
Then, the motor lowers the window until the switch is released.
**POWER WINDOW MAIN SWITCH OPERATION**
Signal is sent
• though power window main switch terminal 12.
• to power window sub-switch terminal 16
The operation of passenger side power window with power window main switch is as same as the operation with power window sub-switch.

# [GW-20] POWER WINDOW SYSTEM › System Description › POWER WINDOW SERIAL LINK — 2007 350Z service manual, Glass, Window System and Mirrors

Power window main switch, power window sub-switch and BCM transmit and receive the signal by power window serial link. The under mentioned signal is transmitted from BCM to power window main switch.
• Driver side door switch signal
• Keyless power window down signal
The under mentioned signal is transmitted from BCM to power window sub-switch.
• Passenger side door switch signal
• Keyless power window down signal
The under mentioned signal is transmitted from power window main switch to power window sub-switch.
• Passenger side door window operation signal
• Power window control by key cylinder switch signal
• Retained power operation signal
• Power window lock signal

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-20] POWER WINDOW SYSTEM › System Description › AUTO OPERATION — 2007 350Z service manual, Glass, Window System and Mirrors

The power window AUTO feature enables the driver to open or close the window without holding the window switch in the down or up position.
**POWER WINDOW LOCK**
The power window lock is designed to lock operation of passenger side door window. When the lock position, power window lock signal is sent by using power window serial link from power window main switch to power window sub-switch. When power window sub-switch is receiving the lock signal, prohibits the operation of passenger side power window by power window sub-switch.

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-20] POWER WINDOW SYSTEM › System Description › RETAINED POWER OPERATION — 2007 350Z service manual, Glass, Window System and Mirrors

When the ignition switch is turned to the OFF position from ON or START position.
**Power is supplied for 45 seconds**
• through BCM terminal 53.
• to power window main switch terminal 10
When power and ground are supplied, the BCM continues to be energized, and the power window can be operated. The retained power operation is canceled when the driver side door or the passenger side door is opened. RAP signal period can be changed by CONSULT-III. Refer to GW-29, "CONSULT-III Function (BCM)" .

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-21] POWER WINDOW SYSTEM › System Description › ANTI-PINCH SYSTEM — 2007 350Z service manual, Glass, Window System and Mirrors

Power window main switch and power window sub-switch monitors the power window motor operation and the power window position (full closed or other) for driver side and passenger side power window by the signals from encoder and limit switch in power window motor (driver side and passenger side). When power window main switch detects interruption during the following close operation,
• automatic close operation when ignition switch is in the “ON” position
• automatic close operation during retained power operation
• manual close operation during retained power operation
Power window main switch or power window sub-switch controls each power window motor for open and the power window will be lowered about 150 mm (5.91 in).

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-21] POWER WINDOW SYSTEM › System Description › POWER WINDOW CONTROL BY THE KEY CYLINDER SWITCH — 2007 350Z service manual, Glass, Window System and Mirrors

When ignition key switch is OFF, power window can be opened or closed by turning the door key cylinder UNLOCK / LOCK position more then 1.5 second over condition.
• Power window can be opened as the door key cylinder is kept fully turning to the UNLOCK position.
• Power window can be closed as the door key cylinder is kept fully turning to the LOCK position.
The power window operation by the key cylinder switch stops when the following operations are performed.
• While performing open / close the window with power window main switch.
• When the ignition switch is turned ON while the power window control operation by the key cylinder switch.

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-21] POWER WINDOW SYSTEM › System Description › AUTOMATIC WINDOW ADJUSTING FUNCTION — 2007 350Z service manual, Glass, Window System and Mirrors

When the driver's / passenger's door(s) is opened, the window of the opened door is lowered approx. 10 mm (0.39in). When the door is closed, the window is raised to fully-closed positions. Automatic window adjusting function system (opening operation) does not operate when the following.
• The window is 10 mm (0.39 in) or more open from fully-closed positions.
Automatic window adjusting function system (closing operation) does not operate when the following.
• The automatic window adjusting function system (opening operation) operation.
• The keyless power window operation.
• The power window control by the key cylinder switch operation.

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-22] POWER WINDOW SYSTEM › Schematic — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT0969E. Text read from the wiring diagram (labels only, connections are in the drawing): : Roadster models; PASSENGER SIDE; POWER WINDOW; LIMIT SWITCH; ENCODER; MOTOR; RS; 12; 15; POWER WINDOW SUB-SWITCH; CPU; ILLUMINATION; STROKE; UNLOCK; DOOR KEY CYLINDER SWITCH; BETWEEN FULL; STROKE AND N; DRIVER SIDE; 13; 16; OR; UNIT; LOCK; SOFT TOP; CONTROL; 36; 14; 10; IGNITION SWITCH; FUSE; 53; ACC or ON; 44; BCM (BODY CONTROL MODULE); system; PASSENGER; NATIC; ON or START; SWITCH; CAN; OOR; MAIN SWITCH; 38; SIDE; LOCK SWITCH;
[Wiring diagram TIWT0969E, text continued: DATA LINE; 42; 62; CONNECTOR; 40; DATA LINK; FUSIBLE; 39; BATTERY; 52.]

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-23] POWER WINDOW SYSTEM › Wiring Diagram — WINDOW — — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT2275E. Text read from the wiring diagram (labels only, connections are in the drawing): GW-WINDOW-01; IGNITION SWITCH; BATTERY; ON OR START; ACC OR ON; :DATA LINE; FUSE; REFER TO PG-POWER.; 10A; BLOCK; 40A; 18; (J/B); 12A; 1A; M4; DATA LINK; CONNECTOR; 15A; M8; LG; GY; 71G; E108; 14; ■G; TO; EC-MAIN; M15; W/L; TO LAN-CAN; 38; 11; 42; 55; 39; 40; IGN; ACC; BAT (FUSE); BAT (F/L); CAN-H; CAN-L; BCM; (BODY CONTROL;

Everyday words: window won't roll down, window stuck, auto window does not work, window drops when door opens.

# [GW-23] POWER WINDOW SYSTEM › Wiring Diagram — WINDOW — (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT2275E, text continued: DOOR SW; POWER; POWER WINDOW POWER WINDOW; MODULE); (DR); (AS); GND; SERIAL LINK; WINDOW; POWER SUPPLY POWER SUPPLY; (RAP); (BAT); M90; M91; B83; 62; 12; 52; 22; 53; 54; Y/B; M12; 32L; 44J; M74:; D31; TO GW-; B1; 8L; SB; WINDOW-03; ISB; M11; 8K; 30K; 32K; PASSENGER; PU/W; D1; BR; SIDE; OPEN; DOOR; SWITCH;
[Wiring diagram TIWT2275E, text continued: B23; BRI; NEXT PAGE; CLOSED; DRIVER; B17; M30; M66; REFER TO THE FOLLOWING.; 16151413; 1110; (SMJ); -SUPER MULTIPLE JUNCTION; 87; 21; -FUSE BLOCK-JUNCTION; BOX (J/B); -ELECTRICAL UNITS.]

# [GW-24] POWER WINDOW SYSTEM › Wiring Diagram — WINDOW — (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT1593E. Text read from the wiring diagram (labels only, connections are in the drawing): GW-WINDOW-02; LIMIT SWITCH; DOWN; DRIVER SIDE; ENCODER; FULL; POWER WINDOW; MOTOR; UP; OTHER; CLOSED; D9; PAGE; NEXT; OR; GY; LG; 13; 14; POWER; PULSE; SW; LIMIT; SOFT TOP :; RS; ENCODER AND; LIMIT SW GND; UNLOCK; LOCK; CPU; ILLUMI-; NATION; WINDOW; MAIN; SWITCH; D7; SERIAL; KEY CYL; BAT; RAP; LINK; GND; LOCK SW; UNLOCK SW; 10;
[Wiring diagram TIWT1593E, text continued: 12; 15; BR; PU/W; B/R; SB; BETWEEN; STROKE; DOOR; CEDING; PRE-; AND N; KEY CYLINDER; D12; : ROADSTER MODELS; D1; 31K; M11; M30; M66; REFER TO THE FOLLOWING.; -SUPER MULTIPLE; 161514; 131211; JUNCTION (SMJ).]

# [GW-25] POWER WINDOW SYSTEM › Wiring Diagram — WINDOW — (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT1594E. Text read from the wiring diagram (labels only, connections are in the drawing): GW-WINDOW-03; SOFT TOP; CONTROL; RS; : ROADSTER MODELS; P/WDW DOWN; UNIT; REQUEST; B67; 36; PU; TO GW-; B1; WINDOW-01; 52J; M12; SB; Y/G; PRECEDING; 9K; PAGE; D1; M11; M74; 9L; D31; 16; 10; BAT; 13; POWER; WINDOW; SOFT TOP :; SERIAL; LINK; ILLUMINATION; CPU; SUB-SWITCH; D37; ENCODER; ENCODER AND; UP; DOWN; PULSE; LIMIT SW;

# [GW-25] POWER WINDOW SYSTEM › Wiring Diagram — WINDOW — (continued) — 2007 350Z service manual, Glass, Window System and Mirrors

[Wiring diagram TIWT1594E, text continued: LIMIT SW GND; GND; 12; 15; 11; BR; GY; 31L; PASSENGER; SIDE; OTHER; FULL; CLOSED; MOTOR; D38; LIMIT SWITCH; M66; M30; REFER TO THE FOLLOWING.; 3635; 25; 24; 34; 23; 33; 22; 21; 3130; 2928; 20; 19; 27; 18; 17; 161514; 1312; 1110; -SUPER; 32; 26; MULTIPLE JUNCTION (SMJ).]
