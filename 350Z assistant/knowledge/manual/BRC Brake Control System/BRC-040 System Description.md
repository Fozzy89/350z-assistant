# [BRC-40 to BRC-42] SYSTEM DESCRIPTION — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-40 to BRC-42 (BRC.pdf pages 40–42), parts group 00000, Revision: 2006 November.

In this file: System Diagram (BRC-40); TCS Function (BRC-40); ABS Function (BRC-40); EBD Function (BRC-40); Hydraulic Circuit Diagram (BRC-41); CAN Communication (BRC-41).

# [BRC-40] SYSTEM DESCRIPTION › System Diagram — 2007 350Z service manual, Brake Control System

[Figure SFIA1218E. Text in the figure: ECM; Combination meter; TCM; (ABS warning lamp); (TCS OFF indicator lamp); : Brake hydraulic line; : Electric signal line; control signal; Fuel cut-off; (SLIP indicator lamp); Throttle control signal; (Brake warning lamp); CAN communication; Master; cylinder; Front wheel sensor RH; Electric throttle control; Rear wheel; sensor RH; TCS/; (Actuator); control; ABS; unit; ABS actuator and electric; sensor LH; unit (control unit); Front wheel sensor LH.]

# [BRC-40] SYSTEM DESCRIPTION › TCS Function — 2007 350Z service manual, Brake Control System

• The wheel spin occurrence of the drive wheels is detected by the ABS actuator and electric unit (control unit) using the wheel speed signals from all four wheels, so when wheel spin occurs, the amount of wheel spin is reduced by cutting the fuel to the engine, and partially closing the throttle valve to reduce the engine torque. The throttle opening is also controlled to obtain the optimum engine torque.
• Depending on road circumstances, the driver may have a sluggish feel. This is normal, because the optimum traction has the highest priority under TCS operation.
• TCS may be activated any time the vehicle suddenly accelerates, suddenly downshifts, or is driven on a road with a varying surface friction coefficient.
• During TCS operation, it informs a driver of system operation by flashing SLIP indicator lamp.

# [BRC-40] SYSTEM DESCRIPTION › ABS Function — 2007 350Z service manual, Brake Control System

• The Anti-Lock Braking System is a function that detects wheel revolution while braking, and it improves handling stability during sudden braking by electrically preventing 4 wheel lock. Maneuverability is also improved for avoiding obstacles.
•  If the electrical system breaks down, then the Fail-Safe function starts, the ABS becomes inoperative, and the ABS warning lamp turns on.
• Electrical system diagnosis by CONSULT-III is available.

# [BRC-40] SYSTEM DESCRIPTION › EBD Function — 2007 350Z service manual, Brake Control System

• The Electronic Brake Distribution is a function that detects subtle slippages between the front and rear wheels during braking, and it improves handling stability by electronically controlling the Brake Fluid Pressure which results in reduced rear wheel slippage.
• In case of electrical system break down, the Fail-Safe function is activated, the EBD and ABS becomes inoperative, and the ABS warning lamp and brake warning lamp are turned on.
• Electrical system diagnosis by CONSULT-III is available.

# [BRC-41] SYSTEM DESCRIPTION [TCS/ABS] › Hydraulic Circuit Diagram — 2007 350Z service manual, Brake Control System

[Figure SFIA3263E. Text in the figure: Master cylinder; ABS actuator and electric unit; (control unit); Primary side; Secondary side; Outlet valve; valve; Inlet solenoid; )(valve; Inlet; Inlet solenoid,; Pump[; solenoid; MH; Return; check; MOTOR; Outlet; Reservoir; Front LH; Rear RH; Rear LH; Front RH; caliper.]

# [BRC-41] SYSTEM DESCRIPTION [TCS/ABS] › CAN Communication › SYSTEM DESCRIPTION — 2007 350Z service manual, Brake Control System

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only. Refer to LAN-48, "CAN System Specification Chart" .
