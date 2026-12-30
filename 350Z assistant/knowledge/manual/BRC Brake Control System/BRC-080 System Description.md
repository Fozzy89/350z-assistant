# [BRC-80 to BRC-82] SYSTEM DESCRIPTION — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-80 to BRC-82 (BRC.pdf pages 80–82), parts group 00000, Revision: 2006 November.

In this file: System Diagram (BRC-80); VDC Function (BRC-80); TCS Function (BRC-80); ABS Function (BRC-81); EBD Function (BRC-81); Hydraulic Circuit Diagram (BRC-81); CAN Communication (BRC-81).

# [BRC-80] SYSTEM DESCRIPTION › System Diagram — 2007 350Z service manual, Brake Control System

[Figure SFIA1885E. Text in the figure: : Brake hydraulic line; (A/T models); Combination meter; : Electric line; (VDC OFF indicator lamp); (ABS warning lamp); Steering; angle; (SLIP indicator lamp); ECM; TCM; sensor; (Brake warning lamp); Injector; signal; operation; CAN; VDC / TCS / ABS; Control unit; Throttle opening signal; Front wheel; sensor (RH); Throttle motor; Master cylinder; Rear wheel; Yaw rate / side G-sensor; Pressure sensor; Actuator signal; sensor (LH); VDC actuator; Front wheel sensor (LH).]

# [BRC-80] SYSTEM DESCRIPTION › VDC Function — 2007 350Z service manual, Brake Control System

• In addition to the TCS/ABS function, the driver steering amount and brake operation amount are detected from the steering angle sensor and pressure sensor, and the vehicle's driving status (amount of understeering / over-steering) is determined from information from the yaw rate/side G sensor, wheel sensor, etc., and this information is used to improve vehicle stability by controlling the braking and engine power to all four wheels.
• The SLIP indicator lamp flashes to inform the driver of VDC operation.
• During VDC operation, the body and brake pedal lightly vibrate and mechanical noises may be heard. This is normal.
• The ABS warning lamp, VDC OFF indicator lamp, and SLIP indicator lamp might turn on when the vehicle is subject to strong shaking or large vibration, such as when the vehicle is on a turn table or a ship while the engine is running. In this case, restart the engine on a normal road, and if the ABS warning lamp, VDC OFF indicator lamp, and SLIP indicator lamp turn off, there is no problem.

# [BRC-80] SYSTEM DESCRIPTION › TCS Function — 2007 350Z service manual, Brake Control System

• The wheel spin of the drive wheels is detected by the VDC/TCS/ABS control unit from the wheel speed signals from the four wheels, so if wheel spin occurs, the rear wheel right and left brake fluid pressure control and engine fuel cut are conducted while the throttle value is restricted to reduce the engine torque and decrease the amount of wheel spin. In addition, the degree the throttle is opened is controlled to achieve the optimum engine torque.
• Depending on road circumstances, the driver may have a sluggish feel. This is normal, because the optimum traction has the highest priority under TCS operation.
• TCS may be activated any time the vehicle suddenly accelerates, suddenly downshifts, or is driven on a road with a varying surface friction coefficient.
• During TCS operation, it informs a driver of system operation by flashing SLIP indicator lamp.

# [BRC-81] SYSTEM DESCRIPTION [VDC/TCS/ABS] › ABS Function — 2007 350Z service manual, Brake Control System

• The Anti-Lock Braking System is a function that detects wheel revolution while braking, and it improves handling stability during sudden braking by electrically preventing 4 wheel lock. Maneuverability is also improved for avoiding obstacles.
•  If the electrical system breaks down, then the Fail-Safe function starts, the ABS becomes inoperative, and the ABS warning lamp turns on.
• Electrical System Diagnosis by CONSULT-III is available.

# [BRC-81] SYSTEM DESCRIPTION [VDC/TCS/ABS] › EBD Function — 2007 350Z service manual, Brake Control System

• Electronic Brake Distribution is a function that detects subtle slippages between the front and rear wheels during braking, and it improves handling stability by electronically controlling the Brake Fluid Pressure which results in reduced rear wheel slippage.
• In case of electrical system break down, the Fail-Safe function is activated, the EBD and ABS becomes inoperative, and the ABS warning lamp and brake warning lamp are turned on.
• Electrical System Diagnosis by CONSULT-III is available.

# [BRC-81] SYSTEM DESCRIPTION [VDC/TCS/ABS] › Hydraulic Circuit Diagram — 2007 350Z service manual, Brake Control System

[Figure SFIA0831E. Text in the figure: Master cylinder; Primary side; Secondary side; Primary side VDC switch-over; Secondary side VDC switch-over; valve1; VDC actuater; valve2; Check; M valve; valve; Pressure sensor; Outlet valve; Inlet solenoid; Damper; =水; Pump; Inlet valve; Return check; Reservoir; Outlet solenoid; Front LH; Rear RH; Rear LH; Front RH; caliper.]

# [BRC-81] SYSTEM DESCRIPTION [VDC/TCS/ABS] › CAN Communication › SYSTEM DESCRIPTION — 2007 350Z service manual, Brake Control System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only. Refer to LAN-48, "CAN System Specification Chart" .
