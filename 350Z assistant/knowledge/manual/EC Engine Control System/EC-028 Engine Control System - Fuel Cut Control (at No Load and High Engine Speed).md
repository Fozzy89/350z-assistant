# [EC-28] ENGINE CONTROL SYSTEM — Fuel Cut Control (at No Load and High Engine Speed) — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-28 (EC.pdf page 28), parts group 23710, Revision: 2006 November. Part 2 of 2 of the topic “ENGINE CONTROL SYSTEM”.

In this file: Fuel Cut Control (at No Load and High Engine Speed) (EC-28).

# [EC-28] ENGINE CONTROL SYSTEM › Fuel Cut Control (at No Load and High Engine Speed) › INPUT/OUTPUT SIGNAL CHART — 2007 350Z service manual, Engine Control System

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Park/neutral position (PNP) switch | Neutral position | Fuel cut control | Fuel injector |
| Accelerator pedal position sensor | Accelerator pedal position | Fuel cut control | Fuel injector |
| Engine coolant temperature sensor | Engine coolant temperature | Fuel cut control | Fuel injector |
| Crankshaft position sensor (POS) Camshaft position sensor (PHASE) | Engine speed | Fuel cut control | Fuel injector |
| Wheel sensor | Vehicle speed* | Fuel cut control | Fuel injector |

*: This signal is sent to the ECM through CAN communication line.

# [EC-28] ENGINE CONTROL SYSTEM › Fuel Cut Control (at No Load and High Engine Speed) › SYSTEM DESCRIPTION — 2007 350Z service manual, Engine Control System

If the engine speed is above 1,800 rpm under no load (for example, the shift position is neutral and engine speed is over 1,800 rpm) fuel will be cut off after some time. The exact time when the fuel is cut off varies based on engine speed. Fuel cut will be operated until the engine speed reaches 1,500 rpm, then fuel cut will be cancelled.
**NOTE:**
This function is different from deceleration control listed under EC-25, "Multiport Fuel Injection (MFI) System" .
