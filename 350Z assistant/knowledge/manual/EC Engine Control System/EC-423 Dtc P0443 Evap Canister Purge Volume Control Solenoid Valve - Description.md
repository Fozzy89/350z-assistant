# [EC-423] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-423 (EC.pdf page 423), parts group 14920, Revision: 2006 November.

In this file: CONSULT-III Reference Value in Data Monitor Mode (EC-423).

# [EC-423] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › SYSTEM DESCRIPTION — 2007 350Z service manual, Engine Control System

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Crankshaft position sensor (POS) Camshaft position sensor (PHASE) | Engine speed*¹ | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Mass air flow sensor | Amount of intake air | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Engine coolant temperature sensor | Engine coolant temperature | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Battery | Battery voltage*¹ | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Throttle position sensor | Throttle position | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Accelerator pedal position sensor | Accelerator pedal position | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |

# [EC-423] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › SYSTEM DESCRIPTION (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Air fuel ratio (A/F) sensor 1 | Density of oxygen in exhaust gas (Mixture ratio feedback signal) | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Fuel tank temperature sensor | Fuel temperature in fuel tank | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Wheel sensor | Vehicle speed*² | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |

*1: ECM determines the start signal status by the signals of engine speed and battery voltage. *2: This signal is sent to the ECM through CAN communication line.

# [EC-423] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › SYSTEM DESCRIPTION (continued) — 2007 350Z service manual, Engine Control System

This system controls flow rate of fuel vapor from the EVAP canister. The opening of the vapor by-pass passage in the EVAP canister purge volume control solenoid valve changes to control the flow rate. The EVAP canister purge volume control solenoid valve repeats ON/OFF operation according to the signal sent from the ECM. The opening of the valve varies for optimum engine control. The optimum value stored in the ECM is determined by considering various engine conditions. When the engine is operating, the flow rate of fuel vapor from the EVAP canister is regulated as the air flow changes.

# [EC-423] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › COMPONENT DESCRIPTION — 2007 350Z service manual, Engine Control System

The EVAP canister purge volume control solenoid valve uses a ON/ OFF duty to control the flow rate of fuel vapor from the EVAP canister. The EVAP canister purge volume control solenoid valve is moved by ON/OFF pulses from the ECM. The longer the ON pulse, the greater the amount of fuel vapor that will flow through the valve.
[Figure PBIB3568E.]

# [EC-423] DTC P0443 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| PURG VOL C/V | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle (Accelerator pedal is not depressed even slightly, after engine starting) | 0% |
| PURG VOL C/V | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,000 rpm | — |
